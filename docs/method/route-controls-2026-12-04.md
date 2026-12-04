# Route controls: prose, simulated searchers and new readings — pre-registration

**Written:** 4 December 2026, before any control below was run.
**Builds on:** `docs/method/selected-stop-route-test.md` (21 November). Same network, same
optimiser (`best_cost` in `src/selected_stop_routes.py`), same skip penalty, models M1 and M2.

## The question the 21 November result left open

The code's written order scored better than 86–90% of its own shuffles on the 1938 Adelaide
network (percentile 10–14%). That number means nothing until we know two things:

1. **What do ordinary English initials score?** If word-initials of verse or prose routinely
   land at 10–14% against their own shuffles, then "somewhat route-like" is just what English
   initial sequences look like on this network, and the code is not special.
2. **What would a real route record score?** If a methodical searcher's notes, written as
   station initials, almost always land under 5%, then a code that sits at 10–14% looks
   *unlike* such a record. If real records only reach 10–20%, the test has little power and
   the code's score is uninformative.

## Score

For any four-line block with line lengths 9, 11, 11, 13: the within-line shuffle percentile,
exactly as on 21 November (share of within-line shuffles whose total cost is at or below the
block's, with (k+1)/(n+1)). 300 shuffles per block for controls. Lower = more route-like.

## Controls

- **C1 English initials.** Consecutive word initials (A–Z only) from four frozen corpora in
  `data/reference/control-corpora/`: FitzGerald's *Rubaiyat* (the book's own text); 1948
  *Advertiser* classified advertisements (dense with Adelaide place names, which is a hard
  control); 1948–49 *Advertiser* news; modern Wikipedia prose. 300 non-overlapping-start
  blocks per corpus where the corpus allows, seed `19481204`.
- **C2 Simulated searcher.** A man based in the city makes day trips. Each trip: from
  Adelaide, choose one radial line uniformly, ride out to a random station on it, then come
  back towards Adelaide stopping at 0–2 stations in running order, then Adelaide. Each stop
  is written as its initial (Adelaide = A). Trips are concatenated and cut to the line lengths.
  Two versions: clean, and 25% noisy (each letter replaced, with probability 0.25, by a letter
  drawn from the code's own letter frequencies, to mimic misrecording or non-station notes).
  300 blocks each.

## Code readings

The 16 readings of 21 November, plus the new handwriting alternative **N** for the first
glyph of line 3 (see `docs/findings/handwriting-glyph-comparison-2026-12-04.md`), giving 24.

## Decision rules, fixed now

- Let *p* be the code's percentile (default reading). Let *q* be the share of C1 blocks with
  percentile ≤ *p*. If *q* ≥ 0.20 for every corpus, the code's route-likeness is **ordinary
  for English initials**. If *q* ≤ 0.05 for every corpus, the code is **unusually route-like
  even against English**.
- Power: the share of clean C2 blocks with percentile ≤ 0.05. If ≥ 0.80, the test is
  powerful, and a code percentile above 0.10 **counts against** the code being a clean
  station-by-station record on this network.
- Likelihood ratio, descriptive: density of percentiles near *p* (±0.03) under noisy C2
  divided by the same under C1 (pooled). Above 3 favours "noisy route record"; below 1/3
  favours "English initials".

## Limits accepted now

- The simulated searcher is one simple model of logical search. A different plan (sweeping
  one line station by station, or buses) is a different model.
- 1938 infrastructure, metropolitan only, as before.
