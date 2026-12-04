# Somerton Man: repeated letters, returns and transport routes

Prepared for Nathan Tracey · 7 September 2026

**Finding:** several fragments can be read as return journeys, but the overall distribution of letters does not show unusual clustering within lines. A is relatively evenly spread. T is the clearest individual cluster. Nothing in the repetition establishes whether the writing records completed journeys or plans future ones.

**Scope:** new computational tests of retained-line clustering and return-shaped motifs; visual inspection of the recovered police reproduction and railway inset; bounded transport-source checks and selected-destination route candidates. No complete line has been established as a historical itinerary. This is not an exhaustive search of the 1948 network.

## 1. Input and handwriting

Numbering below excludes the crossed-out physical second line. The four retained lines contain 44 characters:

| Retained line | Working transcription | Length | Repeated letters |
|---|---|---:|---|
| 1 | `WRGOABABD` | 9 | A × 2; B × 2 |
| 2 | `WTBIMPANETP` | 11 | T × 2; P × 2 |
| 3 | `MLIABOAIAQC` | 11 | A × 3; I × 2 |
| 4 | `ITTMTSAMSTGAB` | 13 | T × 4; M × 2; S × 2; A × 2 |

The cancelled `MLIAOI` is preserved as a separate observation and excluded from the primary tests. Counting it as another independent entry could double-count a correction or restart of retained line 3.

The sensitivity analysis uses 16 combinations of four binary choices: retained line 1 initial W/M; retained line 2 initial W/M; retained line 3 terminal C/S; retained line 4 position 11 G/C. The final choice implements Nathan's proposal that the apparent bar in the lower G belongs to the following A. The familiar top-line G is retained; a spiral-like shape alone does not supply a new letter reading.

Visual comparison makes the C/S and G/C proposals worth retaining, but does not determine stroke order, original pressure, writing speed or authorship. The terminal C-shaped glyph resembles an open curved form; similarity to the upper part of an S is not evidence of the missing lower stroke. The old forensic PDF's precise measurements and biomechanical assertions are not used.

Source: [published police reproduction](https://commons.wikimedia.org/wiki/File:SomertonManCode.jpg). The included image is the unchanged copy embedded in the project's 5 September review. This report specifies retained numbering throughout.

## 2. Does repetition cluster within lines?

| Letter | Line 1 | Line 2 | Line 3 | Line 4 | Total |
|---|---:|---:|---:|---:|---:|
| A | 2 | 1 | 3 | 2 | 8 |
| B | 2 | 1 | 1 | 1 | 5 |
| I | 0 | 1 | 2 | 1 | 4 |
| M | 0 | 1 | 1 | 2 | 4 |
| T | 0 | 2 | 0 | 4 | 6 |
| P | 0 | 2 | 0 | 0 | 2 |
| S | 0 | 0 | 0 | 2 | 2 |

These are counts for the working reading above. Alternative M/W and C/S readings change M, W and S counts, but not A, B, I, T or P.

### Primary test

Count every unordered pair of matching letters that shares a line. Three As contribute three matching pairs; four Ts contribute six. Compare that total with uniformly shuffled versions of the same 44 letter tokens, retaining line lengths 9, 11, 11 and 13. This controls for both frequent letters and the longer fourth line.

- Observed within-line matching pairs: **17**.
- Expected under random redistribution: **16.575**.
- Matching rate within lines: **17/224 = 7.59%**.
- Matching rate between lines: **53/722 = 7.34%**.
- In 200,000 permutations, **46.45%** produced at least as much within-line repetition; Monte Carlo p = **0.4645**.
- Central 95% of shuffled pair totals: **11–24**.
- Across all 16 handwriting variants, the corresponding p-values are **0.4310–0.6244**. None gives evidence of exceptional overall clustering under this test.

The analytical expectation is 70 × 224/946: there are 70 matching pairs overall, 224 pairs of positions within lines, and 946 possible pairs of positions in all 44 characters. Seed: 19481201. Monte Carlo error for the primary p-value is approximately 0.0011 (one standard error).

This is a test of line allocation under a specified shuffle model. It is not a probability that the writing is random, nor a comparison of journeys against poetry or ordinary word initials.

### Adelaide is not concentrated in one entry

A's distribution is **2, 1, 3, 2**. Its five within-line matching pairs are below the shuffled expectation of 6.630. An exact multivariate hypergeometric calculation shows that roughly **95.2%** of allocations of eight As into these line lengths put at least three in some line. Three As in line 3 is therefore unsurprising.

If A means Adelaide, its presence in every line is compatible with a common base or interchange. A hub-based travel record could produce that spread; clustering into just one line is not required by the travel hypothesis.

### T is the individual lead

T is distributed **0, 2, 0, 4**. Its exact within-line pair statistic has an exploratory p-value of **0.0449**. However, ten letters occur at least twice and were examined: a simple Bonferroni adjustment gives **0.449**. This is an interesting descriptive pattern, not persuasive standalone evidence.

Possible explanations to test include a repeated T-place, transport notation such as a mode or action, or repeated words starting with T. None has been established. The adjacent `TT` in line 4 is a problem for the strict model in which every letter denotes a different successive visit and each letter always identifies one location: it would describe the same place twice without an intervening recorded destination. Separate trip fields or a different encoding rule could explain it, but those rules need evidence.

## 3. Return-shaped sequences

There are four non-identical-centre `X–Y–X` windows: `ABA` and `BAB` in line 1, `AIA` in line 3, and `TMT` in line 4. The first two overlap within `ABAB`; they are not independent observations.

| Motif statistic | Observed | Mean under shuffled controls | Fraction at least as large |
|---|---:|---:|---:|
| All X–Y–X windows, X ≠ Y | 4 | 2.410 | 0.2169 |
| All X–Y–X–Y windows, X ≠ Y | 1 | 0.146 | 0.1271 |

These tests count any repeated-letter pattern, not just literal A and B. Selecting a particular attractive motif after seeing the inscription requires that wider comparison. They are exploratory and not adjusted for the wider set of possible patterns one might notice.

A return can appear in both an itinerary written in advance and a record written afterwards. Cross-outs can also occur in both. Repetition alone cannot distinguish past from future travel.

## 4. Route candidates actually examined

The recovered metropolitan inset, in the prior review's 1938 South Australian Railways report context, was visually inspected again. It shows Adelaide, Brighton, Oaklands, Islington, Cheltenham and Belair on connected railway corridors. `route_checks.py` records a small graph transcribed from that map and checks the following selected-destination sequences. Its paths omit some named locations; they are not complete station lists or passenger-service schedules.

| Code fragment | Candidate expansion | Assessment |
|---|---|---|
| Line 1 `ABAB` | Adelaide → Brighton → Adelaide → Brighton | A possible repeated outward/return pattern if intermediate stations are omitted. |
| Line 1 `ABAB` | Adelaide → Belair → Adelaide → Belair | Equally compatible initials on another mapped branch; demonstrates that Brighton is not uniquely selected. |
| Line 3 `ABOAIA` | Adelaide → Brighton → Oaklands → Adelaide → Islington → Adelaide | Useful six-letter candidate: a southward trip with Oaklands on the return, followed by a northern out-and-back. |
| Line 4 `GAB` | Glenelg → Adelaide → Brighton | Geographically plausible mixed-mode candidate; Glenelg's tram service must be distinguished from Adelaide railway station. |
| Line 4 `CAB`, under Nathan's G/C reading | Cheltenham → Adelaide → Brighton | Plausible railway branches through Adelaide. It does not establish that the glyph is C. |
| Line 3 terminal `AQS`, under C/S reading | Adelaide Quarantine Station | A possible multi-letter name, not three proved destinations. Requires a water leg and evidence that this abbreviation was used. |

The six-letter candidate can be marked without implying that the rest has been solved:

`MLI [ABOAIA] QC`  
`MLI [Adelaide–Brighton–Oaklands–Adelaide–Islington–Adelaide] QC`

The unresolved `MLI` and `QC`/`QS`, the reason for recording Oaklands, and actual service availability remain open. M, I and O must retain the same meanings wherever they recur in a proposed full decoding. Place names were selected after viewing the code; no uniqueness or statistical advantage over equally flexible route matches has been demonstrated.

### Transport-history checks that change the search

Glenelg was converted from steam railway to electric tram operation in 1929. The Glenelg–Adelaide option therefore needs a city transfer appropriate to the period; it should not be drawn as one direct heavy-rail service. Source: [Tramway Museum, western lines](https://www.trammuseumadelaide.com/the-western-lines).

The Cheltenham tram extension opened in 1942, whereas the isolated Port Adelaide electric tram network had already closed in 1934–35. A C-route and a Q/Port Adelaide route cannot simply be read off an undated tram map as contemporaneous services. Sources: [northern lines](https://www.trammuseumadelaide.com/the-northern-lines), [Port Adelaide network](https://www.trammuseumadelaide.com/port-adelaide).

The National Archives states that Torrens Island was accessible only by launch or barge until the 1962 bridge. Its catalogue also lists **jetties and tramways drawings, D1051 folder 58**, and a **visiting book, D3186, 1892–1957**. Internal rails are compatible with a water crossing; they are not a mainland passenger railway connection. These are concrete records to inspect for the AQS lead. Source: [National Archives fact sheet](https://www.naa.gov.au/help-your-research/fact-sheets/torrens-island-quarantine-station-south-australia).

There is a tokenisation consequence: treating `AQS` as one destination means its A cannot simultaneously count as a separate visit to Adelaide. The raw-letter test remains valid, but a destination-level analysis must be rerun under that encoding rule.

The inquest transcription records an unused Henley Beach rail ticket and an MTT bus ticket tied to the 11:15 St Leonard's service on 30 November. No H appears in the retained code under these readings. That is an obstacle to a claim that the letters list every destination involved in the final day's ticket purchases. It is not decisive against a completed-travel log because the Henley ticket was unused, and neither the writing's date nor its author is established. Source: [inquest transcription](https://www.eleceng.adelaide.edu.au/personal/dabbott/wiki/index.php/The_Taman_Shud_Case_Coronial_Inquest).

## 5. Rail History access boundary

[Rail History at Adelaide, 1948](https://railhistory.io/?pos=-34.94,138.58&year=1948&zoom=11) opened, and its year control displayed 1948 with closed lines unchecked. The map stayed blank. Browser diagnostics explicitly reported that WebGL2 was unavailable. Reloading once did not resolve this.

Consequently **no displayed Rail History railway geometry, opening/closure record or complete network export was inspected**. The site has not supplied a validated route match in this review. The route candidates above come from the recovered historical inset and the separately cited transport sources. This limitation also prevents any claim of an exhaustive Rail History search.

## 6. Revised working hypothesis and next discriminating checks

The productive working hypothesis is: **the inscription might contain selected destinations or repeated travel entries organised around one or more hubs**. The stronger claims that it is a complete station sequence, that it records completed rather than planned journeys, and that a particular person wrote it remain unsupported.

Priorities are:

1. Obtain a usable 1948 Rail History view or export and attach dated passenger timetables to the candidate links; distinguish infrastructure from passenger service.
2. Test `ABOAIA` as a whole, holding A=Adelaide, B=Brighton, O=Oaklands and I=Islington fixed across all four lines. Seek a complete, consistent explanation of the remaining letters without invented stops or unrecorded transfers selected for convenience.
3. Compare the T-cluster with a predeclared set of T-locations and transport abbreviations. Retain word-initial explanations as controls.
4. Resolve the C/S and G/C alternatives independently of place names. Do not choose a letter because it yields an appealing destination.
5. Inspect D3186 for a relevant quarantine visit if the abbreviation gains independent support. A dated entry would bear on actual travel in a way that initials cannot.

No contact with archives or other people was made, and no repository or website was changed.

## Reproduction

Files in this package:

- `repetition_analysis.py`: 200,000 common random permutations across 16 readings; exact A and per-letter tests; motif counts.
- `results.json`: numerical outputs, including null histogram and all reading variants.
- `route_checks.py` and `route_results.json`: small map-derived candidate graph; no full-network or timetable claim.
- `police-reproduction.jpeg`: unchanged reproduction recovered from the previous review.
- `sar-metropolitan-inset.jpeg`: unchanged recovered railway inset, 1938 context inherited from the previous source audit.

Run the repetition script using Python with NumPy installed, from a directory containing an `analysis` subdirectory. It writes results to `analysis/results.json`. The route script uses only the Python standard library and writes to `analysis/route_results.json`. Scripts do not fetch web data or access accounts.
