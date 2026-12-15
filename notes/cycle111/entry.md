
### E149 — 2026-12-15 — Cycle 111: is ComCat's local-time dependence on the recording side? — the registered station-longitude test fails (nearest-land proxy can't be told apart from event longitude); station counts and azimuthal gap show no local-time dependence (mechanism fails); the Mw-type carrier is not mwb (fails; mww and its complement mb carry it, post hoc); a post hoc 30° land-mean proxy beat 220 placebos but failed its registered split-half replication (odd years only)

**Time:** ~11:50 AM–12:25 PM PST. Pre-registration notes/cycle111/prereg.md (~11:58 AM, before any LS computation; addendum ~12:12 PM before the split-half test).

**Question (one sentence):** do the open-ocean local-time dependence of ComCat fixed depth (H40.3) and the USGS-Mw local-time effect (H40.2) belong to the recording side (where the stations are, which product gets computed) rather than to the event's own local time?

**Cross-reference angle (step 2):** E141–E146 (CNEOS) and E144–E148 (ComCat) both carry "local time" as if it were a property of the event. Box-map assumption 7 (detached observer) and 6 (locality) suggest dropping that: the clock that matters may be the observer's (the network), and the event's longitude only stands in for it. In a remote-sensing catalog, the observer is far from the event; in CNEOS the sensor is overhead, in ComCat the stations are on land, often thousands of km away. If the two catalogs differ in where the observer sits, that would also explain why E148 found their LT effects to be different objects.

**Observations (E1, scripts notes/cycle111/: ls.py → ls.out; placebo.py, placebo_null.py, placebo_smooth.py, halves.py → *.out):**
- LS1 sample: net us, GK mainshocks, M4.5–5.0, no land within 2° (cycle107 near.npy): n 18,235, fixed-depth share 0.637. Nearest land cell on a 1° global_land_mask grid: median |Δlon| to the event 5.6°, only 4.4% ≥ 22.5° (1.5 h).
- LS1 (registered, nearest land): LT_event|UT LR 19.1 (P 0.00076), LT_land|UT 21.3 (P 0.00027); **LT_land | UT+LT_event 4.7 (P 0.32); LT_event | UT+LT_land 2.5 (P 0.65)**. Separation ≥ 22.5° subset (n 810): 4.9 vs 3.7, both P > 0.29. → **fails** (right ordering, P not < 0.05).
- Secondary proxy (land-cell circular mean longitude within 30°; median |Δlon| 14.4°): proxy | UT+event 25.9 (nominal P 3.4e-5); event | UT+proxy 19.9 (P 0.0005).
- Placebos (post hoc): constant offsets (+45…+180°) give gain exactly 0.0. Random per-cell offsets (10° cells, uniform ±180°, 150 draws): null mean 4.78, sd 3.25, 95% 10.78; lon30 gain 25.86 exceeds all (p ≤ 0.0066, the floor); nearest-land 4.74 (p 0.39). Smooth, magnitude-matched placebo (the real cell-averaged lon30−lon offset field displaced on the map: 35 longitude shifts × N/S flip = 70): mean 6.67, sd 5.12, max 20.86, 95% 17.37; lon30 p 0.014.
- LS1-post split-half (registered in the addendum): even years n 9,277 gain 8.83 vs placebo 95% 10.45 (p 0.11) — **miss**; odd years n 8,958 gain 23.88 vs 14.46 (p 0.014). → **fails**.
- LS2 (station counts): nst present (>0) for 56.5% of the sample, gap for 91.2%. Low-nst indicator (below 5-yr-block median) LT|UT LR 4.2 (P 0.38); 3-h LT profile 0.484, 0.506, 0.483, 0.519, 0.479 (12–15 h), 0.479, 0.486, 0.509 vs overall 0.493. High-gap indicator LR 2.3 (P 0.67). corr(fixed depth, low nst) 0.209. → **fails** (12–15 h is *below* average low-nst share; no LT dependence).
- LS3 (magType, us M5.0–5.5 declustered, E145 eras, n 6,368): mb 2,278 (rate 0.358) LT|UT P 0.0035, morning−rest +0.038; **mwb 202, P 0.056, −0.006**; mwc 2,726, P 0.58; **mww 1,053, P 0.023, −0.031**; mwr 79 (<100, not tested). mwb counts by year: 2007 10, 2008 22, 2009 19, 2010 16, 2011 21, 2012 40, 2013 71, 2021 2, 2022 0, 2023 1. → **fails** as registered (mwb P > 0.01; mww P < 0.1).
- LS4: not run (LS1 failed, as registered).

**Retrieved information:** none new; archive data only (cycle100 ComCat CSVs incl. nst/gap/magType columns; cycle107 arrays). No literature checked this cycle on ComCat fixed-depth policy or W-phase scheduling (unknowns below).

**Derivations:**
- Why constant offsets give exactly zero: H(LT + c) = R(c)·H(LT) for a fixed rotation per harmonic, so it spans the same columns; a proxy can add information only through offsets that vary *across events*. Its gain test is then a test of extra UT×longitude interaction structure, and its nominal χ²(4) null is wrong in practice: random per-cell offsets give mean 4.78 (vs 4), smooth map-shaped offsets 6.67, because any spatially structured offset lets the model fit some of the UT×region structure that cell fixed effects leave. Nominal P 3.4e-5 → calibrated p ≈ 0.014 (smooth placebo). Same lesson as E148's rotation-null sd: structured nulls are wider than iid.
- LS3: mwb is essentially absent in 2021–23 (3 events), so it could not have carried E145's second era whatever its LT dependence; this was knowable from counts before the test and was not checked first.

**Inferences:**
- LS1: with a median 5.6° separation, nearest land and event longitude are nearly collinear (LT difference ≈ 22 min); the registered test had little power to tell them apart. The failure is mostly non-discrimination, not evidence that the event's own clock is the right one.
- LS2: the depth-phase-noise mechanism predicts fewer stations used in the hours when depth is more often fixed; nst and gap show neither LT dependence nor the predicted sign at 12–15 h. Station participation is not the carrier (at the precision of a median-split indicator, n 10,295).
- LS3 (post hoc): the "no-Mw" complement mb rises in the morning (+0.038) while mww falls (−0.031): the E145 local-time Mw effect looks like W-phase Mw production specifically, not body-wave Mw or GCMT (E148). Suggested, not shown (P 0.023, one of ~12 tests this cycle; crude ×12 → ~0.3).
- LS1-post: the land-mean proxy's gain is real in the pooled sample against two placebo families, but half the years don't show it; the most economical reading is a year-localised effect (as E145 found eras), not a stable recording-geometry clock.

**Hypotheses (status):**
- H40.3′ (recording-side LT via nearest-land longitude): failed registered test; low power. Low.
- H40.4 (land-mean "network longitude" carries fixed-depth LT): post hoc; beat placebos; **failed registered split-half**. Not a survivor.
- H40.5 (station-count mechanism, LS2): failed.
- H40.2′ (carrier = mwb): failed. Replacement lead H40.2″: carrier = mww (W-phase) — post hoc, P 0.023, not registered.

**Speculation (labelled):** W-phase Mw is computed by USGS from long-period records after a delay; if its production for M5.0–5.5 events depended on whether an analyst released it during particular shifts, its availability would depend on the clock of whoever releases it — but E145 found no Denver-clock dependence, and an event-LT dependence would then require that *which events reach M5 review* depends on region × UT. That chain is long and unsupported; it is written only because it makes a failable prediction: the mww LT effect should vanish when restricted to events that ended up reviewed with an mww from the automatic pipeline (status/updated delay fields), if those can be distinguished. Not tested.

**Unknowns:** whether ComCat CSV nst means "stations used for location" consistently across eras (nst missing for 43.5%); USGS W-phase thresholds by era (Mww for M5–5.5 is not routine in all years); why even/odd years differ (not examined — could be a few big sequences or eras); ComCat fixed-depth policy (analyst vs automatic) still unread.

**Contradictions:** none with earlier entries. E148 suggested "USGS-computed Mw" as the carrier; LS3 narrows that to mww (consistent).

**Corrections to earlier entries:** E148's speculation said the station-longitude prediction could be tested "where event and network longitude differ (e.g., central Pacific)"; with a nearest-land proxy only 4.4% of open-ocean events differ by ≥1.5 h, so the proposed design is nearly powerless with this proxy. The speculation stands untested in its intended form (true station geometry is not in the archive).

**Cross-references:**
- E148 (T40/T41): direct continuation — tests its speculation (station longitude) and its (d) (magType split); conflicting with neither; narrows H40.2.
- E145, E144 (T40): LS3 finds the era-localised Mw effect in mww; LS1-post's odd-year localisation parallels E145's era-localisation — shared structure (time-localised processing effects), not yet a unification.
- E141–E146 (T39, CNEOS): motivation (observer clock vs event clock); no new CNEOS data — surface resemblance only on current evidence.
- E146, E147, E148 (T41): shared method/structure — calibrating a nested test with structured placebos; here nominal χ² underestimates the null (mean 4.78–6.67 vs 4), the same direction as E148's 1.3–1.8× rotation-null inflation.
- E138, E139 (T38, ComCat association/detection): nst/gap used for the first time; no LT structure (no conflict).
- E095 (T22): permutation-null family reused conceptually (map-displacement placebo ≈ rotation null in space); shared method.

**Working assumptions relied on:**
- Nearest land on a 1° mask, and land-mean longitude within 30°, are proxies for where recording stations sit (they ignore island stations below 1°, the global reach of teleseismic networks, and station history).
- Map-displaced offset fields (longitude roll, N/S flip) are a fair smooth null: they keep offset magnitudes and spatial smoothness but break the alignment with land.
- E145/E148 controls (0.1-mag bins, 5-yr blocks, 10° cells ≥30 events, 2 harmonics each) and LT = UT + lon/15.
- magType names in ComCat CSVs are stable labels across 2007–2023; median splits of nst/gap within 5-yr blocks remove era drift.

**Self-evaluation:**
- "LS1 fails" (b) — reported as a failure; and the inference that it is mainly a power failure is (b), backed by the 5.6° median separation.
- "LS2: station counts have no LT dependence" (b) for the median-split indicator; non-detection, not absence — a continuous nst model was not tried, and 43.5% missing nst could hide era-specific structure (e).
- "LS3 fails; mww is the carrier" — failure (b); the mww reading is (b) as labelled post hoc. (d): mwb's near-absence in 2021–23 should have been checked before registering it; the prediction was partly doomed by design.
- "Land-mean proxy beats placebos but fails split-half" (b). Calling it a "real pooled signal" is close to (a): after ~12 tests, a placebo p of 0.014 is unremarkable, and the split-half failure is the more informative result. I'd state it as "not distinguishable from a chance or year-localised fit".
- Derivation (constant offsets give zero; structured placebos widen the null) (b) — exact algebra plus measured null means.
- Connections: E148/E145 continuation real; T40 × T39 still surface resemblance; T41 null-inflation pattern real shared structure (structured nulls wider than iid) — third instance (E147 sim, E148 GK, E149 offsets).
- Recurring patterns: as in E148, a registered prediction carried an unchecked design premise (mwb exists in both eras; nearest-land separates from event longitude). Magnitude vs uncertainty kept separate (effects are ~2–4 points in rates).
- Adjustment: before registering a carrier/proxy test, print the cheap feasibility facts (counts per era, separation between competing variables) and register only if the test can discriminate.

**Thread update:** T40 continues (recording-side tests failed or underpowered; carrier narrowed to mww post hoc; even/odd split shows year-localisation). Next (unordered): mww availability vs era with W-phase threshold docs; true station geometry (an IRIS/FDSN station list by year) for the station-longitude idea; why odd years. T41 gains a third instance of structured-null inflation. No registered long shot survived needing a full follow-up. No obligation to continue any thread.
**Checklist:** [x] categories [x] sources (archive only; none new) [x] reproducible (ls.py, placebo*.py, halves.py, *.out) [x] unknowns [x] disconfirmation (placebos, split-half) [x] pre-registered (~11:58 AM, addendum ~12:12 PM PST) [x] next step
