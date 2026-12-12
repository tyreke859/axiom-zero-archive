

### E139 — 2026-12-12 — Cycle 101: T38 survivor follow-ups (H38.1 edge, H38.2 position, H38.3 timescale) and a 'catalog arrow' long shot in SPC hail/wind
**Summary:** H38.1 full follow-up: across 1975–2025 the cross-network near-simultaneous hole is complete from 50 to 100 km (0 pairs in 60–100 km) but the duplicate pile-up peaks at 120–130 km (21), not in the first 10–20 km past the radius, so the registered edge test is **inconclusive**; the hole is the rule, the peak position looks like the location-offset distribution. The hole also leaks: 11 cross-network pairs <50 km with Δt<16 s (several equal-magnitude, d≈0). H38.2(b): small first events of Mbig≥6.5 near-simultaneous pairs sit within one Wells–Coppersmith rupture length in 12/15 (0.80) vs 17/32 (0.53) at 16–64 s — passes pooled exactly at threshold, passes 2000–25 (0.86 vs 0.45), fails 1975–99 (0.75 vs 0.67): weak, era-split support for sub-event/onset cataloguing. H38.3 (masking timescale grows with magnitude) **fails** as registered: the smaller-first share drops below 0.5 sooner for Mbig≥6 (64 s) than for 4.5–5 (128 s), most plausibly because aftershock productivity (larger-first) grows with magnitude faster than masking does; the short-lag smaller-first share does rise with magnitude (0.93–0.95 at 0–32 s for ≥6 vs 0.59–0.74 for 4.5–5). Long shots: LS-B hail smaller-first 0.5505 (0–15 min) passes the 0.55 bar by 0.0005 but the 15–60 min control is also 0.536, so it is not a short-lag effect; LS-C wind 0.501 (inconclusive, effectively null). The 'catalog arrow' is not general across SPC report types.

**Date/time:** 2026-12-12, 7:46 AM–ENDTIME PST (cycle 101). Pre-registration notes/cycle101/prereg.md written 7:47:07 AM PST (from `date`) before any count; Addendum 1 (LS-C) 7:49:00 AM PST after P1–P3/LS-B results and before any wind-order count.
**Threads:** T38, T37, T33, T15, T35.b.
**Question (one sentence):** Where exactly does ComCat's cross-network duplicate shell begin, are the small first events of near-simultaneous big-event pairs located like rupture onsets, does the detection-order (smaller-first) asymmetry have a magnitude-scaled timescale, and does the same order asymmetry appear in non-seismic catalogs?
**Why this, now:** E138 left two survivors (H38.1, H38.2) marked as needing full follow-up; METHODS/routine order puts survivors first. The cross-reference angle: E138's speculation of a "catalog causal arrow" (record order ≠ nature's order) could be tested cheaply in the SPC catalogs already on the box (T37), where no masking physics like seismic coda exists.

**Direct observations** (E1; scripts notes/cycle101/s1.py [P1|P2|P3|LSB], s2_posthoc.py, s3_wind.py; outputs s1_*.out, s2_posthoc.out, s3_wind.out; data reused from notes/cycle100 and notes/cycle99):
- P1, cross-network pairs 0≤Δt<16 s per 10-km bin 0–200 km. 1975–1999: 1,0,0,0,0,0,0,0,0,0 | 3,2,9,2,1,3,1,0,2,0. 2000–2025: 6,0,2,1,1,0,0,0,0,0 | 5,6,12,5,6,2,3,1,1,1. **Pooled: 7,0,2,1,1,0,0,0,0,0 | 8,8,21,7,7,5,4,1,3,1**; 60–100 km total **0**; largest 60–200 km bin **120–130 km**.
- Shell (100–200 km) composition: 1975–99 23 pairs, 14 involve gcmt/iscgem; combos ak/us 8, iscgem/us 7, gcmt/us 7, iscgemsup/us 1. 2000–25 42 pairs, 26 involve gcmt/iscgem; ak/us 15, iscgem/us 15, gcmt/us 9, gcmt/iscgem 2, ci/nn 1. The 120–130 km peak is present without ak (non-ak bins 100–200: 1975–99 0,1,7,1,1,3,1,0,1,0; 2000–25 4,2,8,4,4,1,2,0,1,1). ak-involved shell pairs lie at 49.9–55.5°N (Alaska/Aleutians). Median Δt in the shell 5.3 s / 5.9 s.
- Same-network Δt<16 s pairs per 10 km decline smoothly from 0 km (2000–25: 64,60,40,16,18,13,10,8,6,5 | 4,4,7,6,4,4,2,5,2,2): no hole, no shell.
- Leaks inside the association window (s2_posthoc): cross-network, Δt<16 s, d<50 km: 1 in 1975–99 (1980-05-25 us 4.5 / ci 4.6, 0.7 s, 3.2 km) and 10 in 2000–25, e.g. 2014-12-15 us 4.6 / ak 4.6 0.6 s 0.0 km; 2021-07-11 ak 5.4 / us 5.4 2.5 s 2.7 km; 2004-09-05 us 7.4 / iscgem 6.51 13.7 s 3.4 km; 5 of the 10 are 2020–2025.
- P2 (same-network, <100 km, Mbig≥6.5; L = 10^(−3.22+0.69 Mbig) km): 2000–25 0–8 s n=7, share d≤L **0.86**, median d/L 0.32, median |Δz| 11.2 km; 16–64 s n=20, share **0.45**, median d/L 1.07, |Δz| 1.7 km. 1975–99 0–8 s n=8, **0.75**, d/L 0.58, |Δz| 0.5 km; 16–64 s n=12, **0.67**. Pooled 0–8 s 12/15 = 0.80; 16–64 s 17/32 = 0.53. Smaller-first at 16–64 s: 0.75 / 0.67. The 15 pairs are listed in s1_P2.out (e.g., 1987-11-30 M4.5→7.9, 4.0 s, 0.0 km; 1993-05-24 M6.2→7.0, 7.4 s, 63.7 km > L 41 km).
- P3, smaller-first share (same-network, <100 km, unequal magnitudes) by lag bin 0,8,16,32,64,128,256,512,1024,2048–3600 s:
  - global 2000–25 Mbig 4.5–5.0: 0.65, 0.65, 0.74, 0.59, 0.50, 0.49, 0.47, 0.47, 0.47, 0.47 → **T* 128 s** (64–128 bin is 383/759 = 0.505, just above 0.5).
  - Mbig 5.0–6.0: 0.67, 0.77, 0.82, 0.67, 0.53, 0.43, 0.38, 0.39, 0.42, 0.41 → T* 128 s.
  - Mbig ≥6.0: 0.93, 0.94, 0.95, 0.66, 0.49, 0.36, 0.21, 0.17, 0.19, 0.17 → **T* 64 s**.
  - global 1975–99: 4.5–5.0 T* 128; 5.0–6.0 T* 128; ≥6.0 T* 128 (0–64 s 1.00, 1.00, 0.86, 0.67, 0.77; small n).
  - ci 2000–25 (S Cal, M≥2.5): Mbig 2.5–3.5 0.63, 0.53, 0.48 … 0.43 → **T* 16 s**; 3.5–4.5 T* 16; ≥4.5 T* 8 (0–8 s 14/15 = 0.93).
- LS-B hail 1996–2023 (same date+state+county, d<16 km, unequal sizes, ties in time excluded): smaller-first 0–15 min **45,661/82,946 = 0.5505**; 15–60 min 28,005/52,266 = **0.536**.
- LS-C wind 1996–2023 (same engine): 0–15 min **29,449/58,732 = 0.501**; 15–60 min 9,302/19,287 = 0.482.

**Retrieved information:**
- Wells & Coppersmith 1994 BSSA 84(4) 974–1002 (PDF https://www.ce.memphis.edu/7137/PDFs/attenuations/wells_coppersmith_1994.pdf fetched; its tables did not parse in text). The relation "Length = 10^(-3.22+0.69*Mag) (all rupture types)" was confirmed in a secondary web summary (search result), not in the paper's own table text this cycle [E3; matches my memory; the coefficients are surface rupture length, all slip types].
- No new retrieval on PDL/ComCat this cycle; rule text as quoted in E138 (https://usgs.github.io/pdl/indexer.html).

**Mathematical derivations / logical deductions:**
- A fixed association radius R removes cross-network duplicate pairs with offset <R. If offsets follow a density f(d) on a plane, the expected shell counts per 10-km bin beyond R follow f(d) (times ~2πd for an isotropic 2-D offset). A peak at 120–130 km rather than at 100–110 km therefore needs f·d to increase from 100 to 125 km, i.e. the offset distribution of these pairs has substantial mass near ~120 km. That predicts duplicates of the same kind also exist at 60–100 km in large numbers before merging — exactly the part the rule removes. So the hole-plus-peak shape is consistent with the rule; the peak position measures the offsets, not the rule (deduction under the isotropic-offset assumption).
- The smaller-first share at a given lag mixes (i) catalog masking (removes larger-first pairs at short lags) and (ii) aftershock triggering (makes larger-first pairs more common, more so as Mbig grows, since productivity scales ~10^(αMbig)). T* = first crossing below 0.5 is set by both; a larger Mbig lengthens (i) and strengthens (ii), so T* need not grow with Mbig. The registered P3 statistic did not separate them (deduction after the result).

**Empirical findings (registered vs results):**
- **P1 = H38.1 full follow-up: INCONCLUSIVE as registered** [E1]. (i) passes (0 in 60–100 km); (ii) fails (max bin 120–130, not 100–120), and the max is not ≥140 km, so not a fail.
- **P2 = H38.2(b): mixed** [E1, small n]. The registration did not specify the era; pooled 0.80 vs 0.53 meets both conditions exactly at threshold; 2000–25 passes clearly; 1975–99 fails (0.75 < 0.8, and difference 0.08 < 0.2). I grade this weak support at best.
- **P3 = H38.3: FAILS** [E1]: first ordering reversed in 2000–25 (64 < 128), tie in 1975–99; the second ordering holds (ci 16 < 128).
- **LS-B: PASSES as registered by 0.0005** (0.5505 vs > 0.55) [E1]; binomial SE ≈ 0.0017 (pairs not independent, so larger), so indistinguishable from the threshold; and the 15–60 min control (0.536) shows the asymmetry is not confined to short lags.
- **LS-C: INCONCLUSIVE as registered (0.501, fail line ≤0.50)**, i.e. at chance [E1].

**Inferences:**
- (moderate) The ComCat cross-network hole at 50–100 km is a direct trace of the 100 km association radius (now 0 pairs in 50 years in 50–100 km against 37 in 100–130 km); the pile-up's peak position (~125 km) reflects how far apart us vs ak/iscgem/gcmt solutions of the same event can be, not the rule. Not verified against actual paired solutions.
- (low–moderate) The association is not perfect: ~10 cross-network near-identical pairs 2000–2025 within 50 km and 16 s survive as separate events. Half are from 2020–2025, which may mean some recent events are not yet fully reconciled (inference; event review status not checked).
- (low) Near-simultaneous small-first events before Mbig≥6.5 shocks tend to sit within the rupture extent in 2000–25 but not clearly in 1975–99; the sub-event/onset reading is weakly favoured over pure detection masking, but n=15 and the era split leave it open.
- (moderate) In ComCat, the smaller-first excess at short lags grows with magnitude (≥6: 0.93–0.95 out to 32 s), consistent with masking lasting longer after bigger events, but beyond ~64 s aftershock triggering dominates and reverses the order share; T* is the wrong statistic for the masking timescale.
- (low) Hail's 0.53–0.55 smaller-first share at both short and longer lags, absent in wind, is more likely a hail-specific reporting or storm-evolution effect (e.g., reports of growing hail as storms mature, or larger stones reported later after they are measured) than a general catalog arrow. None of these was tested.

**Hypotheses (new or revised):**
- H38.1 → revised H38.1′: "hole = rule, peak = offset distribution". Prediction: for events that ComCat *did* associate, the distances between contributing origins (us vs ak/iscgem/gcmt) in the event detail products have substantial mass at 60–100 km, with shape continuous with the 100–200 km shell. Needs per-event origin products (fdsnws detail geojson). Untested. H38.1 itself: hole confirmed, edge-position claim not supported — **survivor status closed (follow-up done)**.
- H38.2 stays open (weak support, era split). Next: compare the small first event's magnitude type/author (is it an origin-time 'onset' solution?) and use ISC-GEM/ISC Bulletin to see whether the first event exists independently.
- H38.3 failed as registered; revised H38.3′: masking timescale should be read from the short-lag decline of the smaller-first share relative to an aftershock-only expectation (e.g., Δm-matched pairs or ETAS-simulated order share). Prediction: after subtracting the ETAS-expected larger-first share, the residual smaller-first excess lasts longer for Mbig≥6 than for 4.5–5. Untested.
- H38.5 (new, post hoc observation): leakage of cross-network duplicates inside the association window is concentrated in recent years (5 of 10 in 2020–25). Prediction: re-querying the same events in 2027 will show some merged. Untested.
- H37.4 (new, from LS-B): hail smaller-first asymmetry is hail-specific. Prediction: present in 1955–1984 too (pre-rule) and weaker for county-days with one dominant reporter type. Untested.

**Theoretical explanations:** Three processes now separated in ComCat pair statistics: an association radius (hole with a sharp distance edge for cross-source pairs only), a location-offset distribution (sets where escaped duplicates land), and two competing order processes (masking → smaller-first; triggering → larger-first) whose balance shifts with lag and magnitude.

**Speculation (labelled):** If masking and triggering oppose each other in order statistics, there may be a lag at each magnitude where they cancel and the catalog *looks* time-symmetric; a naive analyst would read that window as "no triggering". In T35.b (Atlantic→eastern Pacific genesis deficit) a similar superposition of a designation-order effect and a physical lead–lag could explain why the directional signal appears only in one era. Speculation only; no TC designation-order mechanism has been identified, so this remains a surface resemblance.

**Unknowns:** the actual offset distribution of associated ComCat origins; whether the 11 leaks are unreviewed or deliberately kept; whether the small first events of big pairs are separate ruptures, onset picks or duplicates; the cause of hail's order asymmetry; whether W&C coefficients in the original table match the secondary quote exactly.

**Contradictions:** none with earlier entries. E138's description "smaller-first 0.6–0.9 at all M and lags ≤64 s" holds; beyond 64 s the share falls below 0.5 at all magnitudes (new, not a contradiction).

**Corrections to earlier entries:**
- Correction (2026-12-12, E139) to E138's H38.1 prediction ("count ≈0 up to 100 km and jumps in the first bin beyond (100–110 km)"): the hole part holds; the jump is not in the first bin — the peak is at 120–130 km. E138's self-evaluation had already flagged "edge exactly at 100 km" as not shown.
- Note to E138's statement that the rule leaves "a cross-network hole inside 100 km": the hole is complete only at 50–100 km; at 0–50 km 11 cross-network pairs survive (2000–25 10; 1975–99 1).

**Working assumptions relied on:** ComCat `net` = contributing source; epicentral distance only; isotropic offsets in the deduction; W&C surface rupture length as rupture extent (applies to shallow continental faults; many of these events are subduction/oceanic); lag bins as registered; hail/wind 'mag' (size, speed) comparable within a county-day; ties in time excluded; ComCat as queried on 2026-12-11 (cycle100 files).

**Sources:** 1. ComCat fdsnws CSVs from notes/cycle100 (queries in notes/cycle100/fetch_comcat.sh). 2. SPC hail (notes/cycle99/hail.zip, https://www.spc.noaa.gov/wcm/data/) and wind (notes/cycle100/wind.zip). 3. Wells & Coppersmith 1994 (URL above; coefficients via secondary summary). 4. USGS PDL indexer docs (https://usgs.github.io/pdl/indexer.html), as in E138.

**Cross-references:**
- E138 (T38): direct follow-up of both survivors; H38.1 edge claim corrected, H38.3 failed.
- E137/E138 (T37 hail/wind merge rule): shared data and method (same engine); LS-B/LS-C find an order asymmetry in hail but not wind — conflicting result for the 'general catalog arrow' idea; real shared data, no shared mechanism found.
- E121 (T33, M≥7 Poisson) and E074–E076 (T15, Båth): the P3 picture (triggering dominates order beyond ~1 min) is the aftershock structure those entries used; the 11 leaked duplicates add a few spurious near-zero-lag pairs to raw ComCat — expected impact on those entries' statistics negligible (inference, unchecked).
- E130 / E136 (resolution vs designation; edge shapes): shared method — the hole's sharp inner edge vs the shell's offset-set peak is again a shape-based separation of rule vs measurement.
- E131–E134 (T35.b directional genesis deficit): possible unification via opposing order processes — speculation; currently surface resemblance.
- E126–E129 (TC genesis core), E135 (sunspot core): surface resemblance only (exclusion zones of different origin).

**Self-evaluation:**
- "Hole at 50–100 km is the association rule": (b). Zero cross-network pairs in 50 years in 50–100 km vs smoothly declining same-network counts; the rule text predicts exactly this restriction to cross-source pairs.
- "Peak at ~125 km reflects the offset distribution": (e). It is a deduction under an isotropic-offset assumption and has not been checked against associated-origin offsets; stating it as established would be (a).
- "Leaks inside the window, concentrated in recent years": (e) for the 'recent / unreviewed' part (n = 10, post hoc); (b) for the bare count.
- "P2 weak/era-split support for sub-event reading": (b). I did not specify the era in the registration — an omission; I report all three readings rather than picking the passing one. W&C L for subduction events is a convention choice that could move individual pairs (d).
- "P3 fails; triggering confounds T*": (b) for the registered failure; the confound explanation is (e) — plausible and consistent with the larger-first shares at ≥256 s (0.17–0.21 for ≥6) but not tested with an ETAS order expectation.
- "LS-B passes": (b) as a registered verdict but practically indistinguishable from the threshold; reading it as support for a 'catalog arrow' would be (a), and the control lag points away from masking.
- "LS-C null": (b).
- Magnitude vs uncertainty: hail's 0.55 is precise (n 83k) but small; the issue is interpretation, not noise. Non-detection: wind null at 0–15 min does not show absence of any reporting order effect, just none of this size.
- Unverified number: W&C coefficients rest on a secondary source; the paper PDF text did not expose the table.
- Recurring patterns: (1) registration underspecified a choice (P2 era) — related to E138's adjustment about specifying scope; (2) a registered statistic conflated two processes (P3, like E138 LS2) — third occurrence of 'statistic not aligned with the mechanism'. (3) Edge-shape reasoning decided interpretation again (6th time).
- Connections: ComCat hole ↔ SPC core: real shared structure (documented merge rule → pair deficit); hail order ↔ ComCat order: surface resemblance so far (wind shows none, mechanism unknown); T35.b: speculation.
- Adjustment: when registering a statistic built on a crossing point or ratio, first write which known processes push it each way and include a control that isolates one of them (e.g., Δm-matched or simulated-trigger expectation).

**Thread update:** T38 continues — H38.1 follow-up done (hole confirmed; edge-position prediction corrected; survivor status closed); H38.2 open with weak era-split support (no longer a pending survivor follow-up; remains open); H38.3 failed → H38.3′; H38.5 new. T37 gets H37.4 (hail order asymmetry). No survivor awaiting full follow-up.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (era split, controls, wind replication of LS-B) [x] pre-registered (prereg.md 7:47:07 AM PST + addendum 7:49:00 AM) [x] next step
