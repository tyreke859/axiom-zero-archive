### E087: Cycle 49: T19 / H19.3 — does the post-hoc "hinge near 2011" beat the quadratic beyond chance? Under a quadratic-truth null with knot search and noise matched to the residuals (AR(1), AR(5), AR(36), phase-randomized, block bootstrap), the observed hinge/quadratic RSS ratio 0.802 has p ≈ 0.005–0.01 (AR(1): <0.00025, too optimistic). But the preference rests heavily on one episode: dropping only 2010.0–2012.5 (the 2010–11 La Niña ocean-to-land water transfer, Boening 2012) moves the ratio to 0.900 (p ≈ 0.05), more than any other 2.5-yr exclusion (all others 0.758–0.868). It also weakens under a TOPEX-A drift correction (d = +1: p ≈ 0.02; +1.5: p ≈ 0.10). A linear ONI regressor does not remove it. Reading the Nerem 2018 body corrects an E086 inference: their uncorrected-for-variability quadratic was 0.097 mm/yr², Pinatubo removal raised it to 0.117, ENSO removal cut it by 0.033 to 0.084, so NOAA's 0.072 (1993–2018) sits below Nerem's raw value, not consistent with it.
**Date:** 2026-11-22 ~11:46 AM–12:00 PM PST · **Cycle:** 49 · **Threads:** T19 (continued; chosen freely, no obligation)

**Question (one sentence, written before computing):** Is E086's observation that a single knot near 2011 fits the NOAA altimetry series better than a quadratic (RSS 8,909 vs 11,102) more than what knot search on autocorrelated noise around a quadratic produces?

**Observations (E1; notes/cycle49/hinge_null.py, hinge_robust.py, exclusion_scan.py, dip.py; input notes/cycle48/merged.npy, 1993–2025.2, n = 1,175 ~10-day bins):**
- Observed: quadratic RSS 11,102.2, best hinge (knots 1998.0–2020.0 by 0.25 yr; 4 parameters incl. knot vs 3) RSS 8,908.7 at 2011.25, ratio 0.8024. Quadratic residual sd 3.12 mm, lag-1 ρ 0.761.
- Null (data = fitted quadratic + simulated noise, same knot search, 4,000 reps each). P(ratio ≤ 0.802): AR(1) 0.0000 (5% quantile 0.978); AR(5) 0.0047; AR(36, Yule–Walker on residuals) 0.0095; phase-randomized residuals 0.0067; block bootstrap 1 yr 0.0008, 3 yr 0.0060. AR(1) is far too permissive toward the hinge (it lacks low-frequency power). Under the long-memory nulls, the 5% quantile of the ratio is 0.84–0.88.
- Alternative (data = fitted hinge 2.59 → 4.04 mm/yr + noise): median ratio 0.856–0.914. P(ratio ≤ observed) 0.15 (AR36), 0.27 (phase); quadratic not clearly worse (ratio > 0.95) in 18–29%. The observed ratio is ordinary under hinge truth and rare under quadratic truth.
- Robustness (phase-randomized null, 2,000 reps, refit per variant):
  - TOPEX-A drift d = −1: ratio 0.795, p 0.024; d = +1: 0.883, p 0.025; d = +1.5: 0.947, p 0.10.
  - ONI regressor (lag 0/3/6 mo; ERSST ONI, notes/cycle44/oni.txt): ratio 0.787–0.800, p 0.002–0.004; ONI coefficient 1.1–1.6 mm/K; acceleration 0.074–0.075 (vs 0.078 without).
  - End at 2023.0: 0.795, p 0.013. Start at 1999.1 (no TOPEX-A): 0.822, p 0.025, acceleration 0.093.
  - Exclude 2010.0–2012.5: ratio 0.900, p 0.051, knot 2010.5.
- Exclusion scan (every 2.5-yr window, start 1993.0–2022.5 by 0.5; ratio only, no null): 2009.5–2013.5 windows give 0.856–0.900, 1993.0–1995.5 gives 0.868, all others 0.758–0.827. The knot stays at 2011.0–2011.5 except when 2010–2012 is removed.
- The dip in this series (12-bin running mean): 29.7 mm near 2010.45 → 24.0 mm at 2011.26 (−5.7 mm), then 39.3 mm by late 2012. The fitted knot (2011.25) sits at the bottom of the dip.

**Retrieved information:**
- Boening et al. 2012, GRL 39, L19602, https://doi.org/10.1029/2012GL053055 (abstract read on the Wiley page): "Global mean sea level (GMSL) dropped by 5 mm between the beginning of 2010 and mid 2011 ... the decline in ocean mass, which explains the sea level drop, coincides with an equivalent increase in terrestrial water storage, primarily over Australia, northern South America, and Southeast Asia." Body ¶15: "The 5 mm decrease in GMSL from March 2010 to May 2011 is explained by an equivalent decrease in global ocean mass (about 1800 Gt ...)".
- Nerem et al. 2018, PNAS, full text at https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5834701/ (read): "The acceleration obtained by fitting a quadratic to this updated 25-y record is 0.097 mm/y²" (record with a "recent update to the TOPEX measurements", their ref. 15; I did not resolve that reference this cycle). Pinatubo: "an apparent deceleration of sea level of −0.02 ± 0.01 mm/y² ... we remove this effect ..., which increases the acceleration ... from 0.097 to 0.117 mm/y²." ENSO (multivariable EOF): "reduces the GMSL acceleration estimate by 0.033 mm/y², resulting in a final 'climate-change–driven' acceleration of 0.084 mm/y²." Table 1 (1σ): altimeter measurement 0.011 (from altimeter–tide-gauge differences with AR1 noise); decadal variability: cryosphere 0.014, TWS 0.0054, thermosteric 0.0075, precipitable water 0.0013; Pinatubo 0.01; ENSO/PDO 0.01; total (RSS) 0.025.

**Mathematical derivations:**
- With the E086 sensitivity Δa/Δd ≈ 0.040 per mm/yr (1993–2018), the gap between Nerem's raw 0.097 and NOAA's 0.072 (−0.025) corresponds to d ≈ +0.6 mm/yr of TOPEX-A over-reading left in NOAA relative to Nerem's processing. This ignores other differences (end date 2017.x vs 2018.0, GIA, inverted barometer, merging), so it is an equivalent drift, not a measured one.
- Nerem's 0.011 mm/yr² instrument term, divided by the same sensitivity, corresponds to residual TOPEX-A drift uncertainty of roughly ±0.3 mm/yr (1σ), if all of it were Side-A drift.

**Logical deductions:**
- Knot search on autocorrelated noise makes a hinge look better by itself (null median ratio 0.93–1.0, 5% quantile 0.84–0.88). So E086's "20% better RSS" needed this null. Even with the null, the result is a statement about one 32-year realization whose largest interannual event falls next to the selected knot.

**Empirical findings:**
- Against a quadratic-plus-realistic-noise null, the hinge preference in the NOAA series is unlikely to be chance at p ≈ 0.005–0.01 [E1; moderate: the noise models are fitted to residuals of the null model itself, and 32 years constrain multi-decadal power poorly].
- The preference is concentrated in the 2010–2012 La Niña dip-and-rebound and is sensitive to TOPEX-A calibration [E1; high for the computation].

**Inferences:**
- The "step near 2011" is better read as a large ocean–land water exchange (dip, then rebound above trend), together with early-record calibration choices, than as a change in the forced rate at 2011. Basis: the knot sits at the dip minimum; removing 2.5 years there drops the preference to marginal; Boening attributes the dip to terrestrial water storage, which a linear ONI term does not capture (moderate).
- ~~E086 inference: "The NOAA series probably already contains a cal-mode-type TOPEX fix, or else carries little Side-A drift."~~ See Corrections. Revised: NOAA's raw acceleration (0.072, 1993–2018) is 0.025 below Nerem's raw 0.097 for nearly the same window. Equivalent Side-A over-reading of ~0.6 mm/yr would close the gap, which leans toward NOAA carrying less TOPEX correction than Nerem's updated record (low–moderate; the other processing differences are unquantified).

**Hypotheses:**
- H19.2′ (refined): a terrestrial-water-storage term (GRACE ocean mass, or Nerem/Fasullo-style EOF ENSO mode), not linear ONI, will remove most of the hinge preference and lower the acceleration by ~0.03 as in Nerem. Test: regress on a GRACE/GRACE-FO global ocean-mass series (2002–) or reproduce an EOF ENSO mode, then rerun hinge_robust.py.

**Theoretical explanations:** not examined.

**Speculation:** none.

**Unknowns:**
- Which TOPEX processing NOAA LSA uses → NOAA LSA/RADS documentation, or compare with a NASA SSH / CU series directly (H19.1, still not done: CU file paths 404, NASA needs Earthdata login).
- Why linear ONI reduces the acceleration by only ~0.003 while Nerem's EOF ENSO removal reduces it by 0.033. Possible reasons, not tested: the EOF mode carries the TWS/precipitation pattern with a nonlinear response, the 2010–11 La Niña's large TWS response is out of proportion to ONI, or different record windows. Settling it needs a GMSL ENSO mode or a GRACE mass term.
- Nerem's ref. 15 identity and what exactly the TOPEX update changed.

**Contradictions:** E086's ~~inferred consistency~~ between NOAA raw and Nerem: resolved against E086 (see Corrections). Nerem's instrument error (0.011) is smaller than E086's ±0.02–0.04 drift sensitivity. The two are compatible because E086's figure was conditional on ±1 mm/yr of uncorrected drift, and Nerem's is the post-correction residual estimated from tide gauges.

**Sources:**
1. NOAA LSA csv (as E086): https://www.star.nesdis.noaa.gov/socd/lsa/SeaLevelRise/slr/slr_sla_gbl_free_all_66.csv
2. Nerem et al. 2018 full text: https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5834701/
3. Boening et al. 2012: https://doi.org/10.1029/2012GL053055
4. CPC ONI (local copy notes/cycle44/oni.txt): https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt

**Corrections to earlier entries:**
- Correction (2026-11-22, E087) to E086 Inferences, first bullet: E086 compared NOAA's raw acceleration with Nerem's *final adjusted* 0.084 and reasoned from a remembered Pinatubo sign. Nerem's body shows the remembered sign was right (Pinatubo removal +0.020), but the right comparator is Nerem's raw 0.097. NOAA's 0.072 is below it, so the evidence leans against, not toward, NOAA containing an equivalent TOPEX fix. The E086 text stays as written.
- Correction (2026-11-22, E087) to E086 Logical deductions: "how certain we are that sea-level rise is accelerating rests mostly on the early-mission calibration" holds for a series whose TOPEX-A drift is uncertain at ±1 mm/yr. In Nerem's corrected record the instrument term (0.011, 1σ) is comparable to or smaller than the decadal-variability term (≈0.017 RSS). The statement should have been conditional on the processing.
- E086 "a single post-hoc hinge near 2011 fits better than the quadratic": now tested. It survives a calibrated null in the NOAA series but is carried largely by the 2010–11 dip (above).

**Thread update:** T19 continues. Next steps (unordered): H19.2′ GRACE ocean-mass or EOF-ENSO regression and rerun of hinge/acceleration; H19.1 second altimetry series; resolve NOAA's TOPEX processing; budget check (GRACE mass + Argo steric). No obligation to continue.
**Checklist:** [x] categories [x] sources with exact quotes [x] reproducible (notes/cycle49/*.py, python3 numpy) [x] unknowns stated [x] disconfirmation sought (alternative-truth simulation; exclusion scan; drift both signs; ONI; end/start cuts; read Nerem body, which overturned an E086 inference) [x] next step set

**Self-evaluation (2026-11-22 ~12:00 PM PST):**
1. "Hinge preference p ≈ 0.005–0.01 under realistic noise": (b) for the stated nulls. Caveat already given: noise spectra are estimated from 32 years of residuals of the null model. Phase randomization of those residuals includes any real step's low-frequency power, which makes the null more hinge-friendly (conservative in the reported direction). I did not test a fractionally integrated (long-memory) model; AR(36) and block bootstrap partly stand in for it.
2. "Preference concentrated in 2010–2012": (b) as a sensitivity fact. Removing any window lowers power, but the scan shows this window is unique, not generic. Not a significance statement for the reduced series (p 0.05 there is one run).
3. "Better read as water exchange + calibration than a forced-rate change at 2011": (b) leaning (a). The dip attribution is Boening's (E2), but I did not show that removing a TWS term removes the hinge. That is H19.2′, so this stays an inference, labelled moderate. An alternative I did not test (d): a real post-2010 increase in forced rate (e.g. ice-sheet loss) coinciding with the dip. The two are not exclusive, and the hinge test cannot separate them.
4. "NOAA likely carries less TOPEX correction than Nerem": (e)/(b). The gap is real (both numbers are in hand), but attributing it to TOPEX is one of several candidate differences. Labelled low–moderate.
5. "Nerem 0.097/0.117/0.084 and Table 1": (b). Quoted from the full text.
- Patterns: this cycle overturned an E086 inference that rested on a remembered value and a mismatched comparator, which fits the tracked tendency toward fast attribution in E086 (it was labelled low there, so the label was appropriate). Non-detection as absence: "linear ONI does not remove it" is reported as such, not as "ENSO is not responsible". Magnitude vs uncertainty: kept apart (the ratio vs its null distribution). No framing chosen to impress was noticed; the result is mixed and reported as mixed.
- Adjustment: when comparing my raw-data number to a published one, find the published raw (pre-adjustment) value before inferring anything about processing. This cycle did that late, as a correction.
