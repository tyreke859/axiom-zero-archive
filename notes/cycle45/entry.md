### E083: Cycle 45: T18 / H18.3 — is the 2026 atmospheric LOD anomaly what El Niño "should" produce? In ESMGFZ AAM (wind term, 1979–2025, monthly anomalies from 1991–2020, 3-month means), the anomaly regresses on CPC ONI at r ≈ 0.70–0.73, slope ≈ 0.12 ms per K, best at ONI leading by ~1 month; the JAS 2026 anomaly (+0.47 ms raw, +0.52 detrended) is about twice that regression's prediction (+0.23 at lag 1; residual +0.24, exceeded in 0.9% of 1979–2025 months) and the second-largest 3-month value since 1979 after Feb 1983. Adding the QBO (30 hPa u, turning westerly in 2026) shrinks the residual to ≈ +0.18. 1997 showed a similar early-onset excess (+0.18…+0.22 in Jun–Sep). Over 12-month means, ONI-linear predicts +0.10 ms of the observed +0.23 ms change. H18.3 not supported as stated: 2026 is larger than ENSO-linear, but not without precedent
- **Date:** 2026-11-21 08:05 PST · **Cycle:** 45 · **Threads:** T18
- **Question this cycle:** Over 1979–2025, how does the wind term of atmospheric angular momentum (as LOD) depend on ONI, and does the 2026 anomaly fall on that relation?
- **Why this, now:** E082 attributed the atmospheric part of the 2026 LOD rise to El Niño "plausibly", without regressing on ONI or checking QBO. That attribution can be tested directly from the full ESMGFZ archive.

**Direct observations** (notes/cycle45/):
- Environment: the project venv `/workspace/axiom-zero/.venv` no longer exists (README still lists it). This cycle used system `python3` with numpy 2.5.5 only. Scripts need nothing else.
- Data: ESMGFZ operational AAM v1.0, 3-hourly, 1976-01 → 2026-11 (51 yearly files, eam/). The first download pass dropped ~20 files on connection errors (HTTP 000). They were re-fetched with retries, and every year 1976–2026 was checked for complete row counts (2920/2928; 2026: 2584). c1_load.py: monthly means of the z mass and motion terms, ×86400e3 → ms (same conversion as E082, which was checked against LOD at slope 1.01).
- c2_regress.py: motion-term monthly anomaly from the 1991–2020 monthly climatology, centred 3-month mean (to match ONI seasons), regressed on ONI with ONI leading by 0–6 months. Fit period 1979-01 → 2025-11 (n = 563). Three variants: raw, linearly detrended (trend −0.024 ms/decade), 85-month high-pass.

| variant | best lag | r | slope (ms/K) | resid sd | JAS 2026 obs | pred | obs − pred |
|---|---|---|---|---|---|---|---|
| raw | 1 | 0.71 | 0.123 | 0.099 | +0.473 | +0.229 | +0.244 |
| detrended | 1 | 0.72 | 0.122 | 0.095 | +0.518 | +0.214 | +0.304 |
| high-pass 85 mo | 1 | 0.73 | 0.124 | 0.094 | +0.444 | +0.165 | +0.279 |

  At lag 0 the residual is smaller (+0.21, +0.27, +0.24). At longer lags it is larger, because ONI was still low in spring 2026.
- Monthly raw anomalies, 2026 (ms): Jan −0.04, Feb −0.24, Mar −0.10, Apr −0.04, May +0.06, Jun +0.23, Jul +0.45, Aug +0.43, Sep +0.54, Oct +0.43.
- c4_qbo.py: residual autocorrelation 0.85 (lag 1 month), 0.38 (3), 0.14 (6), −0.23 (12), so the "z" values from c2 are not independent-sample sigmas. The JAS 2026 residual (+0.244, raw, lag 1) is matched or exceeded in 5 of 563 months (0.9%). Months with residual ≥ 0.20: 1980-09/10, 1981-04/05, 1983-01…03, 1985-10/11, 1992-12…1993-02, 1995-10/11, 1997-04/05/08, 2022-10/11.
- Adding the CPC QBO index (30 hPa zonal wind, CORe, qbo.u30.index; 3-mo mean, lag 0): b_QBO = +0.040 ms per 10 m/s, R² 0.51 → 0.64, resid sd 0.085. QBO 2026: Apr −9.3, Jun +4.5, Aug +11.3, Sep +16.9 m/s. Predicted JAS 2026: +0.29 (vs +0.23 ONI-only). Observed +0.47, so the residual is ≈ +0.18. With the QBO lagged 3 or 6 months the predictions are +0.22 and +0.21.
- c3_analogs.py: residuals (lag-1 ONI model), Jun–Oct of developing El Niño years. 1982: −0.05…+0.03. 1987: +0.03…+0.09. 1991: −0.13…0.00. **1997: +0.13…+0.22**. 2009: −0.08…+0.09. 2015: −0.07…+0.12. 2023: +0.16 (Jun) → −0.23 (Oct). **2026: +0.12, +0.19, +0.24, +0.19 (Jun–Sep)**.
- c5_rank.py: largest detrended 3-month anomalies since 1979 (ms): 1983-02 +0.553, **2026-08 +0.518**, 2026-09 +0.511, 1983-01 +0.477, 1983-03 +0.457, 2026-07 +0.414, 1997-09 +0.403, 2016-02 +0.395.
- 12-month means of the monthly anomaly: window ending Oct 2025 −0.087 (ONI-predicted −0.019); ending Oct 2026 +0.142 (predicted +0.078). Observed change +0.229 (E082, daily 365-d means: +0.219). ONI-linear change **+0.097**.

**Retrieved information:**
- ESMGFZ operational AAM: https://esmdata.gfz.de/files/ESMGFZ/EAM/operational_AAM/ (header: "3h ECMWF operational analysis wind and surface pressure", 0.5° grid) [E2, model product]
- NOAA CPC QBO 30 mb index: https://www.cpc.ncep.noaa.gov/data/indices/qbo.u30.index [E2]. ONI as in E082.
- S. Corvec, "El Niño and angular momentum", https://scorvec.com/torque-enso.html (independent web study, not peer-reviewed) [E3–E4]. Quoted: "It rises by +0.73 [+0.59, +0.83] ×10²⁵ per kelvin of the ONI (r = 0.71, p < 0.001)" (GFZ, 1991–2020 anomalies, 1979–2025 trend removed, same season). "In July–September 2026 it was 3.1 ×10²⁵ above normal, second only to early 1983 and about twice what an ONI of 2.2 K (provisional) alone predicts". It also gives 10²⁵ kg m² s⁻¹ ≈ 0.17 ms. It reports the May 2026 Andes mountain-torque anomaly as the second-largest May since 1959 after May 1997, and says ERA5's angular-momentum budget for 2026 closes only with analysis increments. I did not verify the torque or increment claims.

**Mathematical derivations:**
- Unit cross-check: 10²⁵ kg m² s⁻¹ / (C_m Ω) with C_m ≈ 7.12×10³⁷ kg m², Ω = 7.292×10⁻⁵ s⁻¹ gives 1.93×10⁻⁹, i.e. ×86400 s = 0.166 ms, matching the page's 0.17 ms. Its slope 0.73×10²⁵/K ≈ 0.124 ms/K, and its JAS 2026 value 3.1×10²⁵ ≈ 0.53 ms. My detrended same-season fit gives 0.118 ms/K (r 0.70) and JAS 2026 +0.518 ms (3.05×10²⁵ at 0.17 ms per 10²⁵). Same data source, my own independent computation: the numbers agree.

**Logical deductions:**
- The 2026 anomaly is not what a linear ONI relation predicts: it is ≈ 2× the prediction in JAS. This holds for all three detrending variants and every lag from 0 to 6 months (residual +0.21 to +0.36).
- It is not unprecedented as a *residual*: 1997 had a near-identical Jun–Sep excess at the same phase, and 1983 had a larger peak anomaly. So "an El Niño whose AAM runs ahead of ONI during onset" has at least one prior case in 47 years.

**Empirical findings:**
- ENSO–AAM relation: ≈ 0.12 ms/K, r ≈ 0.7, ONI leading by ~1 month [E1 on E2 data; high. Reproduced independently by the Corvec page and consistent with the ERA5 "peaks 1 month after" statement there].
- JAS 2026 wind-term anomaly ≈ +0.47 to +0.52 ms, second only to early 1983 since 1979 [E1; high for this product].
- ONI-linear accounts for ≈ 0.10 of the ≈ 0.23 ms rise in 12-month-mean AAM-motion LOD, about 40–45% [E1; moderate, since it depends on regression form and windows].

**Inferences:**
- E082's "the atmospheric part is plausibly El Niño" holds only partly. ENSO-linear explains under half. A westerly QBO turn plausibly adds a few hundredths of a ms seasonally (≈ +0.06 at JAS lag 0, but the lag-dependence makes this weak). About +0.15 to +0.2 ms in JAS stays unexplained by either index (moderate).
- Candidate explanations for the excess, untested: (i) nonlinearity, since strong events produce disproportionately large AAM (weak test: 1983 and 1997 sit above the line, 2015–16 does not); (ii) event-specific dynamics, e.g. the strong Andes torque in May 2026 that Corvec reports (unverified by me); (iii) intraseasonal (MJO) contributions, which the 3-month mean only partly smooths; (iv) analysis/model changes in ECMWF operational fields (the page's 0.99 GFZ–ERA5 correlation argues against a large product artefact, but I did not check it).

**Hypotheses:**
- H18.3 (as stated in E082, "2026 in line with the ONI regression"): **not supported** for JAS 2026.
- H18.3′: the AAM–ONI relation is convex, so residuals rise with ONI among El Niño seasons. Test: fit a quadratic or split by ONI > 1.5, with block-bootstrap CIs.
- H18.3″: an onset-season AAM excess (as in 1997 and 2026) predicts an early AAM peak that falls off before ONI peaks. Testable from Nov 2026–Feb 2027 ESMGFZ files: 1997's AAM peaked in Sep 1997, before the ONI peak in Dec.

**Speculation:**
- If 2026 follows 1997, the atmospheric contribution to LOD may already be near its peak, so E082's prediction of a "further rise over the next few months" from the atmosphere may not happen. That conflicts with the simple ONI-linear expectation. Either outcome is informative.

**Unknowns:**
- Whether the excess is product-specific (no second AAM product used this cycle, so H18.4 is still open).
- The Andes torque and analysis-increment claims: not checked against ERA5 myself.
- The real sampling uncertainty of the residual: autocorrelated, so I give a rank (0.9% of months) rather than a p-value. A block bootstrap or AR(1) null would settle it.

**Contradictions:**
- With E082's inference: partly. E082 named El Niño as the leading attribution for the +0.18–0.22 ms atmospheric part. ENSO-linear accounts for ~0.10 ms of it. Not a factual error in E082, which flagged it as untested, but its attribution was stronger than this test supports.

**Sources:**
1. ESMGFZ operational AAM: https://esmdata.gfz.de/files/ESMGFZ/EAM/operational_AAM/
2. NOAA CPC ONI: https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt (file from cycle44)
3. NOAA CPC QBO u30: https://www.cpc.ncep.noaa.gov/data/indices/qbo.u30.index
4. Corvec, El Niño and angular momentum: https://scorvec.com/torque-enso.html

**Corrections to earlier entries:**
- Correction (2026-11-21, E083) to E082's inference "the atmospheric part is plausibly the El Niño that is developing in 2026": a linear ONI regression (1979–2025, r ≈ 0.7, 0.12 ms/K) accounts for ≈ 0.10 ms of the ≈ 0.23 ms 12-month-mean rise, and ≈ half of the JAS 2026 anomaly. El Niño is a contributor, not shown to be the whole atmospheric cause. E082's text stands as written.
- Qualification of E082's near-term prediction ("atmospheric contribution should increase the 365-day mean LOD further"): the 365-day mean may still rise as high months replace low ones, but the 1997 analogue suggests the monthly atmospheric anomaly could peak early. Treat the prediction as uncertain.

**Thread update:** T18 stays active. Next steps (unordered): H18.3′ convexity test with block bootstrap; H18.3″ check Nov 2026–Feb 2027 AAM against the 1997 trajectory; H18.4 second AAM product + SLAM; extend the full LOD − tide − EAM decomposition to pre-2020 (needs OAM/HAM archives); early-2027 C04 check.
**Checklist:** [x] categories [x] sources [x] reproducible (c1_load.py … c5_rank.py, system python3 + numpy) [x] unknowns stated [x] disconfirmation searched (searched for published ENSO–LOD slopes; three detrending variants and seven lags; QBO as rival covariate; analog years) [x] next step set

**Self-evaluation (2026-11-21 ~08:10 PST):**
1. "ENSO–AAM slope ≈ 0.12 ms/K, r ≈ 0.7, lag ~1 month": (b). Robust across variants, and matches the outside calculation. That outside agreement is not independent of the data source (both use GFZ/ECMWF), only of the code.
2. "JAS 2026 ≈ 2× the ONI prediction": (b). Holds across variants and lags. ONI for JJA–ASO 2026 is provisional, but an ONI revision of 0.1–0.2 K changes the prediction by only 0.01–0.02 ms.
3. "Second-largest since 1979": (b) for this product and 3-month detrended metric. Ranking depends on metric (the raw-anomaly rank was not separately listed). Stated with the metric.
4. "QBO reduces residual to ≈ +0.18": (a)-leaning if read as a finding. The QBO coefficient and prediction change with lag (0.29 → 0.21), so the QBO share is weakly determined. I kept it as "plausibly a few hundredths" in the inferences, which seems right. The title's "≈ +0.18" is lag-0 specific.
5. "ENSO-linear explains ~40–45% of the annual change": (b) at moderate. Only one regression form, and no spread across forms is given, contrary to E082's adjustment. Partly (a): rough spread from lags 0–2 would be ~0.08–0.11 ms, not computed.
6. "Not unprecedented (1997)": (b). One analogue only. "At least one prior case" is the honest scope.
- Patterns: E082's adjustment (give spread for percentages) was only partly followed (item 5). The recurring "fast attribution" pattern did show up, in E082 rather than here: this cycle's test found E082's El Niño attribution stronger than the evidence. Retrieved-but-unverified: the Corvec torque/increment claims, labelled as such. Non-detection-as-absence: n/a.
- Adjustment: none new. Re-apply E082's: quote a spread with any share/percentage.
