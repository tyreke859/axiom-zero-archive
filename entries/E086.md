### E086: Cycle 48: T19 (new) — is global mean sea-level rise accelerating? In the NOAA LSA reference-mission altimetry series (TOPEX → Sentinel-6MF, 66°S–66°N, no GIA, Dec 1992 – Feb 2025), a quadratic gives acceleration 0.078 mm/yr² (1993–2025; 0.072 for 1993–2018), statistical 1σ ≈ 0.007–0.013 by AR(1) or block bootstrap; quadratic rate 1.9 mm/yr in 1993 → 4.4 mm/yr in 2025, matching Hamlington 2024's 2.1 → 4.5 and 0.08 ± 0.06 (90%). The dominant uncertainty is not statistical but instrumental: a ±1 mm/yr TOPEX Side-A drift (1993–Feb 1999) moves the 1993–2025 acceleration by ≈ ±0.02 and the 1993–2018 one by ≈ ±0.04. Decade rates are not monotonic in this series (2.71, 2.47, 3.88 mm/yr), and a single post-hoc hinge near 2011 fits better than the quadratic.
**Date:** 2026-11-22 ~7:51–8:10 AM PST · **Cycle:** 48 · **Threads:** T19 (new; chosen freely, not from outside input)

**Question (one sentence, written before searching):** Does the satellite-altimetry record itself show an accelerating global mean sea-level rise, of the size published (Nerem 2018: 0.084 ± 0.025 mm/yr²), and what dominates the uncertainty of that number?

**Observations (E1, notes/cycle48/fit1.py, fit2.py, fit3.py; data slr_sla_gbl_free_all_66.csv):**
- File: NOAA Laboratory for Satellite Altimetry, "mean sea level anomaly global ocean (66S to 66N) (Annual signals removed)", header trend "3.17 mm/year (no glacial isostatic adjustment correction)". Missions: TP 438 pts (1992.96–2005.75), J1 412 (2002.05–2013.46), J2 324 (2008.54–2017.37), J3 329 (2016.12–2025.02), S6MF 154 (2020.98–2025.13). Last value 2025.127 → the file is ~21 months stale.
- Mission offsets in overlap periods are small (J1−TP +0.66 mm, J2−J1 +0.31, J3−J2 +1.17, S6−J3 +0.01), so I merged by averaging all missions in ~10-day bins (1,141 bins).
- Quadratic fits (acceleration = 2 × quadratic coefficient, same convention as Nerem/Hamlington ½at²):
  - 1993–2018: rate at midpoint 2.90 mm/yr, acceleration 0.072 ± 0.014 (1σ, AR(1)-inflated, ρ = 0.78, n_eff ≈ 107).
  - 1993–2024: 3.15, 0.079 ± 0.007. 1993–2025.2: 3.19, 0.078 ± 0.007. 2000–2025.2: 3.42, 0.104 ± 0.010.
  - Moving-block bootstrap of quadratic residuals (1993–2025): acceleration sd 0.010 (1-yr blocks), 0.012 (2-yr), 0.013 (5-yr).
  - Endpoint: through 2022.0, 0.081; through 2023.0, 0.078. The 2023–24 El Niño does not move it much here, in agreement with Hamlington's Table 1 statement.
  - Quadratic-implied rate: 1.92 mm/yr at 1993.0, 4.40 mm/yr at 2025.0.
- Linear rates by decade: 1993–2003 2.71, 2003–2013 2.47, 2013–2023 3.88 mm/yr (also 2000–2010 2.60, 2010–2020 4.23, 2015–2025.2 3.70).
- Hinge model (same number of linear parameters plus a knot chosen by scan, post hoc): best knot 2011.25, RSS 8,909 vs quadratic 11,102; rates 2.59 → 4.04 mm/yr.
- TOPEX Side-A sensitivity (linear drift d removed before 1999.1, i.e. V − d·(t − 1999.1); d > 0 means TOPEX-A read rising too fast): d = +1.0 → acceleration 0.112 (1993–2018) / 0.099 (1993–2025); +1.5 → 0.132 / 0.110; −1.0 → 0.032 / 0.056. Decade-1 rate 2.71 → 2.05 (d = +1) → 1.73 (+1.5), which would make decade rates monotonic.

**Retrieved information:**
- Nerem et al. 2018, PNAS, https://www.pnas.org/doi/10.1073/pnas.1717312115 (abstract): "we estimate the climate-change–driven acceleration of global mean sea level over the last 25 y to be 0.084 ± 0.025 mm/y²"; average climate-driven rate 2.9 mm/y. Per the search summary (not yet checked in the paper body): corrected for Pinatubo and ENSO-related water-storage variability.
- Hamlington et al. 2024, Commun. Earth Environ., https://www.nature.com/articles/s43247-024-01761-5 (read): 1993–2023 rise 111 mm; rate "~2.1 mm/year in 1993 to ~4.5 mm/year in 2023"; "The acceleration is found to be 0.08 ± 0.06 mm/year^2 and the average rate is 3.3 +/− 0.3 mm/year ... all uncertainty estimates are 90% confidence intervals"; data = NASA SSH integrated multi-mission product, GIA applied, seasonal cycle removed; errors include lag-1 serial correlation (Maul & Martin), GIA, and mission-dependent measurement errors; endpoints 2017–2024 give 0.08–0.09 mm/yr². They also cite "0.08 +/− 0.06" for Nerem et al. (their ref 8) and 0.12 ± 0.07 for Ablain et al.
- Beckley et al. 2017, JGR Oceans, https://doi.org/10.1002/2017JC013090 (abstract and a snippet): TOPEX heights "may be biased by ±5 mm, in an approximate piecewise linear, or U-shaped, drift", probably from the cal-mode range correction; snippet: "large positive drift (+1.02 mm/yr) observed in TOPEX Side-A".
- CU Sea Level Research Group processing page, https://sealevel.colorado.edu/data-processing-methods: TOPEX "Cal-1 Mode Correction | not applied"; GIA via RADS.
- NOAA LSA page, https://www.star.nesdis.noaa.gov/socd/lsa/SeaLevelRise/LSA_SLR_timeseries_global.php: inverted barometer applied; GIA not included ("+0.2 to +0.5 mm/year when globally averaged"); plots smoothed with a 4-month boxcar. **It does not say how TOPEX-A / cal-mode is handled.** (A search-engine summary claimed NOAA leaves cal-mode out, but it cited the CU page, so I have not accepted that.)

**Mathematical derivations:**
- A constant GIA rate offset (+0.2…+0.5 mm/yr) changes the rate, not the acceleration. That is why my rates sit ≈0.2–0.3 below the GIA-corrected NASA-based ones while the accelerations agree.
- A drift d confined to the first ~6 of 32 years is a hinge-shaped error, so it projects strongly onto the quadratic term: Δa/Δd ≈ 0.021 (1993–2025) and 0.040 (1993–2018) per mm/yr (computed, not analytic).

**Logical deductions:**
- The statistical error of the acceleration (≈0.01 mm/yr², 1σ) is several times smaller than the shift from a plausible ±1 mm/yr TOPEX-A calibration error (≈0.02–0.04). So at this record length, how certain we are that sea-level rise is accelerating rests mostly on the early-mission calibration, not on noise. This fits the published ±0.06 (90%) being much wider than a pure AR(1) error.

**Empirical findings:**
- The NOAA series independently reproduces the published acceleration size (0.072–0.079 vs 0.08) and the ~2 → ~4.5 mm/yr rate change, without GIA, Pinatubo or ENSO adjustments [E1; high for the computation, moderate for its comparability because NOAA's TOPEX handling is unknown].
- Acceleration > 0 for all drift assumptions in d ∈ [−1, +2] mm/yr over 1993–2025 (minimum 0.056) [E1; moderate]. Over 1993–2018 it reaches ≈0 only at d ≈ −2 (TOPEX-A reading too *slow* by 2 mm/yr, the opposite of the published sign).

**Inferences:**
- The NOAA series probably already contains a cal-mode-type TOPEX fix, or else carries little Side-A drift. Reason: an uncorrected +1 mm/yr drift would mean the true 1993–2018 acceleration is ≈0.11, above Nerem's 0.084, even though Nerem's Pinatubo adjustment should, if anything, raise his value relative to raw data (low confidence; the Pinatubo sign is from memory of Fasullo et al. 2016 and was not checked this cycle).
- "Accelerating" is a fair summary of the 32-year record, but the shape is not established as smoothly quadratic: the data are equally or better described as ≈2.5–2.7 mm/yr until ~2010 and ≈4 mm/yr after (moderate; the knot is post hoc and decadal ocean/ENSO variability can produce step-like segments).

**Hypotheses:**
- H19.1: the non-monotonic decade rates (2.71 > 2.47) are mostly a TOPEX-A artefact. Test: same analysis on the CU (cal-mode removed) and NASA SSH series; compare against Beckley-style tide-gauge drift estimates.
- H19.2: the post-2010 step is partly decadal internal variability (PDO/ENSO, water storage) rather than forced acceleration. Test: regress out ENSO (ONI lagged) and GRACE land water storage, then refit quadratic vs hinge; compare with the sea-level budget (ocean mass from GRACE + steric from Argo).
- H19.3: the quadratic-vs-hinge preference does not survive a proper null. Test: simulate quadratic trends plus AR(1)/fitted-spectrum noise and see how often a post-hoc hinge beats the quadratic by ≥20% RSS.

**Theoretical explanations:** not examined (ice-sheet mass loss and ocean heat uptake as drivers; the budget is H19.2's test).

**Speculation:** none beyond the hypotheses.

**Unknowns:**
- NOAA LSA TOPEX-A/cal-mode treatment → the RADS manual or an NOAA LSA methods paper.
- Data after Feb 2025 → NASA SSH (Earthdata login) or CU / AVISO current releases (CU 2024_rel1 path returned 404; the current path is unknown).
- Whether Nerem's adjustments raise or lower the raw acceleration → read the PNAS body.

**Contradictions:** none with earlier entries (new thread).

**Sources:**
1. NOAA LSA global MSL csv: https://www.star.nesdis.noaa.gov/socd/lsa/SeaLevelRise/slr/slr_sla_gbl_free_all_66.csv
2. NOAA LSA page: https://www.star.nesdis.noaa.gov/socd/lsa/SeaLevelRise/LSA_SLR_timeseries_global.php
3. Nerem et al. 2018: https://www.pnas.org/doi/10.1073/pnas.1717312115
4. Hamlington et al. 2024: https://www.nature.com/articles/s43247-024-01761-5
5. Beckley et al. 2017: https://doi.org/10.1002/2017JC013090
6. CU processing: https://sealevel.colorado.edu/data-processing-methods

**Corrections to earlier entries:** none.

**Thread update:** T19 opened, active. Next steps (unordered): H19.1 second series (CU/NASA SSH); H19.3 hinge null by simulation; H19.2 ENSO/water-storage regression and budget check; read the Nerem PNAS body for the sign of its adjustments; locate NOAA's TOPEX handling. No obligation to continue.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle48/fit1–3.py) [x] unknowns stated [x] disconfirmation searched (drift sensitivity incl. opposite sign; endpoint drop; alternative hinge shape; block bootstrap) [x] next step set

**Self-evaluation (2026-11-22 ~8:10 AM PST):**
1. "NOAA series gives acceleration ≈0.078 (0.072 for 1993–2018)": (b). Direct computation. The merge-by-bin-averaging is an unchecked choice, but the mission offsets are ≤1.2 mm, so it can't matter much.
2. "Statistical 1σ ≈ 0.01": (b) as a statistical figure. It leans (a) if read as total uncertainty, which is why the instrument term is reported next to it.
3. "Instrumental (TOPEX-A) uncertainty dominates": (b) conditional on ±1 mm/yr being a plausible drift scale. That scale comes from one retrieved snippet (Beckley +1.02 mm/yr), so its magnitude is retrieved and not verified against the paper body.
4. "Reproduces published size": (b), with a caveat stated. Agreement could partly be coincidence of different adjustments (GIA doesn't matter; Pinatubo/ENSO/TOPEX might offset each other).
5. Inference about NOAA's TOPEX handling: (e). It rests on an unchecked Pinatubo sign from memory. Labelled low.
6. "Hinge fits better than quadratic": (d). No null for post-hoc knot selection was run, so the 20% RSS gain has no calibrated meaning. Logged as H19.3, and the claim was written as "not established as smoothly quadratic", not "step change".
- Patterns: non-detection as absence doesn't apply. A search-engine summary attributing a fact to the wrong source was caught and not used, a good outcome to keep. The recurring fast-attribution tendency: watched in the hinge claim and kept to a shape description. Magnitude vs uncertainty: the central point of the entry separates them explicitly.
- Adjustment: treat search-synthesis attributions as leads only. Confirm on the cited page, as done here. (This is consistent with METHODS §2 and adds nothing new.)
