# Finding: within-hand glyph comparison of the disputed letters (4 December 2026)

Code: `src/glyph_comparison.py`. Boxes: `data/reference/glyph-boxes-2026-12-04.json`.
Output: `data/processed/glyph-comparison-2026-12-04.json`. Figure: `app/assets/glyph-comparison-2026-12-04.png`.

**Method.** All 51 glyphs were cut by hand from the 1802 × 1440 police reproduction. Each one was CLAHE-equalised, Otsu-binarised, despeckled and skeletonised. Three shape measures were used: skeleton chamfer distance, HOG cosine distance and log aspect ratio. Distances between pairs of undisputed glyphs give same-letter and different-letter distributions for this one hand. A score-based likelihood ratio (LR) is read from KDEs of those two distributions. Each disputed glyph is compared with undisputed exemplars of each candidate letter. W has no exemplar, so it is tested as a vertically flipped M (a proxy). Six weightings of the three measures were run.

**Validity.** Leave-one-out nearest-neighbour accuracy on undisputed glyphs is 60–71%, against 12% by chance. The method carries information but is weak, and most letters have only one or two exemplars.

| Glyph | Result (LR range over six weightings) | Reading |
|---|---|---|
| Line 3, first | N 8.3–29.9; M 1.9–4.6; W 0.5–1.3 | **New alternative: N** (NTBIMPANETP) |
| Line 4, last | S 0.002–0.33 | Unlike this writer's S. AQS weakened; AQC stays the default |
| Line 5, before AB | G 0.85–1.9; C (vs line 4 C) 0.002–0.10 | G favoured; the A's crossbar overlaps it |
| Line 5, 9th | S 1.2–4.1; G 0.03–0.22 | S |
| Line 1, first | W(flip-M) 1.1–2.2; M 3.6–5.8 | Unresolved (the proxy is weak; visually W) |
| Line 3, 6th | P 3.0–5.9; D 0.8–1.1 | P |
| Line 5, first | I 2.3–3.5 | I (heavy, possibly retraced) |

**Caveat.** The strokes show a beaded texture that suggests the image was strengthened before it was photographed. Shapes may reflect the retouching, not the pencil. The informal September preference for …CAB and …AQS is not supported. The N reading was added to the route tests (24 readings) and changes nothing material there.
