# Capture report for wrgoababd.co.uk (4 Dec 2026)

## How the site is built
The live site runs on vinext, which is Vite plus React Server Components (likely on Cloudflare, since the HTML carries Cloudflare challenge scripts). It is not a Netlify static build. Every page is server-rendered HTML with a few small interactive React "islands". Styling comes from one Tailwind v4 CSS bundle with a hand-written design layer on top.

## Pages captured (21 files in pages/, each with url, title, description, markdown, rawHtml and links)
| URL | Title |
|---|---|
| / | WRGOABABD — The Somerton Man Archive (interactive "TravelWorkbench" home page) |
| /code | The WRGOABABD letters |
| /story | The Somerton story (scenes #scene-01 to #scene-09) |
| /timeline | Timeline (TimelineExplorer island, filters by era) |
| /evidence | Evidence register (EvidenceExplorer island, search and category filter) |
| /research | Research and analysis (index page) |
| /research/travel-record | Travel records, repeated letters and the missing nineteen months |
| /research/cause-of-death | Autopsy and suspected poison |
| /research/inquests | What the 1949 and 1958 inquests actually found |
| /research/investigation | How police investigated the Somerton death |
| /research/last-day | Carl Webb's last recorded journey |
| /research/route-theory | Could WRGOABABD record an Adelaide route? |
| /research/two-books | The Rubáiyát evidence |
| /research/x3239 | X3239 and the Thomson household |
| /theories | Theories and tests |
| /map | Maps and last journey (RouteEvidenceMap island) |
| /people | People |
| /sightings | Sightings and witness accounts |
| /sources | Source register (anchors #srs-01 and so on) |
| /data | Case data (open data / API page) |
| /standards | Publication standard |
| /corrections (saved as 404-corrections.json) | Returns 404. This copy holds the site's 404 page: "404 / NOT IN THE FILE — This page has not been entered into evidence." |

"Corrections" is not a page. It is a mailto link: corrections@wrgoababd.co.uk.

## Assets captured (in assets/, at the same paths as on the site)
- api/timeline.json (37 records), api/evidence.json (14), api/sources.json (35) and api/theories.json (7). These are the outputs of the GET /api/* endpoints, saved with a .json extension. To rebuild, serve them at /api/timeline and the other three paths, for example as static files plus a _redirects or Worker rule.
- research/september-2026/README.md, repetition_analysis.py, results.json and route_results.json
- index-_ErLUqCW.css: the full stylesheet (97 KB)
- assets/TravelWorkbench-*.js, RouteEvidenceMap-*.js, TimelineExplorer-*.js, EvidenceExplorer-*.js and ArchiveShell-*.js: the island component code, minified. Read it for the interactive logic and data (ArchiveShell holds the shared grade and source badge components plus the embedded timeline and evidence data).

## Could not be captured
All binary images failed. Firecrawl will not return image or SVG bytes (format "file" works only for documents), and curl to the site, to archive.org and to Wikimedia is blocked by the network proxy. The missing files are:
- /images/somerton-code.jpg: police photograph of the pencilled letters. Public domain; on Wikimedia as File:SomertonManCode.jpg.
- /images/somerton-suitcase.jpg: detectives examining the suitcase, January 1949
- /images/adelaide-station-board-1940.jpg: Adelaide Railway Station board, 1940
- /images/adelaide-glenelg-routes.png: map of historic train, tram and bus routes between Adelaide and Glenelg
- /images/somerton-death-mask.jpg: the 1948 plaster cast
- /images/somerton-death-site.jpg: Somerton Beach sea wall, police photo 1948
- /images/tamam-shud-slip.jpg: the "Tamám Shud" slip
- /images/somerton-burial.jpg: the 1949 burial
- /og.png (1200x630 social card), /favicon.svg, /research/september-2026/prior_image_3.jpeg (SAR metropolitan inset map)

Most of the historical photos are well-known public-domain Somerton Man images and can be found again on Wikimedia Commons. The owner may also have the originals.

Framework JS was not saved: index-*.js, framework-*.js, link-*.js, rolldown-runtime-*.js and layout-segment-context-*.js. A static rebuild does not need them.

## Navigation structure
- Header (site-header archive-header): a wordmark reading "WRGOABABD" with "The Somerton Man Archive" in small text, linking to /. The primary nav runs Letters (/code), Story, Timeline, Evidence, Research, Theories and Maps (/map). A separate right-hand link reads "Sources ↗" (/sources). The header is absolutely positioned over the hero, and the subtitle is hidden on narrow screens.
- Footer (site-footer): the wordmark, the line "An independent, evidence-graded record of the case.", then links to Read the case story, Research index, Theory register, Open data (/data), Publication standard (/standards), Source register and Corrections (mailto). The footer ends with "Latest enquiry · 8 September 2026 / Individual articles retain their review dates".
- Reachable only from in-page links: /people, /sightings and the /research/* articles. The Research index links to all eight articles.
- Recurring patterns: a skip link; section kickers like "09 / DATA"; evidence grades A, B, C, D, R and U, shown as badges; source-ID chips (SRS-xx) that link to /sources#srs-xx; record IDs (EV-xx, TH-xx).

## Visual style (taken from the CSS)
- An archival, documentary look with a dark ink header, hero and footer, paper-toned content areas and an oxide-red accent.
- Colour tokens:
  - --ink #111715 (html background, footer)
  - --ink-soft #29312d
  - --paper #eee8db
  - --paper-deep #ded4c1
  - --cream #f8f4ea
  - --chalk #f3efe5 (text on dark)
  - --oxide #b74c36 (accent)
  - --oxide-bright #d46649
  - --sea #80988d (muted green-grey)
  - --rule #11171533 (hairlines)
  - The home-page header uses #162522.
- Fonts: system stacks only, with no web fonts.
  - --display "Iowan Old Style", Baskerville, "Times New Roman", serif. Used for headings and body text (75 uses).
  - --mono "IBM Plex Mono", "Courier New", monospace. Used for the wordmark, kickers, IDs and code letters (54 uses).
  - --sans "Helvetica Neue", "Nimbus Sans L", Arial.
- Layout uses grids with clamp() padding, breakpoints between 700px and 1180px, and prefers-reduced-motion handling. There is no dark-mode media query, because the design is fixed.
