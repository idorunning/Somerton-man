#!/usr/bin/env python3
"""Controls for the selected-stop route test (pre-registered 4 Dec 2026).

Implements docs/method/route-controls-2026-12-04.md. Reuses the 21 November optimiser.

    python3 src/route_controls.py               # full run (slow-ish, a few minutes)
    python3 src/route_controls.py --blocks 50   # quick run
"""
from __future__ import annotations

import argparse
import itertools
import json
import random
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from selected_stop_routes import (LINES, SEED as SEED_NOV, best_cost, k_best, load_network,  # noqa: E402
                                  describe)

ROOT = Path(__file__).resolve().parent.parent
CORPORA = ROOT / "data/reference/control-corpora"
OUTPUT = ROOT / "data/processed/route-controls-2026-12-04.json"
SEED = 19481204
LENS = (9, 11, 11, 13)
AXES = [("L1", 0, "WM"), ("L3", 0, "WMN"), ("L4", -1, "CS"), ("L5", -3, "GC")]


def readings():
    for choice in itertools.product(*[a[2] for a in AXES]):
        lines = {k: list(v) for k, v in LINES.items()}
        for (lid, pos, _), ch in zip(AXES, choice):
            lines[lid][pos] = ch
        yield "/".join(choice), ["".join(lines[k]) for k in ("L1", "L3", "L4", "L5")]


def block_pct(net, lines, model, draws, rng):
    obs = sum(best_cost(net, t, model) for t in lines)
    k = 0
    for _ in range(draws):
        tot = 0
        for t in lines:
            l = list(t)
            rng.shuffle(l)
            tot += best_cost(net, "".join(l), model)
        k += tot <= obs
    return (k + 1) / (draws + 1), obs


def initials(path):
    words = re.findall(r"[A-Za-z][A-Za-z'’]*", path.read_text())
    return "".join(w[0].upper() for w in words)


def split(s):
    out, i = [], 0
    for n in LENS:
        out.append(s[i:i + n])
        i += n
    return out


def corpus_blocks(stream, n, rng):
    need = sum(LENS)
    starts = list(range(0, len(stream) - need, 7))
    rng.shuffle(starts)
    return [split(stream[s:s + need]) for s in starts[:n]]


def simulate(net, rng, noise, freq):
    radial = [l for l in json.loads((ROOT / "data/reference/sar-metro-1938-network.json").read_text())["lines"]]
    # build radial routes from the hub using shortest paths to every station
    hub = "North Terrace"
    stations = [s for s in net["dist"][hub] if s != hub and net["dist"][hub][s] < 8]
    initial = {}
    for s in net["names"]:
        initial[s] = net["names"][s][-1][0].upper() if s in ("North Terrace", "Commercial Rd") else s[0].upper()
    text = ""
    while len(text) < sum(LENS):
        far = rng.choice(stations)
        p = [hub]
        # path from hub to far
        from selected_stop_routes import path as sp
        route = sp(net, hub, far)
        back = route[1:-1][::-1]
        k = min(len(back), rng.choice([0, 1, 1, 2]))
        stops = sorted(rng.sample(range(len(back)), k)) if k else []
        trip = [far] + [back[i] for i in stops] + [hub]
        text += "".join(initial[s] for s in trip)
    text = text[: sum(LENS)]
    if noise:
        letters, weights = zip(*freq.items())
        text = "".join(rng.choices(letters, weights)[0] if rng.random() < noise else c for c in text)
    return split(text)


def summary(xs):
    xs = sorted(xs)
    n = len(xs)
    return {"n": n, "median": round(xs[n // 2], 4), "share_le_0.05": round(sum(x <= 0.05 for x in xs) / n, 4),
            "share_le_0.10": round(sum(x <= 0.10 for x in xs) / n, 4),
            "share_le_0.14": round(sum(x <= 0.14 for x in xs) / n, 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--blocks", type=int, default=300)
    ap.add_argument("--draws", type=int, default=300)
    ap.add_argument("--code-draws", type=int, default=2000)
    ap.add_argument("--output", type=Path, default=OUTPUT)
    a = ap.parse_args()
    net = load_network()
    code_letters = "".join(LINES[k] for k in ("L1", "L3", "L4", "L5"))
    freq = {c: code_letters.count(c) for c in set(code_letters)}
    out = {"method": "docs/method/route-controls-2026-12-04.md", "seed": SEED, "blocks": a.blocks,
           "draws_per_block": a.draws, "code_draws": a.code_draws, "models": {}}
    for model in ("M1", "M2"):
        res = {"readings": {}, "controls": {}}
        for name, lines in readings():
            p, obs = block_pct(net, lines, model, a.code_draws, random.Random(f"{SEED}-{model}-{name}"))
            res["readings"][name] = {"lines": lines, "total": obs, "pct": round(p, 4)}
            print(model, name, obs, round(p, 4), flush=True)
        for f in sorted(CORPORA.glob("*.txt")):
            rng = random.Random(f"{SEED}-{model}-{f.stem}")
            pcts = [block_pct(net, b, model, a.draws, rng)[0] for b in corpus_blocks(initials(f), a.blocks, rng)]
            res["controls"]["C1:" + f.stem] = {"summary": summary(pcts), "pcts": [round(x, 4) for x in pcts]}
            print(model, f.stem, summary(pcts), flush=True)
        for noise in (0.0, 0.25):
            rng = random.Random(f"{SEED}-{model}-sim-{noise}")
            pcts = [block_pct(net, simulate(net, rng, noise, freq), model, a.draws, rng)[0] for _ in range(a.blocks)]
            res["controls"][f"C2:searcher-noise-{noise}"] = {"summary": summary(pcts), "pcts": [round(x, 4) for x in pcts],
                                                            "example": simulate(net, random.Random(noise), noise, freq)}
            print(model, "sim", noise, summary(pcts), flush=True)
        # decision quantities for the default reading
        p = res["readings"]["W/W/C/G"]["pct"]
        q = {k: round(sum(x <= p for x in v["pcts"]) / len(v["pcts"]), 4) for k, v in res["controls"].items()}
        c1 = [x for k, v in res["controls"].items() if k.startswith("C1") for x in v["pcts"]]
        c2 = res["controls"]["C2:searcher-noise-0.25"]["pcts"]
        dens = lambda xs: (sum(abs(x - p) <= 0.03 for x in xs) + 0.5) / len(xs)
        res["decision"] = {"code_pct_default": p, "share_of_control_blocks_at_or_below_code": q,
                           "power_clean_searcher_le_0.05": res["controls"]["C2:searcher-noise-0.0"]["summary"]["share_le_0.05"],
                           "LR_noisy_searcher_vs_english": round(dens(c2) / dens(c1), 3)}
        print(model, json.dumps(res["decision"]), flush=True)
        out["models"][model] = res
    a.output.parent.mkdir(parents=True, exist_ok=True)
    a.output.write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
