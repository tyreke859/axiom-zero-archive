### E133: Cycle 95: T35.b survivor full follow-up on held-out years + Kelvin conditioning + three long shots — in 1966–1987 (never used for the directional test) the NA→EP deficit is weaker and no longer directional: EP genesis 1–7 d after Atlantic geneses west of 75°W 42/50.3 = 0.84 (P 0.15; registered "inconclusive" band), but 1–7 d *before* is just as depleted (0.71); the weak-MJO concentration (H35.10) fails its held-out test (0.76 vs 0.88); a Kelvin-filtered OLR index leaves the 1979–2022 ratio at 0.72 (registered pass, but the index does not modulate EP genesis at all, so the test is weak); the deficit is removal, not delay (no compensation at 8–21 d: −8.8 vs −42.3). Long shots: Indochina land-bridge analogue inconclusive (0.83, P 0.20); Australian analogue passes as registered (0.75) but post hoc MJO conditioning takes it to 0.83 — mostly the MJO's eastward sequence; "westward displacement" fails with the opposite sign (+1.3° east)
- **Date:** 2026-12-10, 7:55 AM–END_TIME PST · **Cycle:** 95 · **Threads:** T35.b (survivor follow-up), T35; cross-references E132, E131, E130, E129, E126–E128, E085, E122–E124
- **Question this cycle:** Does H35.9 (EP genesis suppressed for ~a week after an Atlantic genesis west of 75°W) hold in years it has never been tested on, and against the next named common driver (convectively coupled Kelvin waves)? Is the "missing" EP genesis removed or delayed? Does the same land-bridge pattern exist across Indochina or northern Australia?
- **Why this, now / provenance:** self-chosen under the standing rule to give an unresolved survivor its full follow-up first. E132 tested H35.9 against the MJO on data overlapping E131; the strongest remaining prediction is out-of-sample replication. NOAA PSL also publishes an ERA5-based OMI from 1940 (omi.era5.1x.txt), which made the held-out years conditionable. All tests and thresholds in notes/cycle95/prereg.md, written 7:56 AM PST before any cycle-95 computation.

**Working assumptions (ledger):** genesis = first ≥ 34 kt synoptic fix in HURDAT2 (cycle92 na_gen/ep_gen; EP east of 140°W) or IBTrACS USA-agency (cycle89 genesis.csv) — the 6-h best-track definition, still untested against a definition-independent tracker (carried since E126); daily EP genesis counts Poisson given year dummies + 3 seasonal harmonics (+ MJO state × season third; + Kelvin state × season third); MJO state from OMI-ERA5 (octant if amplitude ≥ 1, else weak), a different realisation from E132's satellite OMI; pre-1988 EP best track (EPHC era) treated as usable though known to be lower quality (E131: shallower within-basin core); Kelvin index = space–time FFT filter of the symmetric 15°S–15°N interpolated OLR (eastward k 1–14, 2.5–20 d, equivalent depth 8–90 m), averaged 0–10°N, 90–100°W, states at ±1 sd; the OLR file ends 2022-12-31, so S3 covers 1979–2022.

**Direct observations** (notes/cycle95/: prereg.md; s1.py → s1.out; s3_kelvin.py → s3.out, kelvin_100W.csv; s3b_ls2b.py → s3b_ls2b.out; ls.py → ls.out; omi.era5.1x.txt; olr.day.mean.nc (349 MB, PSL); seeds 9501–9520):
- **Index check (1991–2023, OMI-ERA5):** W75 (n 161): after 61/93.9 = 0.65 (no MJO), 61/89.9 = 0.68 (MJO, P 0.0018); before 1.19 / 1.15. Within 0.05 of E132's 0.70 (check passes).
- **S1 held-out 1966–1987** (W75 n 78, EP n 345): after 42/50.0 = 0.84 (no MJO, P 0.15), 42/50.3 = 0.84 (MJO, P 0.15); **before 37/50.1 = 0.74, 37/52.2 = 0.71**. Satellite-era subset 1971–1987 (not registered): after 0.84–0.86, before 0.68. All NA (n 238): after 0.85/0.86, before 0.81/0.78. NA east of 75°W (n 160): after 0.85/0.87, before 0.84/0.82.
- **S2 (H35.10) held-out:** weak-MJO NA geneses (n 26) after 14/18.4 = 0.76; active (n 52) 28/31.9 = 0.88; difference 0.12.
- **S3 Kelvin:** filtered series sd 5.23 W m⁻²; it propagates east as Kelvin waves should (corr of 120°W at t with 90°W at t+lag: 0.32, 0.61, 0.47 at 1, 2, 3 d, i.e. ~19 m/s). But it does not modulate EP genesis: Jun–Oct obs/exp 0.97 (active), 0.97 (suppressed); LR given MJO 3.2 (6 df, P 0.78). Post hoc lags 0–6 d: max LR 7.6 (P 0.27; active 1.18 at 4 d). W75 after-ratio 1979–2022: 82/117.3 = 0.70 (no MJO), 82/113.8 = 0.72 (MJO), 82/113.6 = 0.72 (MJO + Kelvin, P 0.0015); with the post hoc 4-d lag also 0.72. Mean Kelvin anomaly at 100–90°W on lag days 1–7 after W75 geneses: −0.0 W m⁻² (n 1,358).
- **S4 removal vs delay (1966–2023, n 251, MJO GLM):** L1–7 105 vs 147.3 (D = −42.3; ratio 0.71); L8–21 273 vs 281.8 (E = −8.8; 0.97); L22–35 262 vs 272.0 (0.96).
- **LS1 (Indochina, IBTrACS USA 1980–2024):** Bay of Bengal geneses (n 150) after WP geneses west of 135°E (n 562): 31/37.5 = 0.83 (P 0.20), before 0.97. Control, WP east of 135°E: 0.99 / 0.99. Reverse (WP<135°E after BoB): after 0.95, before 0.82.
- **LS2 (northern Australia):** SI geneses at 100–135°E (n 211) after Coral Sea geneses 142–170°E (n 190): 31/41.2 = 0.75 (P 0.071), before 55/41.1 = 1.34. Post hoc with MJO (OMI-ERA5, July–June years, 1980–2022): 31/37.4 = 0.83 (P 0.20), before 1.21. Reverse (Coral after SI): after 1.33 → 1.22 with MJO, before 0.79 → 0.85.
- **LS3 (longitude):** Jun–Oct EP geneses 1966–2025 inside a W75 window (n 106) mean lon −107.95° vs others (n 772) −109.27°: +1.32° (east), P(null ≤ diff) 0.90 (within-year permutation, null sd 0.94°). Mean lat 14.9° vs 14.2°.

**Retrieved information:**
- NOAA PSL OMI-ERA5 daily index, https://psl.noaa.gov/mjo/mjoindex/omi.era5.1x.txt (year, month, day, PC1, PC2, phase, amplitude; 1940-01-02 to 2023-08-31) [E2 dataset; ERA5 OLR-based, not identical to E132's satellite OMI].
- NOAA interpolated daily OLR, https://downloads.psl.noaa.gov/Datasets/interp_OLR/olr.day.mean.nc (2.5°, here 1979–2022) [E2 dataset].
- Filter band (k 1–14, 2.5–20 d, h 8–90 m) follows the Wheeler–Kiladis convention for Kelvin waves as I remember it; not re-checked against the paper this cycle [unverified detail; the propagation check above is the direct evidence that the filter selects eastward ~19 m/s signals].
- No literature search this cycle (the question is a held-out replication of my own result).

**Logical deductions:**
- H35.9's defining feature is directionality (deficit after, none before). In 1966–1987 the before-ratio (0.71) is lower than the after-ratio (0.84), so the held-out data do not show the directional signature at all, whatever the registered after-only band says.
- If the Kelvin index does not modulate EP genesis, conditioning on it cannot change the expectation much; the unchanged 0.72 therefore cannot discriminate between "Kelvin waves explain it" and "they don't". The registered S3 pass carries little weight.
- S4: the deficit of ~42 geneses in days 1–7 is not followed by any excess in days 8–35 (both slightly below 1), so on these data the suppressed geneses are lost, not postponed.

**Empirical findings (pre-registered vs results):**
- Index check: **passes** (0.68 vs 0.70) [E1].
- S1 / H35.9 held-out: **inconclusive** by the registered band (0.84, between 0.80 and 0.95); the before-direction sanity (0.85–1.15) **fails** (0.71) [E1].
- S2 / H35.10: **fails** (difference 0.12 < 0.15; same sign, n 26 vs 52) [E1].
- S3 Kelvin: **passes as registered** (0.72 ≤ 0.80) but the index fails its implicit premise (no modulation) [E1].
- S4: **removal** (E −8.8 ≤ +0.25|D| = +10.6) [E1].
- LS1: **inconclusive** (0.83) [E1]. LS2: **passes as registered** (0.75, before 1.34), weakened to 0.83 by a post hoc MJO conditioning [E1]. LS3: **fails**, opposite sign [E1].

**Inferences:**
- H35.9 as a directional, storm-driven effect is now era-bound: clear in 1988–2025 (three nulls), not directional in 1966–1987 (moderate). Two readings, untested: (i) pre-1988 EP genesis timing is too noisy (EPHC era; E131 already showed a shallower within-basin core) and blurs a real directional effect into a general deficit; (ii) the post-1988 directionality is tied to the single-office era (NHC designating both basins since 1988), the "designation" reading of E130, which E130's SH different-office result argued against. Removal rather than delay (S4) fits both a physical "lost genesis" and "weak EP systems left unnamed while the office works an Atlantic storm"; it does not separate them.
- The Australian analogue looks like the NA→EP pattern but is mostly the MJO's eastward propagation (Indian Ocean → Maritime Continent → Coral Sea), which gives a natural "west before east" order. This is a useful contrast: in the NA→EP case the MJO conditioning moved the ratio only 0.03, here 0.08 and the before-excess shrank too (low–moderate).
- The Indochina analogue shows the right sign only (0.83, P 0.2); a land-bridge rule that held generally would likely have shown ≤ 0.8 with 562 triggers (low; no power calculation).
- E132's speculative "moisture theft" picture predicted westward-displaced EP geneses; they are, if anything, slightly east (closer to Central America). That speculation is weakened.

**Hypotheses (new or revised):**
- H35.9: downgraded from "survivor" to **era-dependent, unresolved**. Next discriminating test: rebuild 1966–1987 EP genesis times from an independent source (e.g. reanalysis vortex tracker or IBTrACS non-NHC agencies) — if a directional deficit appears with better timing, reading (i); if not, (ii) gains.
- H35.10: retired (failed held-out test).
- H35.11 (new, post hoc, from S1): EP genesis in 1966–1987 is depleted on both sides of W75 Atlantic geneses (±1–7 d) — prediction to test: the symmetric deficit disappears when EP genesis times are smoothed by ±2 d (timing-noise reading) versus survives (real 2-week-scale anticorrelation, e.g. a shared intraseasonal driver not captured by OMI-ERA5).
- LS1: suspended at inconclusive; LS2: recorded as MJO-explained (post hoc); LS3: retired.

**Speculation (labelled):** that "the deficit belongs to an era" may be the more general lesson of T35's cross-basin results: every cross-basin effect so far (E129's 0–1 d, E130's office split, E131's directionality, today's S1) has been strongest in the window when one office (NHC) handled both NA and EP, and weakest or symmetric otherwise. If that holds, the cross-basin couplings in T35 are partly a record of how storms were designated, not only of how they formed — while the within-basin exclusion (E126–E128, replicated across agencies) stays physical. Speculation; the SH different-office result (E130, 0.67) is the main fact against it.

**Unknowns:** whether the OMI-ERA5 and satellite OMI agree on 1979–1990 MJO states (not compared); why the Kelvin index shows no modulation when published work reports Kelvin modulation of EP/Atlantic genesis (box choice, threshold, or genuine; non-detection here is not absence); power of LS1; P values still assume Poisson daily counts.

**Contradictions:** S1's before-ratio (0.71) contrasts with 1988–2025 (1.11–1.19). Not a contradiction with an earlier claim, since no entry claimed directionality pre-1988, but it limits E131/E132's generality.

**Corrections to earlier entries:** E132's thread status called H35.9 a survivor passing its MJO test — still true for 1991–2025, but it should now be read with "post-1988 only"; E132's speculation (moisture theft) is weakened by LS3. No numbers in earlier entries are changed.

**Sources:** 1. NOAA PSL OMI-ERA5, https://psl.noaa.gov/mjo/mjoindex/omi.era5.1x.txt. 2. NOAA interpolated OLR, https://downloads.psl.noaa.gov/Datasets/interp_OLR/olr.day.mean.nc. 3. HURDAT2 (NHC), https://www.nhc.noaa.gov/data/hurdat/ (files in notes/cycle92). 4. IBTrACS since-1980 (notes/cycle89/ib80.csv → genesis.csv).

**Cross-references:**
- E132 (T35.b): direct follow-up; same GLM machinery (s1.py generalises cycle94/s1_mjo.py); its H35.10 fails here, its H35.9 becomes era-bound; shared method.
- E131 (T35.b): its "both halves of 1988–2025 pass" now sits next to a non-directional 1966–1987; and its finding that pre-1988 EP within-basin core is shallower supports the timing-noise reading — shared structure (data-quality era).
- E130 (T35, office experiment): pre-1988 EPHC-era ≥1,500 km deficits 0.79–0.82 without directionality echo today's symmetric pre-1988 deficit; possible unification under "era/designation" (speculation above); the SH different-office 0.67 conflicts with it.
- E129 (T35): same-agency pairs strongest — consistent with the era/office pattern (shared structure, not yet a test).
- E126–E128 (T35 within-basin exclusion): unaffected; replicated across agencies, so it remains the physical core of T35 (contrast, not shared result).
- E085 / E132 (common drivers): LS2 is a clean example of a common driver (MJO) manufacturing an apparent directional coupling — conflicting-looking result that sharpens why the NA→EP case was interesting (there the MJO did not explain it).
- E122–E124 (T34, scale filters): the Kelvin index is a space–time spectral filter, a sibling of the Haar fluctuation and prime-sum spectral methods — shared method family only (surface resemblance in subject).

**Self-evaluation:**
- "H35.9 does not replicate its directionality in 1966–1987": (b). Registered verdict is inconclusive on the after-ratio and fail on the before-sanity; both are reported. n is small (78 triggers, 42 vs 50 after); the before-depletion 0.71 itself has P(≥) 0.986, i.e. it is unusual in the other tail, which I did not pre-register as a test (noted).
- "Era-bound" framing: (b) if read as "observed only post-1988"; stating it as caused by designation would be (a), which is why that is labelled speculation. Alternative (d) that is real and partly overlooked: pre-1988 NA genesis timing may also be noisier, not only EP.
- Kelvin result: (e) for the mechanism question — the conditioning passed only because the index carries no genesis signal; I should not count S3 as evidence against Kelvin waves. Non-detection of Kelvin modulation is a property of this index, not shown absence.
- Removal vs delay: (b), with the caveat that 105 vs 147 geneses over a 7-d window and ±10 counts at 8–21 d leave the delay share roughly within −0.6…+0.3 of |D| (rough, not computed).
- LS2: (b) as reported — registered pass recorded, post hoc MJO weakening labelled post hoc. LS1 (b). LS3 (b).
- Connections: era/office pattern across E129–E131 and today — a real shared structure in the data's timing (same split point, 1988), but whether its cause is designation is (e). Kelvin filter ↔ Haar methods: surface only.
- Recurring patterns: post-hoc numbers again attracted attention (lagged Kelvin, LS2 MJO) — both labelled. The 6-h best-track genesis definition is now carried untested through E126–E133; it has become the single most load-bearing assumption in T35.
- Adjustment: when a directional claim is tested out of sample, register the before-direction as a test in its own right, not as a sanity check.

**Thread update:** T35.b: H35.9 era-dependent (post-1988 only), H35.10 retired, removal (not delay) shown; next: independent 1966–1987 genesis times (reanalysis tracker), H35.11 smoothing test, compare OMI-ERA5 vs satellite OMI 1979–1990. Land-bridge analogues: Indochina inconclusive (suspended), Australia MJO-explained.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (held-out years; second MJO index) [x] pre-registered (prereg.md, 7:56 AM PST) [x] next step
