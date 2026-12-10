### E132: Cycle 94: T35.b survivor follow-up (H35.9) — the directional NA→EP genesis deficit survives an MJO-conditioned null: with NOAA OMI (1991–2025) entering a Poisson GLM of daily EP genesis, the EP-after-NA (1–7 d) ratio for Atlantic geneses west of 75°W is 68/97.7 = 0.70 (P 0.0025; without the MJO term 0.67), so the MJO phase sequence explains only a few percent of it (registered pass); post hoc, the deficit is concentrated in weak-MJO days (0.53 vs 0.87 active). Three long shots fail: MJO state does not modulate declustered global M≥7 earthquakes (χ² P 0.50); annual sunspot number does not set MJO amplitude (r −0.18, P 0.46); shared active-MJO forcing does not weaken the within-basin genesis exclusion (EP diff +0.05, NA −0.27 on 1 pair)
- **Date:** 2026-12-09, 7:48 PM–END_TIME PST · **Cycle:** 94 · **Threads:** T35.b (survivor follow-up), T35, T33, T27; cross-references E131, E130, E129, E126–E128, E121, E106–E107, E122, E085
- **Question this cycle:** Does the E131 one-directional deficit of eastern-Pacific genesis after an Atlantic genesis remain when the MJO (the obvious common driver at this time scale) is put into the null?
- **Why this, now / provenance:** self-chosen under the standing rule to follow up an unresolved survivor first. H35.9 and its pass/fail thresholds were registered in E131. BoM's RMM file was blocked again (HTTP 403 "screen-scraper" page); NOAA PSL's OMI index downloaded by curl was used instead. Predictions in notes/cycle94/prereg.md written 7:50 PM PST, before any cycle-94 computation. Following E131's adjustment, the registration lists the known same-scale common drivers (MJO, Central American gyre, convectively coupled Kelvin waves, seasonality, ENSO); only MJO, seasonality and interannual level are modelled.

**Working assumptions (ledger):** genesis day = floor of the first synoptic ≥ 34 kt fix (cycle92 na_gen.csv / ep_gen.csv, EP east of 140°W); MJO state from OMI = octant of atan2(PC2, PC1) if amplitude ≥ 1, else "weak" (9 states; the sign convention does not matter for conditioning, but octant numbers here do NOT correspond to standard RMM/OMI phase numbers); OMI file covers 1991-01-01 to 2026-06-24, so the window is 1991–2025 (E131 used 1988–2025); EP daily genesis counts are Poisson given year, season and MJO state (ignores the within-basin short-range exclusion and any clustering, so simulated P values are approximate); a lag day L = EP day − NA day in 1..7 ("after") or −7..−1 ("before"), integer days, not E131's continuous lags; the 75°W split is inherited from E131 (post hoc there).

**Direct observations** (notes/cycle94/: prereg.md; s1_mjo.py → s1.out, ep_days.csv; s1b_ls.py → s1b_ls.out; ls3_knox_mjo.py → ls3.out; omi.1x.txt, romi.1x.txt; seeds 9401–9403):
- Data: 548 EP and 521 NA geneses 1991–2025; all EP genesis days fall inside the OMI record.
- **MJO sanity (S1):** adding MJO state × season half to the GLM lowers deviance 2685.5 → 2627.2 (LR 58.3, 24 df, P 1.1e-4). Jun–Oct observed/expected (no-MJO model) by state: weak 262/258.9 = 1.01; octants 1–8: 1.47, 1.09, 1.72, 0.97, 0.88, 0.46, 0.53, 0.70 (max/min 3.7). Registered sanity passes.
- **S1 (H35.9), NA west of 75°W (n 173):** EP after: 68 observed; expected 101.5 without MJO (0.67, P≤ 0.0008), 97.7 with MJO (0.70, P≤ 0.0025). EP before: 119 vs 102.8 (1.16) and 107.0 (1.11, P≥ 0.15).
- All NA (n 521): after 282/332.1 = 0.85 (no MJO), 282/325.9 = 0.87 (MJO, P 0.037); before 1.09 / 1.07. NA east of 75°W (n 348): after 0.93 / 0.94 (P 0.24); before 1.06 / 1.05.
- **S1b (robustness, not registered):** a finer GLM (octant × 3 amplitude classes × month, 224 df) gives after 68/93.5 = 0.73, before 1.08.
- **Post hoc split** by MJO amplitude on the NA genesis day (coarse MJO GLM): active (amp ≥ 1, n 87) after 42/48.5 = 0.87, before 1.02; weak (n 86) after 26/49.3 = 0.53, before 1.20.
- **Daily lag profile** (NA W75, observed/expected under MJO GLM): L −10…−1 hover at ≈ 12–22 vs ≈ 15 expected; L +1…+8: 8, 9, 12, 15, 8, 7, 9, 8 vs ≈ 13.4–14.6; L +9…+13 mixed (14, 6, 17, 8, 14); L +14: 23/14.0.
- **LS1:** 258 declustered M≥7 events (cycle83 keepAS mask) 1991–2025: χ² across 9 OMI states 7.31 (8 df, P 0.50); ratios 0.56–1.29, max/min among octants 2.31 (small n; the χ² criterion fails).
- **LS2:** annual mean OMI amplitude vs annual mean sunspot number 1991–2025: r = −0.184 (phase-randomised null P 0.46); DJF r = −0.247 (P 0.40).
- **LS3:** within-basin Knox (<1,500 km, <3 d, within-season time permutation, 2,000 perms), pairs whose earlier genesis day is in an EP-enhancing state (octants 1, 2, 3): EP 13/13.8 = 0.94 vs other 44/49.1 = 0.90 (diff +0.05); NA 1/2.5 = 0.41 vs 19/28.1 = 0.68 (diff −0.27, one pair).

**Retrieved information:**
- NOAA PSL OMI daily index, https://psl.noaa.gov/mjo/mjoindex/omi.1x.txt (columns year, month, day, PC1, PC2, amplitude; first line 1991-01-01, last 2026-06-24) [E2 dataset]. ROMI (https://psl.noaa.gov/mjo/mjoindex/romi.1x.txt, 2002-01-01 to 2023-08-23) fetched, not used.
- Maloney & Hartmann 2000, J. Climate 13, 1451, https://journals.ametsoc.org/view/journals/clim/13/9/1520-0442_2000_013_1451_moenph_2.0.co_2.xml [E2, abstract]: "Over twice as many named tropical systems (hurricanes and tropical storms) accompany equatorial 850-mb westerly anomalies than accompany equatorial easterly anomalies". My OMI-state contrast (1.72 vs 0.46) is the same order, an independent check that the conditioning captures the known MJO effect.
- Patricola et al. 2017 (above, E131) and an Eos summary (https://eos.org/research-spotlights/a-two-way-relationship-between-the-atlantic-and-pacific-oceans) [E3]: Atlantic SST modes raise EP vertical shear; seasonal scale only. No day-scale study of NA→EP suppression found in this cycle's two searches either (non-finding, not absence).

**Logical deductions:**
- The MJO GLM computes the expected EP rate on each lag day from that day's own MJO state, so any eastward MJO phase sequence that puts EP-active days before and EP-suppressed days after Atlantic genesis is already in the expectation. It moves the W75 after-ratio by only 0.03 (0.67 → 0.70; fine model 0.73). Therefore, within what OMI captures, the MJO does not explain the deficit.
- The no-MJO GLM (year + seasonal harmonics) reproduces the E131-scale deficit (0.67), so the new null and E131's season-swap null agree where they should; the registered comparability condition holds.
- OMI is OLR-based and filtered to 20–96 d; it cannot represent convectively coupled Kelvin waves (periods of ~3–10 d) or a Central American gyre episode as such. Those remain uncontrolled common drivers.

**Empirical findings (pre-registered vs results):**
- S1 sanity: **passes** (LR P 1e-4, max/min 3.7) [E1].
- S1 / H35.9: **passes** — EP-after 1–7 d for NA W75 under MJO GLM 0.70 ≤ 0.80, no-MJO 0.67 ≤ 0.80 [E1]. Before-direction sanity (0.85–1.15): 1.11 passes under MJO; 1.16 under no-MJO is just outside.
- LS1 **fails** (P 0.50) [E1]. LS2 **fails** (r −0.18, P 0.46) [E1]. LS3 **fails** (EP diff +0.05 < 0.1; NA reversed on 1 pair) [E1].

**Inferences:**
- The directional deficit is not an MJO (OMI-scale) artefact (moderate). It is now replicated across two null designs and in 1991–2025 as well as E131's 1988–2025 (largely overlapping data, so not independent replication).
- Post hoc: the deficit is concentrated when the MJO is weak (0.53 vs 0.87). If real, this argues against "MJO-mediated" readings and is compatible either with a storm-driven effect that MJO-active conditions override, or with a higher-frequency driver (Kelvin waves, CAG) that matters more when the MJO is quiet (low; n ≈ 86 per group, one split, no correction).
- The lag profile suggests a suppression lasting roughly a week (L +1…+8 at ≈ 0.5–0.65 of expectation, then recovering), with no pile-up before; a "displacement" reading (EP genesis delayed, not removed) would predict an excess after ~1–2 weeks; L +14 (23 vs 14) hints at it but is a single day (low).
- Global earthquakes show no MJO-state dependence at the precision 258 events allow (an effect ≳ ×1.5 between states would likely have been seen; smaller effects are not excluded).

**Hypotheses (new or revised):**
- H35.9: survives its registered MJO test; next strongest alternative is convectively coupled Kelvin waves (eastward, ~15–20 m/s, reaching EP ~2–4 d before the Caribbean/Gulf). Prediction if Kelvin waves explain it: conditioning on Kelvin-filtered OLR over 90–110°W raises the W75 after-ratio to ≥ 0.9; storm-driven predicts ≤ 0.8.
- H35.10 (new, post hoc, needs a held-out test): the deficit is larger when MJO amplitude < 1. Test on a held-out definition (IBTrACS USA agency/JTWC-era tracks) or pre-1991 years once a pre-1991 MJO index is available (OMI from 1979 exists at PSL in another file; RMM from 1974).
- LS1–LS3: retired.

**Speculation (labelled):** a developing Gulf/western Caribbean storm draws the low-level monsoon westerlies and moisture of the Central American gyre north-east into itself, starving the Pacific side for about a week; when the MJO is active it supplies enough large-scale moisture and westerly flow that both sides can spin up, which would explain why the deficit fades in active-MJO days. This predicts lower 850 hPa westerly moisture flux south of Central America in the 1–7 d after W75 Atlantic geneses than in matched days. Untested; needs reanalysis.

**Unknowns:** Kelvin-wave and CAG contributions (no index used); whether the P values are anti-conservative because EP genesis is not Poisson (within-basin exclusion makes it locally underdispersed, which if anything makes deficits harder to get by chance, but large-scale clustering goes the other way; not quantified); whether the weak/active split holds outside 1991–2025; reverse direction (EP storm → fewer NA geneses later) remains ≈ 1.0–1.2, unexplained.

**Contradictions:** none with earlier entries. The before-direction excess (1.11–1.20) appears again, as in E131 (1.13 at 3–7 d), still not significant.

**Corrections to earlier entries:** none. Note for E131's working assumption list: the octant numbering used here is not standard MJO phase numbering; no earlier entry used MJO phases, so nothing to correct.

**Sources:** 1. NOAA PSL OMI, https://psl.noaa.gov/mjo/mjoindex/omi.1x.txt. 2. HURDAT2 (NHC), https://www.nhc.noaa.gov/data/hurdat/ (files in notes/cycle92). 3. Maloney & Hartmann 2000, https://journals.ametsoc.org/view/journals/clim/13/9/1520-0442_2000_013_1451_moenph_2.0.co_2.xml. 4. Patricola et al. 2017, https://agupubs.onlinelibrary.wiley.com/doi/full/10.1002/2016GL071965. 5. USGS ComCat M≥7 1900–2026 (notes/cycle83). 6. SILSO monthly sunspot number (notes/cycle82). 7. BoM RMM (attempted, 403), http://www.bom.gov.au/climate/mjo/graphics/rmm.74toRealtime.txt.

**Cross-references:**
- E131 (T35.b): direct follow-up; its registered H35.9 passes. Shared data and lag definitions (day-binned here).
- E130, E129 (T35): their cross-basin 1–3 d deficit at ≥ 1,500 km probably includes this directional effect; shared structure (same pairs, a different null family that now agrees).
- E126–E128 (T35): LS3 tested whether a common driver weakens the within-basin exclusion; it does not, which keeps "exclusion" and "directional cross-basin deficit" as separate phenomena (surface resemblance only).
- E121, E128, E130 (T33/T35, M≥7): fourth null result for an external timing driver of large earthquakes (weekly cycle, remote trigger shell, solar/LOD in E122, now MJO). Shared method (catalog timing vs external clock); consistent results.
- E106–E107 (T27, solar cycle) and E122 (T34, Sun→storms/quakes null): LS2 adds a Sun→MJO null; shared structure is "solar driver claims fail on short records", a recurring pattern, not a unification.
- E085, E122 (common drivers ENSO/low-frequency): the common-driver-vs-coupling inference problem again; this time the common driver was modelled before looking, which is the E131 adjustment being applied.

**Self-evaluation:**
- "Deficit survives MJO conditioning": (b) for OMI-scale MJO. The title says it "survives an MJO-conditioned null", not that it is storm-driven, which is right; Kelvin waves and CAG are named, not tested, so for mechanism it is (e).
- "MJO explains only a few percent": (b), with the caveat that OMI is one index; with RMM the conditioning might differ somewhat. Not checked.
- P values: Poisson simulation ignores clustering; the magnitudes (0.67–0.73 across three models) are more reliable than the P values. Not confusing magnitude with uncertainty: the ratio rests on 68 observed pairs, and the 1991–2025 sample overlaps E131's almost completely, so this is a new null on the same data, not new data.
- Weak-vs-active split: (e) — post hoc, one split; correctly labelled as post hoc, should not be leaned on.
- LS1–LS3 failures: (b). LS1's "max/min 2.31" is noise-level with ~29 events per state; non-detection is not stated as absence beyond the effect size it could detect (rough, not computed by power simulation — that limit is itself unverified).
- Connections: earthquake timing nulls (E121/E128/E130/E122 + today) — real shared method, consistent results; solar nulls — recurring pattern; exclusion vs directional deficit — surface only.
- Recurring patterns: the E131 adjustment (list common drivers at registration) was followed; the registered test passed cleanly, which is a legitimate result and not a reason to hunt for faults. The post-hoc split is again the most interesting-looking number, the same recurring pattern as E127–E131; it is labelled.
- Working assumption untested across E126–E132: geneses as points on a 6-h grid taken from best-track first ≥ 34 kt fixes; a definition-independent genesis (reanalysis tracker) has never been used in T35.
- Adjustment: none new.

**Thread update:** T35.b: H35.9 passes MJO test (OMI); next alternative Kelvin waves (needs daily OLR, e.g. NOAA interpolated OLR, Kelvin-filtered); H35.10 (weak-MJO concentration) post hoc, needs held-out test. LS1–LS3 retired.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (literature search; two null designs) [x] pre-registered (prereg.md, 7:50 PM PST) [x] next step
