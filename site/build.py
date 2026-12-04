#!/usr/bin/env python3
"""Rebuild wrgoababd.co.uk as a static site for Cloudflare Workers (static assets).

The original site was a server-rendered app on a host Nathan cannot edit. On 4 Dec 2026
every page was captured from the live site (site/capture/pages/*.json, rawHtml as served).
This script turns those captures into plain static HTML:

* removes the framework's scripts and preloads (the page content is already in the HTML);
* rewrites absolute https://wrgoababd.co.uk/ links to root-relative ones;
* swaps images that could not be recovered for a labelled placeholder;
* adds the pages in site/new/ (new research) using the same page shell and stylesheet;
* adds small notices that point readers to the December 2026 research.

Output: site/public/  (served by site/worker.js, config in site/wrangler.jsonc)

    python3 site/build.py
"""
import html
import json
import re
import shutil
from pathlib import Path

SITE = Path(__file__).resolve().parent
CAP = SITE / "capture/pages"
OUT = SITE / "public"
STATIC = SITE / "static"
NEW = SITE / "new"
ORIGIN = "https://wrgoababd.co.uk"
LATEST = "4 December 2026"

PLACEHOLDER = ("data:image/svg+xml;utf8," + re.sub(r"\s+", " ", """
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1200 800'>
<rect width='1200' height='800' fill='%23ded4c1'/>
<text x='600' y='410' font-family='Courier,monospace' font-size='34' fill='%2329312d'
 text-anchor='middle'>Archive photograph to be restored</text></svg>""").strip())

NEWS_NOTICE = ('<aside class="review-notice"><b>New, 4 December 2026:</b> handwriting '
               'comparison, prose and simulated-searcher controls, and a search-behaviour '
               'model for the travel-record theory. <a href="/research/route-search">Read the '
               'December review</a>.</aside>')


def slug_to_path(name):
    stem = name[:-5]
    if stem == "index":
        return OUT / "index.html"
    if stem.startswith("404"):
        return OUT / "404.html"
    return OUT / stem.replace("__", "/") / "index.html"


def clean(h):
    h = re.sub(r"(?s)<script\b.*?</script>", "", h)
    h = re.sub(r'<link rel="(?:modulepreload|preload)"[^>]*>', "", h)
    h = re.sub(r'<meta name="codex-preview"[^>]*>', "", h)
    h = re.sub(r'\s(?:data-rsc-css-href|data-precedence)="[^"]*"', "", h)
    # keep canonical and og:url absolute, everything else root-relative
    keep = {}
    for i, m in enumerate(re.findall(r'<(?:link rel="canonical"|meta property="og:url")[^>]*>', h)):
        keep[f"@@KEEP{i}@@"] = m
        h = h.replace(m, f"@@KEEP{i}@@", 1)
    h = h.replace(ORIGIN + "/", "/").replace(ORIGIN + '"', '/"')
    for k, v in keep.items():
        h = h.replace(k, v)
    h = h.replace("Latest enquiry · 8 September 2026", f"Latest enquiry · {LATEST}")

    def img(m):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag)
        if src and src.group(1).startswith("/") and not (OUT / src.group(1).lstrip("/")).exists():
            tag = tag.replace(src.group(0), f'src="{PLACEHOLDER}" data-missing="{src.group(1)}"')
        return tag
    return re.sub(r"<img\b[^>]*>", img, h)


def add_notices(rel, h):
    if rel in ("research/travel-record/index.html", "research/route-theory/index.html", "code/index.html"):
        h = h.replace('<div class="article-body">', '<div class="article-body">' + NEWS_NOTICE, 1)
        if NEWS_NOTICE not in h:
            h = h.replace('<main id="main-content" class="archive-main">',
                          '<main id="main-content" class="archive-main">' + NEWS_NOTICE, 1)
    if rel == "index.html":
        h = h.replace('<main id="main-content" class="archive-main">', '<main id="main-content" class="archive-main">' + NEWS_NOTICE, 1)
    if rel == "research/index.html":
        card = ('<a href="/research/route-search" class="research-card featured-research">'
                '<div class="research-card-image"><img src="/images/glyph-comparison-2026-12-04.png" '
                'alt="Disputed glyphs compared with the same writer\'s letters"><span>R-09</span></div>'
                '<div class="research-card-copy"><p>Latest enquiry · 4 December 2026 · 20 min read</p>'
                '<h2>Was he searching? Handwriting, route controls and pursuit behaviour</h2>'
                '<div>Disputed letters compared within one hand, the route score tested against '
                'English text and simulated searchers, and what 1948 search methods and stalking '
                'research predict.</div><b>Read the review <span>→</span></b></div></a>')
        h = h.replace('<section class="research-grid">', '<section class="research-grid">' + card, 1)
    return h


def shell_from(template_html, title, description, canonical, article_html):
    sub = lambda pat, new, s: re.sub(pat, lambda _m: new, s, count=1)
    h = sub(r"<title>.*?</title>", f"<title>{html.escape(title)} | WRGOABABD</title>", template_html)
    h = sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{html.escape(description)}">', h)
    h = sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{ORIGIN}{canonical}">', h)
    h = sub(r'(?s)<article class="research-article">.*</article>', article_html, h)
    h = h.replace('href="/research/route-theory#main-content"', f'href="{canonical}#main-content"')
    return h


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(STATIC, OUT)
    # API endpoints were served without an extension
    for f in (OUT / "api").glob("*.json"):
        (OUT / "api" / f.stem).mkdir(exist_ok=True)
        shutil.copy(f, OUT / "api" / f.stem / "index.json")
    template = None
    for f in sorted(CAP.glob("*.json")):
        d = json.loads(f.read_text())
        target = slug_to_path(f.name)
        target.parent.mkdir(parents=True, exist_ok=True)
        h = clean(d["rawHtml"])
        rel = str(target.relative_to(OUT))
        if rel == "research/route-theory/index.html":
            template = h
        target.write_text(add_notices(rel, h))
    for page in sorted(NEW.glob("*.json")):
        meta = json.loads(page.read_text())
        article = (NEW / meta["article"]).read_text()
        target = OUT / meta["path"].strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(shell_from(template, meta["title"], meta["description"], meta["path"], article))
    n = len(list(OUT.rglob("*.html")))
    missing = sorted({m for p in OUT.rglob("*.html") for m in re.findall(r'data-missing="([^"]+)"', p.read_text())})
    print(f"built {n} pages into {OUT}; images still to restore: {missing}")


if __name__ == "__main__":
    main()
