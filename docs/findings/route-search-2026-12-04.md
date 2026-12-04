# Finding: route controls, target focus, quarantine, and search behaviour (4 December 2026)

Pre-registration: `docs/method/route-controls-2026-12-04.md`. Code: `src/route_controls.py`, `src/target_focus.py`.
Outputs: `data/processed/route-controls-2026-12-04.json`, `target-focus-2026-12-04.json`, `quarantine-q-test-2026-12-04.json`.
The public write-up is `site/new/route-search.html` (published at /research/route-search).

## Pre-registered results

| Quantity | M1 (free) | M2 (A = Adelaide) |
|---|---:|---:|
| Code percentile vs own shuffles, default reading | 13.6% | 11.0% |
| Code, 24 readings | 6.5–26.2% | 5.6–23.9% |
| English blocks at or below the code (Rubáiyát / 1948 classifieds / 1948 news / Wikipedia) | 20 / 16 / 22 / 15% | 15 / 13 / 15 / 13% |
| Clean simulated searcher, share ≤ 5% (power) | 96% | 98% |
| 25%-noisy searcher, share ≤ 5% | 46% | 49% |
| LR noisy searcher vs English at the code's percentile | 1.62 | 1.66 |

Decisions under the rules fixed in advance:
- **Power ≥ 80% and code > 10%: counts against a clean station-by-station rail record** on the 1938 metropolitan network.
- English comparison: q is between 0.05 and 0.20, so the result is neither "unusual" nor formally "ordinary". The code is about as route-like as one English block in six.
- Noisy-record LR is about 1.6, which is uninformative. A messy or mixed-mode record cannot be told apart from English initials here.

## Exploratory

- **Target focus.** In the cheapest route for every one of the 24 readings, no stop falls in the bayside set (Glenelg and Brighton-line stations within 3 hops of Brighton). For comparison: shuffles average 3%, and a simulated searcher who sends 70% of his trips to the bay produces zero bayside stops only 8% of the time, against 41% for an unfocused one. This points against a Glenelg-focused record. The metric is post hoc and favours inner stations.
- **Q = Torrens Island Quarantine Station** (launch link from Port Adelaide, weight 6). Line 4's best route ends …A → Quarantine Station → Commercial Rd. The total percentile is 14.0% → 13.5% (M1) and 9.1% → 10.6% (M2), so there is no gain over shuffles.
- **A-rate.** A hub-based day-trip record writes A on about a third of letters. The code has 8 of 44.

## Search behaviour (sources in the web article)

In 1948, finding someone in Adelaide was a city-based task: the telephone directory (Jessica was listed as Thomson), Sands & McDougall, electoral rolls, hospitals and the nurses' register. X3239 was also printed in the *Advertiser* of 15 Sep 1948 (a Broken Hill hire-car advertisement). The efficient search is city, then straight to Glenelg. The 30 November bus ticket matches that; the code's best routes do not. Stalking typologies (Mullen et al. 1999) and relational goal pursuit (Cupach & Spitzberg) predict repeated approaches to one place. Webb's documented history (Dorothy Webb's 1951 affidavit) fits a high-risk profile. Rival target: Dorothy Webb, living at Bute, SA, by 1951.

## Next
A dated 1948 tram and bus network; a places-of-enquiry gazetteer (hospitals, post offices, Torrens Island) scored with the same controls; authenticated Webb writing; National Archives Torrens Island staff and nurses' records for 1948.
