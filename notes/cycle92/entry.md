### E130: Cycle 92: T35 / survivor H35.7 full follow-up + three long shots — a design flaw in E129's cross-basin null is found and corrected: real geneses sit on a 6-h grid, but the season-swap null re-dated by 365.2422 d moved them off-grid, biasing every |dt| < 1 d ratio low by 7/8 (0.875). With the null fixed, E129's JTWC SI–SP 0–1 d deficit is mostly gone (0.89, P 0.22) and NA–EP shrinks (0.82, P 0.046, 1988–2025). The office natural experiment (EP designated by a separate office before 1988) gives pre-1988 0–1 d ratio 1.00 (registered as supporting the "designation" reading), but regional-agency SH geneses designated by different offices show 0.67 (P 0.010), against that reading. H35.7 is now weak and unresolved. Long shots: weekly cycle in TC genesis (4 agencies) and in M≥7 quakes fail; "deficit tracks office load" fails narrowly
- **Date:** 2026-12-09, 7:54 AM–END_TIME PST · **Cycle:** 92 · **Threads:** T35; cross-references T33, T28, T34
- **Question this cycle:** Does E129's post-hoc cross-basin 0–1 d genesis deficit (H35.7) survive an out-of-sample test that separates the "one office rarely designates two storms within a day" reading from a physical one?
- **Why this, now / provenance:** self-chosen. The routine asks that survivors get a full follow-up first; H35.7 was flagged SURVIVOR-type in E129. The office natural experiment (EPHC → NHC in 1988) came up while looking for a held-out design. LS-1/LS-3 come from box-map item 7 (detached observer): does the human institution recording an event leave a calendar fingerprint? Predictions in notes/cycle92/prereg.md written 7:56 AM PST before downloading or counting; addendum 1 (~7:59 AM, after s1/s2 results), addendum 2 (~8:03 AM, null flaw), LS-3 registered ~8:06 AM before computing.

**Working assumptions (ledger):** genesis = first 00/06/12/18 UTC fix with wind ≥ 34 kt (HURDAT2 for NA/EP; IBTrACS USA or regional-agency columns for SH), any status; IBTrACS basin of the first record decides SI vs SP; EP storms with genesis at or west of 140°W are treated as CPHC; the office that designates a storm is the first regional agency whose wind column reaches 34 kt (an approximation: agencies differ in averaging period and coverage); calendar-year seasons for NA/EP, IBTrACS SEASON for SH; season-swap null assumes seasons are exchangeable within an era; pre-1988 HURDAT2 EP timing is as reliable as post-1988 for a 1-day statistic (doubtful; see self-evaluation).

**Direct observations** (notes/cycle92/: prereg.md; s1.py → s1.out (biased null), s1c.py → s1c.out (fixed null); s2.py → s2.out (lag-shape on biased null + LS-1), s2c.py → s2c.out (lag-shape on fixed null); s3.py builds sh_gen.csv, s3b.py → s3b.out (biased), s3c.py → s3c.out (fixed + distance split); ls3.py → ls3.out; na_gen.csv, ep_gen.csv; HURDAT2 files hurdat2-1851-2025-092326.txt, hurdat2-nepac-1949-2025-092926.txt; seeds 9201–9203. s2.py was edited after running only to rename a deprecated pandas attribute.):
- **Null flaw (deduction, then checked):** real |dt| values are multiples of 0.25 d, so |dt| < 1 d covers 7 values (−0.75…0.75); the null's re-dating by (y−y′)·365.2422 d puts the other basin off the grid, so (−1, 1) holds 8 grid spacings. Predicted bias 7/8 = 0.875 for the 0–1 d cell, 23/24 for |dt| < 3 d, none for [1, 3) or [3, 7). Observed: 0–1 d expected counts drop from 101.9 → 88.3 (post NA–EP), 45.1 → 39.1 (pre), 65.5 → 56.4 (SH regional, different office) when the null re-dates by a whole number of 6-h steps; 1–3 d and 3–7 d expectations unchanged (203.9 → 204.9; 409.3 → 409.3). Ratios 0.866–0.870, matching 0.875 to sampling noise.
- **NA–EP, fixed null, ≥ 1,500 km (obs/exp = ratio, P(≤)):** post 1988–2025 (one office): 0–1 d 72/88.3 = 0.82 (0.046); 1–3 d 170/204.9 = 0.83 (0.013); 3–7 d 408/409.3 = 1.00. Pre 1966–1987 (separate offices): 0–1 d 39/39.1 = 1.00 (0.54); 1–3 d 69/87.7 = 0.79 (0.024); 3–7 d 143/174.6 = 0.82 (0.011). Halves of post: 1988–2006 0.84 (0.21), 2007–2025 0.77 (0.061).
- Lag-shape R = (0–1 d ratio)/(3–7 d ratio), season-block bootstrap (post hoc, fixed null): pre 1.22 [0.88, 1.62]; post 0.82 [0.63, 1.04]; post − pre 95% [−0.83, 0.01], P(≥0) 0.029. (Biased-null version in s2.out: 1.06 / 0.71; superseded.)
- **NA–CP (CPHC, a different office in both eras):** 0–1 d pre 1/3.3, post 3/7.2 (P 0.12); 1–3 d 1.26 / 1.03. Too few to read.
- **SH 1981–2025, fixed null, ≥ 1,500 km, 0–1 d:** regional-agency genesis (offices: SI REUNION 377, BOM 281; SP BOM 155, NADI 148, WELLINGTON 141), pairs designated by different offices 38/56.4 = 0.67 (P 0.010), 3–7 d 0.89; all of it at ≥ 4,000 km (38/55.2 = 0.69; 1,500–4,000 km 0 vs 1.2); same office (BOM–BOM) 8/7.5 = 1.07; all regional pairs 0.71 (0.022). JTWC genesis for the same storms: all 59/66.5 = 0.89 (0.22); restricted to the regional different-office storms 41/48.3 = 0.85 (0.20). 3–7 d JTWC 0.93–0.98.
- **LS-1 (weekend share of geneses, Sat+Sun UTC):** NHC NA+EP 1988–2025 n 1,156: 0.280 (−1.9% rel, p 0.70); JTWC WP n 1,116: 0.291 (+1.9%, p 0.69); JTWC SH n 1,105: 0.271 (−5.3%, p 0.27); Tokyo WP n 1,091: 0.292 (+2.3%, p 0.64). 7-day χ² p 0.22–0.66.
- **LS-2 (post-era NA–EP 0–1 d by season load, fixed null):** busy 18 seasons 41/57.2 = 0.72 (P 0.015); quiet 20 seasons 31/35.9 = 0.86 (P 0.24); difference 0.14. (Biased null: 0.62 vs 0.75.)
- **LS-3 (M≥7 ComCat):** 1900–2026 n 1,621 weekend 0.292 (+2.3%, p 0.55); 1973–2025 n 729 0.298 (+4.2%, p 0.49); 7-day χ² p 0.70 / 0.23.
- Fine |dt| structure (post NA–EP, ≥ 1,500 km): counts at |dt| = 0, 0.25, 0.5, 0.75, 1.0 d: 10, 22, 23, 17, 23 — the |dt| = 0 count is about half of its neighbours, as expected (one value vs ±), so no special same-fix gap.

**Retrieved information:**
- Eastern Pacific Hurricane Center, Wikipedia (https://en.wikipedia.org/wiki/Eastern_Pacific_Hurricane_Center) [E3; cites Sheets 1990, Weather and Forecasting 5:185, doi 10.1175/1520-0434(1990)005<0185:TNHCPA>2.0.CO;2, not read]: "The EPHC succeeded the previous forecaster, United States Navy Fleet Weather Center in Alameda starting in the 1970 season … It held that role until spring 1988, when it was folded into the National Hurricane Center, which took responsibility for the basin starting in the 1988 season."
- NWS, "Weather Bureau/National Weather Service History in California" (https://www.weather.gov/media/ilx/History/california_wb.pdf) [E2-ish, agency history]: Redwood City WSFO "The Eastern Pacific Hurricane Center was also located here, established in 1970 … In 1988, its responsibilities were transferred to the National Hurricane Center in Miami".
- HURDAT2 Atlantic and NE/N-Central Pacific best tracks, https://www.nhc.noaa.gov/data/hurdat/ (versions above) [E2].

**Logical deductions:**
- Grid bias: if both series lie on a lattice of step h and the null shifts one series by a continuous offset, a window |dt| < W with W a multiple of h contains 2W/h − 1 lattice values in the data but on average 2W/h in the null; bias factor 1 − h/(2W). For h = 0.25, W = 1: 0.875; W = 3: 0.958. Half-open windows [a, b) with a, b multiples of h are unbiased. E129's ±10–40 d continuous shift null (ls2b.py uses rng.uniform) has the same flaw.
- Within-basin Knox tests of E126–E128 permute real (on-grid) times, so they are not affected by this bias. E128 LS-B and E129 LS-3 (earthquakes, continuous times) are not affected.
- The office experiment is confounded: pre-1988 differs from post-1988 in office and in observing density (fewer satellite/scatterometer fixes), and poorer timing would blur any 1-day structure whatever its cause. So pre-era ≈ 1.00 cannot by itself separate the two readings.

**Empirical findings (pre-registered predictions vs results, fixed null):**
- P-post (NA–EP 1988–2025 0–1 d ≤ 0.85, P < 0.05): **passes narrowly** (0.82, P 0.046) [E1]; largely in-sample for 1988–2025 relative to E129.
- Decisive office test (pre 1966–1987: designation predicts ≥ 0.95, physical ≤ 0.85): **1.00 → the designation reading's prediction passes** [E1]; on the biased null it read 0.86 (inconclusive band). Confounded with data quality (deduction).
- S2 (addendum 1; SH regional different-office pairs: designation ≥ 0.95, physical ≤ 0.85): **0.67 → designation prediction fails, physical passes** [E1]; but all of it is at ≥ 4,000 km, and the JTWC definition of the same storms gives 0.85–0.89 (not significant).
- LS-1 weekly cycle (≥ 10% relative, p < 0.0125): **fails** in all four sets [E1].
- LS-2 load (busy ≤ quiet − 0.15): **fails narrowly** (0.72 vs 0.86, difference 0.14) [E1].
- LS-3 M≥7 weekly cycle: **fails** [E1].

**Inferences:**
- E129's reported 0–1 d deficits (NA–EP 0.70, SI–SP 0.73, NI–WP 0.80, WP–NA 0.85) were each about 12.5% too low because of the grid bias; its |dt| < 3 d ratios about 4% too low (moderate-high; deduction plus the expected-count check above).
- After correction the evidence for H35.7 is mixed and weak: one in-sample NA–EP signal at P ≈ 0.05; the separate-office NA–EP era at 1.00; the SH result depends on whose genesis times are used (regional 0.67 vs JTWC 0.89). Two definitions of the same storms disagreeing this much suggests the SH regional deficit may reflect how regional fixes and the 34-kt crossing interact, or chance across the many cells examined (E129 + today ≈ 40 cells), rather than a physical 1-day coupling at > 4,000 km, for which I know no mechanism (inference, low).
- Neither "designation" nor "physical" is supported cleanly: designation passes on NA–EP (confounded) and fails on SH regional; physical is the reverse.
- No weekly (human work-week) fingerprint is visible in TC genesis timing for four agencies or in the M≥7 catalog at the ±5–10% level these sample sizes can resolve; this does not exclude smaller effects.

**Hypotheses (new or revised):**
- H35.7 (revised, weakened): any cross-basin 0–1 d genesis deficit is ≤ ~20% where it exists and may be definition-dependent. Test that would settle it: a definition-independent genesis time (e.g., reanalysis vortex tracker, or satellite-based first-classification times such as Dvorak T2.5) for NA–EP and SI–SP, with the on-grid null.
- H35.8 (new, cheap): the 1–3 d cross-basin deficit seen in both NA–EP eras (0.79 pre, 0.83 post) and absent at 3–7 d (post) is the more stable effect. Prediction: it replicates in WP–NA and WP–EP with Tokyo WP genesis at ≤ 0.90 with the fixed null. Untested.

**Speculation (labelled):**
- If the SH regional-vs-JTWC split is real, the "same-day" structure in genesis catalogs might be produced by agencies' practice of declaring storms at analysis times that depend on their workload across their whole area (all regional offices share the WMO RSMC framework and similar operational cycles); that would make the deficit an artefact of the observation system that is visible only with the 10-min agencies. Untested, and LS-1/LS-2 found no workload fingerprint.

**Unknowns:**
- Whether pre-1988 EP genesis times are precise enough to show a 1-day effect at all (could check by comparing pre-1988 within-basin Knox core depth with post-1988).
- Why regional-agency and JTWC genesis times for the same SH storms give different 0–1 d ratios.
- Whether any other archive test compared gridded data to a continuously shifted null (I checked T35 and the M≥7 tests; not the older threads).

**Contradictions:** SH regional (0.67) vs SH JTWC (0.89) for the same storms; pre-era NA–EP 0–1 d (1.00) vs 1–3 d (0.79). Not reconciled.

**Corrections to earlier entries:**
- E129 LS-2/LS-2b/LS-2c: the season-swap null (and the ±10–40 d shift null) moved one basin off the 6-h grid, biasing |dt| < 1 d ratios by ×0.875 and |dt| < 3 d ratios by ×0.958 (low). Corrected values today: NA–EP 1988–2025 0–1 d 0.82 (P 0.046) vs E129's 0.70 for 1981–2025; SI–SP (JTWC) 0.89 (P 0.22) vs E129's 0.73 (P 0.012). E129's statement that SI–SP shows a significant deficit is withdrawn; E129's H35.7 headline and the inference "strongest where one agency designates both basins" are weakened accordingly. E129 text kept.
- E129 self-evaluation adjustment ("write what the null preserves") is extended: also check that the null keeps the data's measurement resolution (grid, rounding, sampling interval).

**Sources:** 1. HURDAT2 (NHC), https://www.nhc.noaa.gov/data/hurdat/. 2. IBTrACS v04r01 since1980 (notes/cycle89/ib80.csv). 3. EPHC Wikipedia, https://en.wikipedia.org/wiki/Eastern_Pacific_Hurricane_Center. 4. NWS California history PDF, https://www.weather.gov/media/ilx/History/california_wb.pdf. 5. USGS ComCat M≥7 (notes/cycle83/usgs_m7_1900_2026.csv).

**Cross-references:**
- E129 (T35): direct follow-up and correction (grid bias in its null). Conflicting result: its SI–SP deficit does not survive the fixed null under the same (JTWC) definition.
- E126–E128 (T35): shared data and method; deduction that their within-basin Knox results are not affected by the grid bias (they permute real times). The E126 same-day within-basin zero is unaffected; whether it is designation remains open.
- E125 (T34/T28): real shared structure — there the zeros' window-1 crossover offset turned out to be a sampling-resolution artefact; here a ratio was biased by the data's time resolution. Both are a mismatch between a discretised measurement and a continuous reference. The archive now has two instances of this obstacle in unrelated domains.
- E129 LS-3, E128 LS-B, E121 (T33): shared method (Knox/permutation nulls); LS-3 today reuses the M≥7 catalog for a different (calendar) question, surface link only.
- E118 (T31, crowds and referees): surface resemblance only — both ask whether human institutions leave fingerprints in recorded outcomes; no shared structure tested.

**Self-evaluation:**
- "E129's ratios were biased by 7/8 at 0–1 d": (b) — derived, then confirmed by the change in expected counts (0.866–0.870 vs 0.875).
- "H35.7 is now weak and unresolved": (b). The registered office test passed for the designation reading on the fixed null, and I could have headlined that; but its confound (pre-1988 timing quality) is real and the SH test points the other way, so "unresolved" matches the evidence.
- "SH regional different-office deficit 0.67 (P 0.010)": (e) — P is for one cell among many examined across E129–E130, and the same storms under JTWC disagree; it is not evidence for a physical effect at > 4,000 km.
- "Pre-era 1.00 supports designation": (d) — overlooked at registration: data-quality change at the same date. I noticed it only after seeing the numbers.
- LS-1, LS-3 nulls: (b); non-detection at ±5–10% only, not absence.
- LS-2 fails narrowly: (b); the margin (0.14 vs 0.15) is well within noise, so it is not evidence against a load effect either — (e) for the underlying question.
- Connections: E125 ↔ E130 resolution artefacts — real shared structure (same class of error: discretised data vs continuous reference). E118 — surface only.
- Recurring patterns: the biggest result this cycle again came from inspecting the method after seeing results (as in E127–E129). This time it was a correction rather than a new lead. E129's self-evaluation flagged its lead as (a)-risk; the correction confirms that caution was warranted. The E129 adjustment (check what the null preserves) did not catch this flaw because the question was what the null *changes*.
- Working assumption newly exposed: "time resolution of the data does not matter to the null". Untested across older threads.
- Adjustment: for any null that shifts, re-dates, or resamples data, check that it preserves the data's resolution, and run the null on data with no effect (e.g., two independent seasons) to confirm ratio ≈ 1 before reading results.

**Thread update:** T35: H35.7 weakened (grid bias correction; office test passes on confounded NA–EP, fails on SH regional); new H35.8 (1–3 d cross-basin deficit, Tokyo WP replication). LS-1/LS-3 (weekly cycles) closed as nulls.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (the corrected null itself; the SH agency contrast) [x] pre-registered (addenda timestamped) [x] next step
