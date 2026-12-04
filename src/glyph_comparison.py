#!/usr/bin/env python3
"""Within-hand glyph comparison for disputed letters of the Somerton inscription.

Method (4 Dec 2026, see docs/findings/handwriting-glyph-comparison-2026-12-04.md):
1. Each glyph is cut from the police reproduction with hand-drawn boxes
   (data/reference/glyph-boxes-2026-12-04.json), contrast-equalised (CLAHE),
   Otsu-binarised and stripped of small specks.
2. Three shape measures: symmetric chamfer distance between skeletons, HOG
   orientation-histogram cosine distance, and log aspect-ratio difference.
3. Calibration: distances between pairs of undisputed glyphs give a
   same-letter and a different-letter distribution in this one hand. A
   score-based likelihood ratio LR = p(d | same letter) / p(d | different
   letter) is read off kernel density estimates.
4. Each disputed glyph is compared with the undisputed glyphs of each
   candidate letter. W has no undisputed exemplar, so W is tested as a
   vertically flipped M (a proxy, stated as such).
5. Validity check: leave-one-out nearest-neighbour accuracy on undisputed
   glyphs. Sensitivity: six weightings of the three measures.

Needs numpy, opencv-python-headless, scikit-image, scipy.
    python3 src/glyph_comparison.py
"""
import itertools, json
from pathlib import Path
import cv2, numpy as np
from scipy.ndimage import distance_transform_edt
from scipy.stats import gaussian_kde
from skimage.feature import hog
from skimage.morphology import skeletonize

ROOT = Path(__file__).resolve().parent.parent
IM = cv2.imread(str(ROOT / "app/assets/somerton-code.jpg"), 0)
BOX = json.loads((ROOT / "data/reference/glyph-boxes-2026-12-04.json").read_text())["boxes"]
OUT = ROOT / "data/processed/glyph-comparison-2026-12-04.json"
DISPUTED = ("W1", "W3", "C4", "G5", "S5b", "I5", "P3a", "I2b")
WEIGHTS = [(1, 1, 1), (1, 0, 0), (0, 1, 0), (1, 1, 0), (2, 1, 1), (1, 2, 1)]


def mask(k):
    _, x0, x1, y0, y1 = BOX[k]
    c = cv2.createCLAHE(2.0, (4, 4)).apply(IM[y0:y1, x0:x1])
    _, b = cv2.threshold(cv2.GaussianBlur(c, (5, 5), 0), 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    n, lab, st, _ = cv2.connectedComponentsWithStats(b)
    tot = st[1:, 4].sum() if n > 1 else 1
    keep = np.zeros_like(b)
    for i in range(1, n):
        if st[i, 4] > 0.04 * tot:
            keep[lab == i] = 255
    ys, xs = np.nonzero(keep)
    return keep[ys.min():ys.max() + 1, xs.min():xs.max() + 1]


def _hog(st):
    h = hog(cv2.GaussianBlur(st.astype(np.float32), (5, 5), 0), orientations=9,
            pixels_per_cell=(8, 8), cells_per_block=(2, 2))
    return h / (np.linalg.norm(h) + 1e-9)


def feats(m, flip=False):
    st = (cv2.resize(m, (64, 64), interpolation=cv2.INTER_AREA) > 100).astype(np.uint8)
    if flip:
        st = st[::-1].copy()
    sk = skeletonize(st > 0).astype(np.uint8)
    return dict(sk=sk, dt=distance_transform_edt(1 - sk), hog=_hog(st), aspect=m.shape[1] / m.shape[0])


def dist(f, g, w):
    p, q = np.argwhere(f["sk"]), np.argwhere(g["sk"])
    ch = 0.5 * (g["dt"][tuple(p.T)].mean() + f["dt"][tuple(q.T)].mean())
    return w[0] * ch / 3.0 + w[1] * (1 - float(f["hog"] @ g["hog"])) / 0.3 + w[2] * abs(np.log(f["aspect"] / g["aspect"]))


def main():
    M = {k: mask(k) for k in BOX}
    F = {k: feats(M[k]) for k in BOX}
    FL = {k: feats(M[k], flip=True) for k in BOX}
    und = [k for k in BOX if k not in DISPUTED]
    lab = lambda k: k[0]
    cls = lambda L: [k for k in und if lab(k) == L]
    queries = {
        "W1": [("W", cls("M"), True), ("M", cls("M"), False), ("N", ["N3"], False)],
        "W3": [("W", cls("M"), True), ("M", cls("M"), False), ("N", ["N3"], False)],
        "C4": [("S", ["S5a"], False), ("G", ["G1"], False)],
        "G5": [("G", ["G1"], False), ("C", ["C4"], False)],
        "S5b": [("S", ["S5a"], False), ("G", ["G1"], False), ("B", cls("B"), False)],
        "P3a": [("P", ["P3b"], False), ("D", ["D1"], False), ("R", ["R"], False)],
        "I5": [("I", cls("I"), False), ("L", cls("L"), False), ("T", cls("T"), False)],
        "I2b": [("I", cls("I"), False), ("L", cls("L"), False)],
    }
    out = {"weights_tested": WEIGHTS, "runs": []}
    for w in WEIGHTS:
        same, diff = [], []
        for a, b in itertools.combinations(und, 2):
            (same if lab(a) == lab(b) else diff).append(dist(F[a], F[b], w))
        ks, kd = gaussian_kde(same), gaussian_kde(diff)
        LR = lambda d: float(ks(d)[0] / kd(d)[0])
        multi = [k for k in und if len(cls(lab(k))) > 1]
        acc = np.mean([lab(min((j for j in und if j != k), key=lambda j: dist(F[k], F[j], w))) == lab(k) for k in multi])
        chance = sum((len(cls(lab(k))) - 1) / (len(und) - 1) for k in multi) / len(multi)
        run = {"weights": w, "loo_accuracy": round(float(acc), 3), "loo_chance": round(chance, 3),
               "n_multi": len(multi), "results": {}}
        for g, hyps in queries.items():
            run["results"][g] = [{"letter": L, "refs": refs, "flipped_M_proxy": fl,
                                  "LR": round(LR(min(dist(F[g], (FL if fl else F)[r], w) for r in refs)), 3)}
                                 for L, refs, fl in hyps]
        out["runs"].append(run)
    OUT.write_text(json.dumps(out, indent=1) + "\n")
    for run in out["runs"]:
        print(run["weights"], "LOO", run["loo_accuracy"], "chance", run["loo_chance"])
        for g, rs in run["results"].items():
            print("  ", g, "  ".join(f"{r['letter']}:{r['LR']}" for r in rs))


if __name__ == "__main__":
    main()
