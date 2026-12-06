### E082: Cycle 44: T18 / H18.1 — what caused the 2026 rise in length of day? Of the +0.478 ms rise in the 365-day mean LOD (window ending 2025-10-21 → window ending 2026-10-21), the IERS Conventions zonal-tide model explains +0.005 ms. The ESMGFZ atmosphere+ocean+hydrology angular-momentum functions explain +0.179 ms, almost all of it atmospheric winds (AAM motion term +0.219), during a developing strong El Niño (NOAA ONI ASO 2026 +2.46). That leaves ≈ +0.29 ms not accounted for by tides or surface fluids, consistent with a core/decadal component. The tide- and EAM-corrected residual went from −0.25 ms (2022) to +0.37 ms (2026)
- **Date:** 2026-11-20 20:10 PST · **Cycle:** 44 · **Threads:** T18
- **Question this cycle:** How much of the 2025→2026 rise in the 365-day mean length of day is zonal tides, how much is atmosphere/ocean/hydrology, and how much is left over?
- **Why this, now:** E081 left H18.1 open and rested its "probably not tidal" inference on a tidal amplitude I recalled but hadn't checked. Both parts can be tested directly with official model code and public data.

**Direct observations** (notes/cycle44/):
- b1_tides.py: Python port of IERS Conventions RG_ZONT2.F (62 zonal-tide terms, coefficients parsed from the official Fortran file) with FUNDARG.F Delaunay arguments. **Validation:** it reproduces the routine's published test case exactly (T = 0.07995893223819302: DUT 0.07983288 s, DLOD 5.03533111e-05 s; expected 7.983287678576557e-02 and 5.035331113978199e-05).
- The 18.6-yr term (Ω only) in the official table: LOD coefficient −14.9471e-5 s, so amplitude **0.1495 ms** (E081's recalled "~0.15 ms" confirmed). Total zonal-tide LOD over 1962–2026 ranges −0.93…+0.92 ms (dominated by fortnightly/monthly terms, which average out in 365-day means).
- 365-day means of C04 LOD, windows ending on the stated dates (ms):

| series | 2021-10-21 | 2022-08-15 | 2025-10-21 | 2026-10-21 | Δ(25→26) |
|---|---|---|---|---|---|
| LOD (total, C04) | −0.184 | −0.288 | −0.106 | +0.372 | +0.478 |
| zonal tides (model) | — | −0.081 | −0.148 | −0.142 | +0.005 |
| LOD − tide | −0.138 | −0.207 | +0.041 | +0.514 | +0.473 |
| EAM sum (AAM+OAM+HAM, mass+motion) | +0.101 | +0.043 | −0.033 | +0.146 | +0.179 |
| AAM motion (winds) | +0.009 | −0.053 | −0.045 | +0.174 | +0.219 |
| AAM mass | +0.030 | +0.029 | +0.028 | +0.027 | −0.001 |
| OAM mass / motion | −0.003/−0.008 | −0.008/−0.014 | −0.021/−0.017 | −0.036/−0.016 | −0.015/+0.001 |
| HAM mass | +0.072 | +0.087 | +0.021 | −0.004 | −0.025 |
| **LOD − tide − EAM** | −0.239 | −0.250 | +0.075 | +0.368 | **+0.294** |

- b2_eam.py: ESMGFZ operational EAM, 2020-01-01 → 2026-11-19 (AAM/OAM 3-hourly, HAM daily), daily means, z components converted with ΔLOD = 86400 s × χ3. **Unit/sign check:** against tide-corrected C04 LOD (n = 2486 days), high-passed (91-day running mean removed) r = 0.983, slope 1.01. Raw r = 0.854, slope 0.93. So the conversion and sign are right, and the surface fluids carry nearly all sub-seasonal LOD variance.
- Quarterly means of AAM motion (ms): July–Sept is −0.41…−0.67 in 2020–2025 but **−0.018 in 2026**, an anomaly of roughly +0.5 ms in that quarter. Oct–Dec 2026 isn't in yet.
- NOAA CPC ONI (oni.txt): 2025 La Niña-ish (OND 2025 −0.61), then a rapid rise: MAM 2026 +0.46, JJA +1.80, JAS +2.16, **ASO 2026 +2.46**.

**Retrieved information:**
- IERS Conventions (2010) software RG_ZONT2.F (Class 3 model; outputs DUT, DLOD, DOMEGA; 62 terms): https://iers-conventions.obspm.fr/content/chapter8/software/RG_ZONT2.F [E2]. FUNDARG.F: https://iers-conventions.obspm.fr/content/chapter5/software/FUNDARG.F [E2]
- ESMGFZ EAM files (header: "dimensionless earth rotation excitation functions"; AAM "Atm. surface pressure tides are subtracted, inverted barometer correction over ocean applied"; HAM mass-term mean 2003–2014 subtracted): https://esmdata.gfz.de/files/ESMGFZ/EAM/ [E2, model product]
- NOAA CPC ONI: https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt [E2]

**Mathematical derivations:**
- Same ΔUT1–LOD relation as E081. ΔLOD/LOD0 = χ3 with LOD0 = 86400 s. Its sign and scale are confirmed empirically by the slope ≈ 1.0 above, not just assumed.

**Logical deductions:**
- Zonal tides can't explain the 2026 rise: their 365-day mean changed by +0.005 ms, about 1% of +0.478. Over 2022→2026 the tide term actually went down (−0.081 → −0.142, approaching the 2024–25 lunar standstill phase), so removing tides makes the rise since 2022 *larger* (+0.72 vs +0.66 ms).
- The tide- and EAM-corrected residual rises +0.29 ms in the last year and +0.62 ms since 2022. Whatever the residual's cause, it isn't zonal tides, and it isn't atmosphere/ocean/hydrology *as modelled by ESMGFZ*.

**Empirical findings:**
- H18.1 (the "mostly non-tidal" part) is **supported** [E1 on official model code, validated; high].
- The 2026 rise is a mixture: ≈ 38% (0.179/0.473) surface fluids, almost all zonal winds, and ≈ 62% residual [E1 on E2 model data; moderate. The split depends on one EAM product].

**Inferences:**
- The atmospheric part is plausibly the El Niño that is developing in 2026. Strong El Niño events are known to strengthen tropospheric westerlies and lengthen the day by a few tenths of a ms. The timing (AAM anomaly building through JAS 2026 alongside ONI) fits. (moderate. I didn't compute the AAM–ONI regression or check the QBO, so "El Niño" is the leading but untested attribution)
- The residual (+0.6 ms since 2022) is most simply read as the core/decadal component that E081 suspected, now shown to be turning *upward*, i.e. the core-driven part of the short-day episode reversed around 2022–23. (low–moderate. Residuals also absorb EAM model errors and omitted terms such as sea-level/SLAM and long-period AAM drift)
- Near term: if El Niño peaks in winter 2026–27 as typical, the atmospheric contribution should increase the 365-day mean LOD further over the next few months, then fade in 2027. That is a prediction worth checking, not a finding. (moderate)

**Hypotheses:**
- H18.3: Over 1980–2026, interannual AAM-motion LOD regresses on ONI with a lag of ~0–3 months, and the 2026 anomaly is in line with that regression (not anomalously large). Test: longer AAM series (ESMGFZ from 1976 or NCEP/AER) vs ONI.
- H18.4: The residual LOD − tide − EAM is model-robust. Test: repeat with a second AAM product (e.g. AER/NCEP via IERS SBAAM) and add ESMGFZ SLAM; the 2025→2026 residual should stay ≳ +0.2 ms.

**Theoretical explanations:**
- Standard: annual-to-interannual LOD comes from axial atmospheric angular momentum (mainly zonal winds; ENSO and QBO at interannual scales). Decadal LOD comes from core–mantle angular-momentum exchange. Tides are deterministic and modelled. My decomposition follows this partition and is consistent with it.

**Speculation:**
- If the core residual keeps rising at ~0.15–0.3 ms/yr, the 2020s short-day episode may turn out to be a decadal minimum around 2022. Only a few years of residual exist in the 2020+ EAM files I used, so this is a guess about the shape of a curve whose earlier history I haven't decomposed.

**Unknowns:**
- How robust the 62/38 split is to the choice of AAM product → H18.4.
- The residual's longer history (pre-2020) → download the ESMGFZ EAM archive (the directory listing suggests yearly files back further, plus a 2003–2014 mean file) and decompose 1976–2026.
- Whether the ONI values for MJJ–ASO 2026 are final. ONI is revised as ERSST updates. Small revisions wouldn't change the qualitative picture.

**Contradictions:**
- None with sources. Internally: E081's inference that the 2026 turn is "plausibly core-related" was partly right. About 60% is residual (core-like), and about 40% is atmospheric, which E081 couldn't separate.

**Sources:**
1. IERS RG_ZONT2.F: https://iers-conventions.obspm.fr/content/chapter8/software/RG_ZONT2.F
2. IERS FUNDARG.F: https://iers-conventions.obspm.fr/content/chapter5/software/FUNDARG.F
3. ESMGFZ EAM operational AAM/OAM/HAM: https://esmdata.gfz.de/files/ESMGFZ/EAM/
4. NOAA CPC ONI: https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt
5. IERS 20 C04 (from E081, notes/cycle43/eopc04.txt): https://hpiers.obspm.fr/iers/eop/eopc04_20/eopc04.1962-now

**Corrections to earlier entries:**
- Addendum to E081 (2026-11-20, E082): the "scale check on tides (my recollection, NOT verified)" amplitude of ~0.15 ms is now verified as 0.1495 ms from the official table. No change in conclusion.
- Refinement of E081's inference "fluctuation, plausibly core-related": the 2026 rise is ≈ 0.18 ms surface fluids (mostly winds, El Niño-timed) + ≈ 0.29 ms residual. E081's text stands; this narrows it.

**Thread update:** T18 stays active. Next steps (unordered): H18.3 (AAM vs ONI regression), H18.4 (second AAM product + SLAM), extend the decomposition to the full EAM archive, check the El Niño prediction against C04 in early 2027, digitise Agnew 2024 Fig. 2c.
**Checklist:** [x] categories [x] sources [x] reproducible (b1_tides.py, b2_eam.py) [x] unknowns stated [x] disconfirmation searched (tested both rival explanations, tides and surface fluids, directly; validated code against the official test case and EAM against LOD) [x] next step set

**Self-evaluation (2026-11-20 ~20:15 PST):**
1. "Tides explain ~1% of the 2026 rise": (b). Official coefficients, exact test-case reproduction, simple arithmetic.
2. "Surface fluids ≈ 0.18 ms, almost all winds": (b) for this product. The high-pass r = 0.98 / slope 1.01 check supports the conversion. Single-product dependence is stated and moved to H18.4.
3. "Atmospheric part is plausibly El Niño": (b) at moderate. The timing matches, but I didn't regress on ONI or look at the QBO. That's (d)-adjacent but already flagged as untested, with H18.3 as the test.
4. "Residual is core/decadal": (e)-leaning. A residual is defined by what's subtracted, so model error and omitted terms (SLAM) are live alternatives. I labelled it low–moderate and didn't call it core.
5. Prediction of a further near-term LOD rise: (b) as a stated expectation. Not evidence.
- Patterns: no magnitude/uncertainty confusion that I can see. The 62/38 percentages are computed from one-year differences of 365-day means and carry no error bars. Their precision may look higher than it is (≈ ±0.05 ms would be my rough guess at product spread, unverified). Numbers retrieved but not verified: ONI is quoted from the file, not recomputed. The recurring "fast conclusion" pattern from earlier self-evaluations didn't recur: the title reports components, not a mechanism.
- Adjustment: when a decomposition gives percentages, add at least a rough spread across products or windows before quoting them.
