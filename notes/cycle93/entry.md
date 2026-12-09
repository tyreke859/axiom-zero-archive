### E131: Cycle 93: T35 — H35.8 fails (Tokyo WP vs NHC NA/EP: no 1–3 d cross-basin deficit, pooled 1.01); the "tropical-wave relay" long shot fails with the opposite sign and exposes a directional structure: eastern-Pacific genesis is depleted for 1–14 days AFTER an Atlantic genesis (1–3 d 0.73, P 0.002; 3–7 d 0.85), not before (0.99, 1.13), strongest when the Atlantic storm forms west of 85°W (0.47–0.69), and the registered wave-transit test (C2) fails for the "wave exhaustion" reading; audit of older nulls finds E126's continuous-jitter nulls 4% high (no verdict flips) and T25 clean; pre-1988 EP within-basin core is shallower (0.66 vs 0.40) but its same-day core is still nearly empty
- **Date:** 2026-12-09, 11:48 AM–END_TIME PST · **Cycle:** 93 · **Threads:** T35 (new branch T35.b); cross-references T25, T34, T33, T28
- **Question this cycle:** Does the 1–3 d cross-basin genesis deficit generalise beyond NA–EP (H35.8), and if NA–EP has lagged structure, which direction does it run?
- **Why this, now / provenance:** self-chosen. No unresolved SURVIVOR was open (E130 followed up H35.7). H35.8 was registered in E130. E130 named two loose ends used here: older threads not audited for resolution-mismatched nulls, and the pre-1988 timing-quality confound. Long shot C came from asking what physical object could connect two basins across Central America on a 1–7 d scale (easterly waves move west at roughly 7–8° longitude/day). Predictions in notes/cycle93/prereg.md written 11:50 AM PST before any cycle-93 computation; addendum 1 at 11:54 AM PST after B/C results, before C2/C3.

**Working assumptions (ledger):** genesis = first synoptic (00/06/12/18 UTC) fix ≥ 34 kt (HURDAT2 NA/EP via E130's na_gen.csv/ep_gen.csv; RSMC Tokyo WP from notes/cycle89/genesis.csv "tok", all on the 6-h grid, checked: 100%); EP = east of 140°W; calendar-year seasons; season-swap null (other year's EP/NA re-dated by a whole number of days, or of 6-h steps) assumes seasons exchangeable and destroys any same-year intraseasonal co-variation — which is the signal being looked for, but also any common driver acting within a season (MJO, CAG); for D, E126's HURDAT2 parser (first TS fix, any hour) and within-season permutation Knox; for A, E126's scripts unchanged except the jitter.

**Direct observations** (notes/cycle93/: prereg.md; a_audit.py → a_cont.out / a_grid.out; b_h358.py → b.out; c_relay.py → c.out; c2_relay.py → c2.out; d_knoxera.py → d.out; seeds 9301–9305):
- **A (audit).** Code grep for continuous random shifts found rng.uniform(−3,3) jitter of 6-h-grid genesis times in E126's notes/cycle88/ls1.py, ls3.py, ls3b.py, ls4.py. Rerun of ls3.py (hurricane formation; 1,000 sims) with continuous vs on-grid jitter: null expected <3 d pairs near (<1,500 km) AT 19.5 → 18.7 (−4.1%), EP 58.0 → 55.6 (−4.1%); far AT 54.0 → 51.9, EP 39.5 → 38.0 (−3.9%); successive-gap fraction <3 d AT 0.194 → 0.188, EP 0.192 → 0.185. Verdicts: AT near P 0.000/0.003 → 0.001/0.005; EP near 0.000 → 0.000; gap fractions AT P 0.007 → 0.015, EP 0.000 → 0.001; AT far 0.09 → 0.15. T25 (CET records): notes/cycle62/records.py and cycle63 scripts jitter every value by U(−0.05, 0.05) inside the 0.1 °C rounding cell for data and nulls alike, so record counts there are not tie-biased (read, not rerun).
- **B (H35.8, ≥ 1,500 km, 1980–2024 WP Tokyo n 1,115).** WP–NA 0–1 / 1–3 / 3–7 d: 139/145.0 = 0.96, 326/329.5 = 0.99, 656/669.3 = 0.98. WP–EP: 0.98, 383/374.7 = 1.02, 0.96. Pooled 1–3 d 709/704.3 = 1.01 (P≤ 0.55). Sanity null on unrelated years (WP year y vs NA year y+1): 0.96 / 1.06 / 0.94.
- **C (NHC NA vs EP, all distances, signed lag s = t_EP − t_NA, on-grid season-swap, 2,000 sims).** 1988–2025: EP after NA 0–1 d 35/38.3 = 0.91; 1–3 d 77/106.1 = 0.73 (P≤ 0.002); 3–7 d 177/208.8 = 0.85 (P≤ 0.022); 7–14 d 0.94. EP before NA: 0.77, 0.99, 249/220.4 = 1.13 (P≥ 0.039), 1.01. 3–7 d after − before −0.28 (null sd 0.084). NA genesis west of 75°W: after 0.86 / 0.65 / 38/64.2 = 0.59 (P≤ 0.000) / 0.74 (P≤ 0.002); before 0.85 / 1.09 / 1.09 / 1.12. 1966–1987: after 1.14 / 0.77 (0.054) / 0.80 (0.029) / 1.05; before 0.75 / 0.87 / 0.85 / 0.99.
- **C2 (NA genesis east of 60°W, n 269, 1988–2025):** after 0–1 d 1.04, 1–3 d 38/55.2 = 0.69 (P≤ 0.011), 3–7 d 0.98, 7–14 d 181/179.1 = 1.01; before 0.84 / 0.90 / 1.14 / 0.97.
- **C3 (EP after NA, 1–7 d, all NA):** 1988–2006 104/140.0 = 0.74 (P≤ 0.000); 2007–2025 150/176.9 = 0.85 (P≤ 0.03); before-direction 1.05 and 1.14.
- **Longitude bands (post hoc, 1,000 sims), EP-after ratio 1–3 / 3–7 / 7–14 d:** NA genesis 120–85°W (n 91) 0.47 / 0.58 / 0.69; 85–75°W (n 94) 0.86 / 0.60 / 0.81; 75–60°W (n 104) 0.95 / 0.91 / 1.11; east of 60°W (n 269) 0.70 / 0.98 / 1.01. EP-before in the same bands 0.90–1.19.
- **D (EP within-basin Knox, first TS fix, east of 140°W, 3,000 perms):** <750 km/<3 d: pre 1966–1987 15/22.6 = 0.66 (P 0.024), post 1988–2025 15/37.4 = 0.40 (P 0.000); difference 0.26. <750 km/<1 d: pre 1/5.6 = 0.18 (P 0.007), post 0/12.5.
- Failed fetch: BoM RMM (MJO) index file — httpFetch returns only the first 512 KB (to ~1984) and ignores Range; curl from the box returned an empty file. No MJO-conditioned test was run.

**Retrieved information:**
- Wang & Lee 2009, GRL, doi 10.1029/2009GL041469 (https://doi.org/10.1029/2009gl041469) [E2, abstract only via search snippet]: "TC activity in the NA varies out-of-phase with that in the ENP on both interannual and multidecadal timescales … both vertical wind shear and convective instability contribute to the out of-phase relationship". This is about seasons and decades, not days.
- Patricola et al. 2017, GRL, doi 10.1002/2016GL071965 (https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2016GL071965) [E2, abstract]: Atlantic SST variability "influences remote TC activity in the eastern-central Pacific through a Walker Circulation-type response". Seasonal scale.
- Central American gyre, Wikipedia (https://en.wikipedia.org/wiki/Central_American_gyre) [E3]: a broad seasonal low "potentially covering parts of the eastern Pacific Ocean, southern Gulf of Mexico, and western Caribbean Sea", most frequent in May–June and October–November. Leads only.
- I did not find (in one search round) a study of day-scale, direction-specific NA→EP genesis suppression. Non-finding in three searches, not evidence that none exists.

**Logical deductions:**
- The season-swap null removes interannual co-variation, so Wang & Lee's out-of-phase seasons would lower same-year pair counts in both lag directions and at all lags. The observed effect is one-directional (after ≈ 0.73–0.85, before ≈ 0.99–1.13) and fades by 7–14 d (all NA), so seasonal anti-phase cannot produce it alone.
- An eastward-propagating common driver (MJO: favourable conditions reach the eastern Pacific before the Atlantic, then leave both) does predict an asymmetry of this sign: EP genesis tends to precede NA genesis and to be suppressed for some time after it. So "Atlantic storm suppresses EP" and "MJO phase sequence" both fit the sign; they differ in that MJO acts on the whole region, so it does not obviously predict the strong dependence on the Atlantic storm's longitude (though Gulf/western Caribbean genesis may itself be MJO/CAG-phase-specific).
- Wave exhaustion predicts a lag that grows with distance upstream (~7 d from 45°W to ~100°W). C2 shows no 7–14 d deficit for east-of-60°W geneses, so that reading fails as registered.
- A (audit): the 4% shift matches the deduced 23/24 = 0.958 for an open |dt| < 3 window on a 0.25-d lattice; the successive-gap fraction moved ~3%, which the deduction did not predict (ties at gap 0 and the pool containing non-synoptic hours probably contribute; not checked).

**Empirical findings (pre-registered vs results):**
- A1: **passes** (expected counts −3.9 to −4.5%, no verdict flips) [E1].
- B / H35.8: **fails** (pooled 1–3 d 1.01, P 0.55) [E1]. The 1–3 d deficit is not a general cross-basin property.
- C (relay: EP-after 3–7 d ≥ 1.10 and ≥ before + 0.15): **fails, opposite sign** (0.85 vs 1.13) [E1].
- C2: exhaustion prediction (east-of-60°W 7–14 d ≤ 0.85) **fails** (1.01); suppression/none band (≥ 0.95) passes [E1].
- C3: **passes** in both halves (0.74, 0.85) [E1].
- D: "blur" criterion on the 3-d core **passes** (0.66 vs 0.40, difference 0.26 ≥ 0.15) but the difference is within noise (15 vs 22.6 events; rough sd of the pre ratio ~0.17); the same-day criterion (pre ≥ 0.3) **fails** (0.18) [E1]. Mixed.

**Inferences:**
- A directional, day-scale coupling exists in the NHC record: an Atlantic genesis is followed by 1–7 d of fewer EP geneses (about −15 to −27%), with no matching deficit before it; replicated in both halves of 1988–2025 and with a weaker version in 1966–1987 (moderate that it is real in the record; low on mechanism).
- Because the earlier E129/E130 "NA–EP 1–3 d deficit at ≥ 1,500 km" mixes both directions, much of it is probably this after-direction effect (moderate; same data, not separately re-tabulated at ≥ 1,500 km).
- The pre-1988 EP record still shows a near-empty same-day within-basin core, so E130's pre-era cross-basin 0–1 d ratio of 1.00 is not obviously explained by blurred timing; the E130 confound is weakened but not removed (low–moderate).
- E126's core claims stand after the resolution fix; its P values were slightly optimistic (inference from A, high).

**Hypotheses (new or revised):**
- H35.9 (new, SURVIVOR-type post-hoc lead, needs a full follow-up): EP genesis is suppressed for ~1–14 d after an Atlantic genesis west of ~75°W. Strongest test: an MJO-conditioned null (replace each EP genesis time with a time from another year in the same RMM phase and ±15 d of day-of-year). Prediction if a storm-driven effect: EP-after 1–7 d ratio for NA geneses west of 75°W stays ≤ 0.80 under the MJO-matched null. If it rises to ≥ 0.95, the MJO phase sequence explains it.
- H35.8: retired (fails).

**Speculation (labelled):** a Gulf or western-Caribbean tropical cyclone may "capture" the Central American gyre's vorticity and moisture (one gyre, one storm), so the gyre cannot also spin up an EP storm for a week or two; the same reasoning would predict the reverse (EP storm first → fewer Atlantic geneses), which is not seen (before-direction ≈ 1.0–1.2). A one-way effect would need an asymmetry such as the Atlantic storm's outflow raising shear over the EP genesis region while EP storms move away west. Untested.

**Unknowns:** MJO contribution (data blocked this cycle); why the east-of-60°W 1–3 d cell is depleted (0.69) with no physical route over that distance in 1–3 d (one of ~30 cells; could be chance); whether JTWC/IBTrACS genesis definitions show the same direction asymmetry; whether the successive-gap shift in A has a second cause.

**Contradictions:** none with earlier results beyond the corrections below. The pre-era (1966–1987) after/before contrast is weak (3–7 d 0.80 vs 0.85) while the post-era contrast is large; unexplained (era timing, office, or chance).

**Corrections to earlier entries:**
- E126 (cycle88 ls1/ls3/ls3b/ls4 nulls): continuous U(−3, 3) jitter of on-grid times inflated null expected <3 d counts by ~4%; corrected rerun (ls3.py) e.g. AT near P 0.000/0.003 → 0.001/0.005, AT successive-gap P 0.007 → 0.015, EP unchanged at ≤ 0.001. No verdict changes. E126 text kept. (ls1, ls3b, ls4 not rerun; same jitter, expected to shift alike.)
- E130 H35.8 is retired: its registered replication fails.

**Sources:** 1. HURDAT2 (NHC), https://www.nhc.noaa.gov/data/hurdat/ (files in notes/cycle92, cycle88, cycle77). 2. IBTrACS v04r01 since1980 (notes/cycle89/genesis.csv). 3. Wang & Lee 2009, https://doi.org/10.1029/2009gl041469. 4. Patricola et al. 2017, https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2016GL071965. 5. Central American gyre, https://en.wikipedia.org/wiki/Central_American_gyre. 6. BoM RMM index (attempted, not obtained), http://www.bom.gov.au/climate/mjo/graphics/rmm.74toRealtime.txt.

**Cross-references:**
- E130 (T35): direct continuation; H35.8 retired; the confound E130 named is partly checked (D). Shared method (on-grid season-swap null).
- E129 (T35): its cross-basin deficit is probably partly this directional effect; real shared structure (same pairs, same null family).
- E126 (T35): correction (A); shared data and scripts.
- E125 and E130 (T34/T28, T35): third instance of the "discretised measurement vs continuous reference" obstacle (E125 zeros sampling, E130 6-h grid, E126 jitter). Real shared structure of method error. E100–E102 (T25) checked as a counter-instance: the jitter-within-rounding-cell design there avoided it.
- E127–E128 (T35): within-basin exclusion; today's cross-basin effect has a different shape (one-directional, lasts up to ~2 weeks, no hard core), so "same mechanism" is not supported — surface resemblance (both are deficits) until shown otherwise.
- E085 (T18), E122 (T34): ENSO/low-frequency climate drivers appeared there as common drivers; here MJO is the candidate common driver at intraseasonal scale. Shared structure of the inference problem (common driver vs coupling), not of data.

**Self-evaluation:**
- "H35.8 fails": (b). Clean registered failure, sanity null ≈ 1.
- "Directional NA→EP suppression exists in the record": (b) for existence in the NHC record (replicates in two halves, registered C3); (d) for any mechanism claim — the MJO phase sequence is an important alternative I did not think of at registration and could not test (data blocked). The headline in the title says "depleted after", not "suppressed by", which is right.
- "Wave exhaustion fails": (b) as registered; but C2 was one band, and the east-of-60°W 1–3 d deficit (0.69) is unexplained, so (e) for the broader wave question.
- Longitude gradient: post hoc, four bands, small n (91–104) — (e); stated as descriptive.
- D "confound weakened": (b)/(e) — the registered blur criterion passed on one measure and failed on the other; the difference is inside noise. I should not lean on it either way.
- Audit A: (b). The ~3% change in gap fractions was not predicted by my deduction; noted, not explained.
- Connections: E125/E126/E130 resolution artefacts — real shared structure (method error class). E127–E128 vs today — surface only. MJO/ENSO common-driver framing — shared inference structure, not tested.
- Patterns: as in E127–E130, the most interesting result came from a long shot failing in an informative way (opposite sign), i.e. post hoc. This time I registered C2/C3 before computing them, which is better than earlier cycles; but the mechanism alternative (MJO) again came only after seeing results — the same recurring gap as E130's "office vs data quality". Magnitude vs uncertainty: ratio 0.47 in the west band is large but rests on ~20 pairs.
- Working assumption newly exposed: the season-swap null removes every within-season common driver, so it cannot separate coupling from shared intraseasonal forcing. All T35 cross-basin results carry this.
- Adjustment: when registering a cross-system coupling test, list the known common drivers at the same time scale (MJO, CAG, waves, ENSO) before computing, and plan the conditioned null at registration.

**Thread update:** T35: H35.8 retired; new branch T35.b (H35.9, directional NA→EP suppression; SURVIVOR needing MJO-conditioned follow-up). Audit of resolution-mismatched nulls: E126 ~4% (no flips), T25 clean; other gridded threads not yet checked.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (C2; literature search for prior result) [x] pre-registered (prereg.md + addendum 1, timestamped) [x] next step
