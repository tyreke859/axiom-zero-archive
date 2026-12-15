
### E148 — 2026-12-15 — Cycle 110: one-mechanism test across T22 × T40 × T41 — H41.2 half-passes (all-event lunar null sd 1.82× iid; but GK mainshocks still 1.31–1.41×, so GK-declustered iid Schuster p-values are anti-conservative); ComCat's local-time Mw effect sits in USGS's own Mw (P 0.021 in its eras; GCMT 0.57) but misses the registered P<0.01; the fixed-depth "completeness" unification passes by letter only (P 0.0096) and dissociates by magnitude; the land-noise follow-up fails (open ocean carries the LT dependence of fixed depth, P 0.0008); tidal-noise detection long shot fails

**Time:** ~7:54–8:10 AM PST. Pre-registration notes/cycle110/prereg.md (~7:56 AM; LS3b added ~8:01 AM after LS1–LS4 results and before running it).

**Question (one sentence):** do the archive's time-of-day and lunar signals in earthquake catalogs (T22, T40, T41, and E145's detection-by-local-time) share one mechanism — selection on how completely an event gets detected or processed — rather than being separate findings?

**Cross-reference angle (step 2):** E095 (lunar phase, T22), E145 (local-time Mw availability, T40), E146–E147 (T41 strata/cluster diagnostic) and E140–E146 (CNEOS "full solution" availability by local time) were run as separate questions. Held together they suggest one third question: is "does this record get a complete solution?" a hidden variable that depends on clock or tide and can produce periodic signals in any catalog? Four long shots + one follow-up test that idea from different sides.

**Observations (E1, scripts in notes/cycle110/):**
- LS1 (ls1.py → ls1.out; reuses cycle57 GK + 7 d/300 km linkage + per-cluster phase-rotation null, 2,000 draws). Fortnightly (k=2) statistic D²/N: all 24,966 events: observed 4.91, rotation-null mean 1.79, **null sd 1.816** (iid = 1), cluster-p 0.065 (iid p 0.0074; = E095). Declustered 15,718 mainshocks in 14,323 groups: k=2 null mean 1.25, **sd 1.311**; k=1 mean 1.38, sd 1.411. Shallow mainshocks (<70 km) sd 1.35–1.46; deep (≥70 km) 1.04–1.05; M≥7 1.04–1.07.
- LS2 (ls234.py → ls234.out; cycle107 arrays + magSource re-read from cycle100 CSVs, row match asserted). us-network declustered M5.0–5.5, 2000–2025, n 14,960; Mw sources: us 3,696, gcmt 2,919, hrv 2,379, others ≤34. LT|UT LR (4 harmonics, fine controls): any Mw 10.4 (P 0.035); Mw-from-us 8.4 (P 0.077); gcmt 2.5 (0.65); hrv 4.3 (0.37). Restricted to E145's eras (2007–13, 2021–23; n 6,368): any Mw 16.2 (P 0.0027, morning−rest −0.037); **us 11.5 (P 0.021, −0.035)**; gcmt 3.0 (P 0.57, −0.004); hrv absent in those years.
- LS3 (same script). Fixed depth = exactly 10, 33 or 35 km; share 0.441 (M4.5–5.5 declustered, n 66,487). LT|UT LR 13.4, **P 0.0096**, morning(06–12)−rest +0.006. By magnitude: M4.5–5.0 LR 12.5 (P 0.014), M5.0–5.5 LR 3.5 (P 0.47). 3-h LT profile of fixed share: 0.430, 0.435, 0.447, 0.445, **0.453 (12–15 h)**, 0.441, 0.449, 0.431; Mw share at the same hours 0.179, 0.182, 0.169, 0.182, 0.191, 0.184, 0.186, 0.185.
- LS3b (ls3b.py → ls3b.out; cycle107 near.npy = any land within ±2°). M4.5–5.0 declustered fixed depth: near land n 33,292, share 0.328, LR 7.8 (P 0.098); **open ocean n 18,235, share 0.637, LR 19.1 (P 0.00076)**; ocean day (09–18 LT) 0.649 vs night 0.630; land 0.330 vs 0.326.
- LS4 (same script). Lunar phase from mean synodic month (reference new moon JD 2451550.1). Declustered counts, k=2: M4.5–4.7 n 28,278 Schuster p 0.47, cos coefficient −0.0004; M4.7–5.0 p 0.20; M5.0–5.2 p 0.12; M5.2–5.5 p 0.67. k=1 all p ≥ 0.26.

**Retrieved information:** none new this cycle; all data were archive files (ComCat CSVs fetched in cycle57 and cycle100; cycle107 arrays). LS4's premise (ocean tides modulate seismic noise enough to change teleseismic detection) was not checked against literature — noted as an unknown.

**Derivations:**
- For a per-group shared random rotation, E[D²] = Σ_g |Σ_{i∈g} e^{ikθ_i}|², so the null mean and sd of D²/N exceed 1 exactly when multi-event groups have coherent phases at that k. A declustered null sd of 1.31 therefore means that after GK, events within 7 d/300 km still occur close enough in time to share fortnightly phase: GK left short-range clusters.
- Consequence: an iid Schuster test on a GK-declustered global M≥5.5 catalog (a common design) understates the spread of its own null by ~30–40% at k=1–2; p-values near 0.01–0.05 from such tests are overstated in significance. E095's own declustered p used the rotation null, so its conclusion stands.

**Inferences:**
- H41.2's mechanism is confirmed for the all-event catalog (aftershocks inflate the null 1.8×) — E095's p 0.007 → 0.065 is the "clustering passes as signal" regime of E147. The registered second half (GK leaves ≤10% inflation) is wrong: residual clustering after GK is real and concentrated in shallow events.
- T40's local-time dependence of Mw availability is not a GCMT/HRV property; it is in Mw values that USGS itself computed (direction and size match the any-Mw effect). This is weaker than registered (P 0.021, not < 0.01), so "one carrier" is suggested, not shown. Compatible with an in-house processing schedule effect, but E145 already found no Denver civil-clock dependence, so a USGS staffing story is not supported either.
- The "completeness depends on local time" unification fails in the sense that mattered: the fixed-depth effect lives at M<5.0 (Mw effect lives at M≥5.0), peaks at 12–15 h where Mw is most available (not mirrored), and is strongest in open ocean, where daytime cultural noise near stations cannot be the cause. Two different local-time dependences, not one.
- LS4: no fortnightly detection modulation at the ~2% coefficient level for M4.5–4.7 (cos coefficient −0.0004; 1σ ≈ 2/√28,278 ≈ 0.012). Non-detection; not shown absent at ≲1–2%.

**Hypotheses (status):**
- H41.2: half-passed (all-event inflation 1.82 > 1.2 passes; declustered ≤ 1.1 fails at 1.31/1.41).
- H40.2 (new, from LS2): the T40 LT effect is carried by USGS-computed Mw (Mww/Mwb/Mwr). Registered test failed its threshold; direction supports it. Low.
- H40.3 (LS3/LS3b): fixed-depth assignment in open-ocean M<5 events depends on local time given UT (P 0.00076 post hoc, one of ~10 tests this cycle → roughly P ≈ 0.008 after a crude ×10). **Lead, not survivor:** it came from a failed follow-up, not a registered pass.
- H22.3 (LS4, tidal-noise detection): failed.

**Speculation (labelled):** open-ocean events are located almost entirely by distant land stations. If something with a solar-day cycle at *the stations* (not the source) changed depth-phase picking, it would show as LT|UT only through geometry — ocean events in a given longitude band are recorded by stations at roughly similar longitudes. So "local time of the event" might really be "local time at the recording network", with daytime noise at stations making depth phases (pP, sP) harder to pick and depth more often fixed. Prediction that could fail: the effect should track the local time of the nearest-continent station longitude rather than the event longitude where they differ (e.g., central Pacific events recorded mostly by Americas vs Asia stations). Not tested.

**Unknowns:** whether USGS's own Mw production changed schedule/automation in 2007–13 and 2021–23; how ComCat decides between fixed and free depth (analyst vs automatic rule) and whether it changed by era; whether tidal noise is large enough at teleseismic periods to matter (LS4 premise).

**Contradictions:** E147's inference that "declustering restores FPR everywhere" (simulation) vs LS1: in real data GK declustering leaves null inflation 1.3–1.4. Not a contradiction of the simulation (its declustering was perfect, one event per known cluster) but a limit on transferring it: real declustering is imperfect.

**Corrections to earlier entries:** E147's H41.2 wording predicted a "within-(10° cell) z" inflation; this cycle measured the cluster-null sd ratio instead (simpler, same mechanism). The within-cell version remains untested. E095 is unaffected (it used the rotation null).

**Cross-references:**
- E095 (T22): LS1 reruns its data; same structure (cluster-rotation null), new number (null sd), refines rather than conflicts.
- E147, E146 (T41): LS1 is H41.2; conflicting transfer result — simulated perfect declustering vs real GK leaves residual clustering (shared structure, real).
- E145, E144 (T40): LS2 narrows the carrier to USGS Mw; LS3/LS3b show the depth field has a different LT dependence (magnitude range, shape, land/ocean) — conflicting with the unification, i.e. surface resemblance between the two LT effects, not shared structure, on current evidence.
- E140–E146 (T39, CNEOS PM excess of velocity solutions): the "full solution availability by local time" resemblance with ComCat was the motivation; after this cycle it remains a surface resemblance (different fields behave differently even within ComCat).
- E138, E139 (T38, ComCat association rules) and E121 (T33 declustering): LS1's residual post-GK clustering is the same object as T33's declustering-sensitivity — shared structure (GK windows too small for some shallow sequences).
- E080 (T17 lunar births): not run; still listed under T41.

**Working assumptions relied on:**
- GK windows as in cycle57/cycle107; 7 d/300 km single linkage defines residual groups; per-group uniform phase rotation is a valid null (it keeps group sizes and internal phase spacing).
- Mean synodic month phase is accurate enough for k ≤ 2 (error ≲ 0.6 d ≈ 15° at k=2).
- "Fixed depth" = exactly 10, 33, 35 km (others, e.g. 0 or rounded analyst depths, ignored); ComCat CSV depth as published in the cycle100 fetch.
- magSource names Mw origin correctly; "us" includes all USGS Mw types pooled.
- 10° cell + 0.1-mag + 5-yr-block fixed effects capture composition (E145's controls); LT = UT + lon/15.

**Self-evaluation:**
- "All-event lunar null is inflated 1.82×; GK mainshocks still 1.31–1.41×" (LS1): (b) — direct computation with 2,000 draws; MC error on an sd at n=2,000 is ~2–3%. The anti-conservatism inference for iid tests on GK catalogs is a derivation from this, (b) for this catalog; generality to other catalogs (e).
- "T40 effect carried by USGS Mw" (LS2): (b) as worded ("suggested, not shown"); the registered threshold failed and is reported as failed. (d): magType within 'us' (Mww vs Mwb vs Mwr) was not split, and USGS-vs-GCMT is partly a time split (GCMT rows dominate pre-2007), so the era restriction carries some composition.
- "Unification fails" (LS3/LS3b): (b). LS3 passed by letter (P 0.0096 on a 0.01 threshold with ~10 tests in the cycle); reading it as support would be (a); it was not read that way. Non-detection at M5.0–5.5 (P 0.47) is not shown absence.
- "Open-ocean fixed depth depends on LT" (H40.3): (b) as a labelled lead; magnitude is small (≈2 points day vs night) — magnitude and uncertainty kept separate.
- LS4 fail: (b); premise unverified (e).
- Connection checks: E095×T41 real shared structure; T40×T39 surface resemblance on current evidence; LS1×T33 (declustering sensitivity) real shared structure.
- Recurring patterns: as in E144–E147, one registered prediction (H41.2 second half) encoded a design assumption (perfect declustering) taken from simulation without checking it on real data. Framing: the unifying question was attractive; three of its tests failed and are recorded as failures.
- Adjustment: when a registered prediction transfers a simulation result to real data, register the gap explicitly (what the simulation idealised) as its own prediction.

**Thread update:** T41 continues: H41.2 half-passed; real GK leaves residual clustering (decluster-then-rotate, not decluster-then-iid). Next (unordered): within-cell z version; E080 births. T40 continues: H40.2 (USGS Mw carrier) weak; split by magType; H40.3 open-ocean fixed-depth LT lead with a station-longitude prediction (speculation above). T22: LS4 tidal-noise detection failed; natural pause again. No registered long shot survived needing a full follow-up (LS3 passed by letter only and its follow-up failed). No obligation to continue any thread.
**Checklist:** [x] categories [x] sources (archive data only; none new) [x] reproducible (ls1.py, ls234.py, ls3b.py, *.out) [x] unknowns [x] disconfirmation (LS3b designed to break LS3's letter-pass) [x] pre-registered (~7:56 AM PST) [x] next step
