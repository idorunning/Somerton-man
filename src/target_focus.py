#!/usr/bin/env python3
"""Does the best-fitting route concentrate on Jessica Thomson's area? (4 Dec 2026)

Stalking research (Mullen, Pathé & Purcell; Spitzberg & Cupach) predicts that a man
pursuing one person makes repeated approaches to the same place. If the letters are his
travel record, the best-fitting routes should keep returning to the bay (Glenelg tram,
Brighton line around Moseley Street), more than shuffled letters would.

Metric: share of matched stops in the bayside set (Glenelg plus Brighton-line stations
within 3 hops of Brighton) in the cheapest route for each line, pooled over the four
retained lines (M1 model). Compared with: within-line shuffles of the code, English
initials (control corpora), and two simulated searchers: an unfocused one (any radial
line) and a focused one (70% of trips to the bay).

Exploratory: this metric was devised on 4 Dec 2026 after the 21 November results were
known, but before it was computed for the code.
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from selected_stop_routes import load_network, k_best, path  # noqa: E402
from route_controls import readings, corpus_blocks, initials, split, LENS, CORPORA  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "data/processed/target-focus-2026-12-04.json"
SEED = 19481201
HUB = "North Terrace"


def bay_set(net):
    return {s for s in net["dist"] if net["dist"]["Brighton"].get(s, 99) <= 3} | {"Glenelg"}


def share(net, lines, bay):
    hit = tot = 0
    for t in lines:
        seq = k_best(net, t, "M1", 1)[0][1]
        for s in seq:
            if s is None:
                continue
            tot += 1
            hit += s in bay
    return hit / tot if tot else 0.0


def sim(net, rng, focus, bay):
    initial = {s: ("A" if s == HUB else "P" if s == "Commercial Rd" else s[0].upper()) for s in net["names"]}
    near = [s for s in net["dist"][HUB] if s != HUB and net["dist"][HUB][s] < 8]
    bays = sorted(bay)
    text = ""
    while len(text) < sum(LENS):
        far = rng.choice(bays) if rng.random() < focus else rng.choice(near)
        back = path(net, HUB, far)[1:-1][::-1]
        k = min(len(back), rng.choice([0, 1, 1, 2]))
        stops = sorted(rng.sample(range(len(back)), k)) if k else []
        text += "".join(initial[s] for s in [far] + [back[i] for i in stops] + [HUB])
    return split(text[: sum(LENS)])


def summ(xs):
    xs = sorted(xs)
    return {"n": len(xs), "mean": round(sum(xs) / len(xs), 4), "median": round(xs[len(xs) // 2], 4)}


def main():
    net = load_network()
    bay = bay_set(net)
    rng = random.Random(SEED)
    out = {"bay_set": sorted(bay), "readings": {}, "controls": {}}
    for name, lines in readings():
        out["readings"][name] = round(share(net, lines, bay), 4)
    default = next(readings())[1]
    null = []
    for _ in range(1000):
        ls = []
        for t in default:
            l = list(t)
            rng.shuffle(l)
            ls.append("".join(l))
        null.append(share(net, ls, bay))
    obs = out["readings"]["W/W/C/G"]
    out["controls"]["within_line_shuffle"] = {**summ(null),
                                              "share_at_or_above_code": round(sum(x >= obs for x in null) / len(null), 4)}
    for f in sorted(CORPORA.glob("*.txt")):
        xs = [share(net, b, bay) for b in corpus_blocks(initials(f), 200, rng)]
        out["controls"]["C1:" + f.stem] = summ(xs)
    for focus in (0.0, 0.7):
        xs = [share(net, sim(net, rng, focus, bay), bay) for _ in range(300)]
        out["controls"][f"searcher_focus_{focus}"] = {**summ(xs),
                                                      "share_at_or_below_code": round(sum(x <= obs for x in xs) / len(xs), 4)}
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
