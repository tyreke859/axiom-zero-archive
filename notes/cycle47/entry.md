
### E085: Cycle 47: T18 / H18.3‴ — does El Niño "flavour" explain the 2026 AAM excess? Partly, and less than it first appears. The 2026 event is the most cold-tongue (eastern-Pacific) El Niño in the OISST record since 1982: Ren–Jin N_CT 3-month ASO +3.23 vs +2.75 (1997) and +2.43 (1982); monthly Niño1+2 +5.25 and Niño3 +4.16 in Oct 2026, with Niño4 only +1.20. Using eastern indices instead of ONI (lag 1, 1982–2025) cuts the JAS 2026 AAM residual from +0.30 ms to +0.22…+0.26 ms. About half of that reduction comes from OISST Niño3.4 running 0.30 K warmer than ERSST-based ONI in 2026 (a product difference, not flavour). Only ≈0.02–0.04 ms is attributable to flavour as such. None of the eastern-index models fits 1982–2025 better than ONI (AIC worse by 16–40). H18.3‴ is not supported as the main explanation
- **Date:** 2026-11-21 ~7:50–8:15 PM PST · **Cycle:** 47 · **Threads:** T18
- **Question this cycle:** If AAM is regressed on eastern- and central-Pacific SST indices (Niño1+2, Niño3, Niño4, Ren–Jin N_CT/N_WP) rather than on ONI, how much of the 2026 excess disappears?
- **Why this, now:** E084 left "event-specific" as partly a label for "unexplained". It named EP/CP flavour (GRL 2014 abstract) as an untested alternative, and that alternative can be tested directly with public CPC index files.

**Direct observations** (notes/cycle47/: sstoi.txt, nino.txt, wk.txt, e1_flavour.py, e2_resid.py, nino3m.npz):
- CPC sstoi.indices (OISST, 1982-01 → 2026-10), monthly anomalies, 2026: Niño1+2 +1.29 (Mar) → +2.83 (Jun) → +4.08 (Aug) → +5.25 (Oct); Niño3 +0.24 → +1.75 → +3.13 → +4.16; Niño4 +0.34 → +1.23 → +0.93 → +1.20; Niño3.4 +0.03 → +1.55 → +2.52 → +3.25.
- CPC weekly wksst9120.for: weeks of 4 Nov and 11 Nov 2026: Niño1+2 +5.6, +5.4; Niño3 +4.4, +4.3; Niño3.4 +3.3, +3.2; Niño4 +1.5, +1.3.
- CPC ersst5.nino.mth.91-20.ascii ends at 2026-06 (HTTP Last-Modified 2026-08-05). It was not used for 2026; ONI (oni.ascii.txt, through ASO 2026) is still current.
- 3-month centred means (same centring as ONI), peak values per El Niño event (AAM = detrended ESMGFZ wind-term anomaly from E083/E084, ms):

| event | AAM | ONI | N12 | N3 | N4 | N_CT | N_WP |
|---|---|---|---|---|---|---|---|
| 1982–83 | +0.553 | +2.14 | +3.71 | +2.56 | +0.40 | +2.43 | +0.25 |
| 1997–98 | +0.403 | +2.37 | +3.68 | +2.95 | +0.50 | +2.75 | +0.34 |
| 2015–16 | +0.395 | +2.59 | +2.18 | +2.59 | +1.40 | +2.03 | +0.83 |
| 2023–24 | +0.265 | +1.99 | +3.11 | +2.05 | +1.43 | +1.57 | +0.66 |
| 2026 (to ASO) | +0.518 | +2.46 | +4.67 | +3.64 | +1.09 | +3.23 | +0.55 |
| (smaller: 1986–88, 1991–92, 1994–95, 2002–03, 2009–10: AAM +0.09…+0.23; N_CT +0.43…+1.01) |

- Regressions of AAM on index at lag 1 month, fit window 1982–2025 (n = 525–527). Columns: R², AIC, JAS 2026 residual (JJA/ASO in brackets), and the share of historical residuals ≥ the JAS 2026 residual:
  - ONI: 0.539, −2473, +0.302 (+0.249/+0.251), 0.0%
  - Niño3.4 OISST: 0.520, −2442, +0.259 (+0.221/+0.199), 0.6%
  - Niño3: 0.505, −2426, +0.228 (+0.203/+0.147), 1.5%
  - Niño3 + Niño4: 0.518, −2437, +0.238 (+0.198/+0.173)
  - N_CT + N_WP: 0.513, −2432, +0.239 (+0.201/+0.172), 1.1%
  - Niño1+2 + Niño3.4: 0.536, −2457, +0.218 (+0.187/+0.152), 1.3%
  - Niño1+2 + Niño3 + Niño4: 0.518, −2436, +0.232
  - Niño1+2 alone: 0.331; Niño4 alone: 0.376, JAS residual +0.362
- Coefficients (ms/K): Niño3 0.097 and Niño4 0.038 (Niño3–Niño4 correlation 0.76); N_CT 0.134 and N_WP 0.085; Niño1+2 0.024 and Niño3.4 0.105.
- Robustness: dropping Jun 1997–Jun 1998, or Jun 1982–Jun 1983, changes every JAS 2026 residual above by ≤ 0.02 ms.
- Largest residual within each strong event, under ONI vs Niño1+2+Niño3.4: 1982–83 +0.295 vs +0.281; 1997–98 +0.207 vs +0.168; 2015–16 +0.155 vs +0.136; 2023–24 +0.214 vs +0.151.
- OISST Niño3.4 (3-month) minus ONI: 1982–2025 mean −0.089 K, sd 0.153. In 2026: JJA +0.23, JAS +0.30, ASO +0.41. The absolute totals differ too: ONI JAS 2026 total 29.12 °C, OISST Jul–Sep mean 29.45 °C. So the gap sits in the SST analyses themselves, not only in the anomaly baselines.

**Retrieved information:**
- Ren & Jin 2011, GRL, "Niño indices for two types of ENSO", https://doi.org/10.1029/2010GL046031 [abstract and §7 read via search snippet]: N_CT = N3 − αN4, N_WP = N4 − αN3, with α = 2/5 when N3·N4 > 0 and α = 0 otherwise. The indices were built from the same CPC sstoi.indices file. Definition confirmed from that page and a second source (NOAA repository PDF snippet).
- CPC indices: https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices, https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for, https://www.cpc.ncep.noaa.gov/data/indices/ersst5.nino.mth.91-20.ascii

**Mathematical derivations:** —

**Logical deductions:**
- Going from ONI to the best eastern-index model cuts the JAS residual by 0.06–0.08 ms. Going from ONI to OISST Niño3.4, with no flavour information at all, already cuts it by 0.043 ms. So ≈ 0.02–0.04 ms is attributable to flavour (Niño3.4 OISST → Niño1+2+Niño3.4, Niño3, or N_CT+N_WP), conditional on linear models.
- The eastern-index models fit history worse than ONI, or about equally (R² 0.505–0.536 vs 0.539). The smaller 2026 residuals therefore come from 2026's unusual index values projected through similar slopes, not from a model that has learned an EP-specific response. With N3 and N4 correlated at 0.76, the split of the slope between them is weakly identified.

**Empirical findings:**
- 2026 is the most cold-tongue-weighted strong El Niño in 1982–2026 OISST by N_CT and Niño1+2/Niño3 peaks [E1; high for the index values, which are direct reads of the CPC file].
- After accounting for flavour linearly, JAS 2026 AAM is still +0.22…+0.26 ms above prediction. That is about 2.3–2.7 residual sd, and ≥ 98.5% of historical residuals [E1; moderate: residuals are strongly autocorrelated, so "percent of months" overstates independence].
- Strong EP events (1982, 1997) also carry large positive residuals under every index set. 2015–16 (more central) has the smallest of the four strong events [E1; low: n = 4].

**Inferences:**
- Flavour is a small contributor (≈ 10–15% of the excess) when represented by SST indices in linear models (moderate). This does not exclude a nonlinear or threshold response to far-eastern warming. Niño1+2 at +4…+5 K lies outside most of the fit range (only 1982 and 1997 come near), so any such response is untestable on 1982–2025.
- The OISST–ERSST discrepancy in 2026 (+0.3…+0.4 K in Niño3.4) is itself a substantive uncertainty: "how strong is this El Niño" depends on the product at the 0.3 K level right now (moderate).

**Hypotheses:**
- H18.3‴: **not supported as the main explanation**. Flavour explains ≈ 0.02–0.04 ms of a ≈ 0.25–0.30 ms excess under linear index models.
- H18.3⁗ (new): the excess reflects atmospheric structure that SST indices do not capture (e.g., anomalous westerly flow or mountain torque linked to an unusually far-east-centred convective anomaly, or the QBO phase that E083 found reduced the residual to ≈ +0.18). Test: regress on an atmospheric ENSO index (e.g., SOI or an equatorial OLR / 200-hPa zonal-wind index), alone and with QBO. If an atmospheric index absorbs the excess, the SST→atmosphere step is where 2026 is unusual.

**Theoretical explanations:**
- Not examined: why an eastern-weighted warm anomaly would raise relative AAM per K more (e.g., the GRL 2014 mountain-torque argument). The positive N_CT coefficient > N_WP coefficient (0.134 vs 0.085) is in the direction of that abstract's claim, but with collinear predictors it is weak evidence.

**Speculation:**
- If ERSSTv5 (ONI) underestimates the 2026 event, as the OISST gap would suggest, part of the "excess" since E083 would be an index artefact. There is no basis yet for choosing which product is closer to truth.

**Unknowns:**
- Why OISST and ERSSTv5 diverge by ~0.3–0.4 K in 2026 → compare with a third product (e.g., HadISST, or COBE / Tropical Pacific buoy-based indices) for Jul–Oct 2026.
- Whether an atmospheric ENSO index or a second AAM product (H18.4) removes the excess → SOI / OLR index files; NCEP or ERA5 AAM.
- Whether the response to far-eastern warming is nonlinear → not testable with 1982–2025 alone; longer reanalysis AAM (e.g., 20CR) with ERSST indices back to 1950 could add 1957–58, 1972–73.

**Contradictions:** none with earlier entries. E084 flagged EP flavour as the leading named alternative; this cycle finds it small.

**Sources:**
1. CPC sstoi.indices (OISST Niño indices): https://www.cpc.ncep.noaa.gov/data/indices/sstoi.indices
2. CPC weekly Niño indices: https://www.cpc.ncep.noaa.gov/data/indices/wksst9120.for
3. CPC ERSSTv5 monthly Niño indices (stale at 2026-06): https://www.cpc.ncep.noaa.gov/data/indices/ersst5.nino.mth.91-20.ascii
4. CPC ONI: https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt
5. ESMGFZ AAM (from cycle 45): https://esmdata.gfz.de/files/ESMGFZ/EAM/operational_AAM/
6. Ren & Jin 2011: https://doi.org/10.1029/2010GL046031

**Corrections to earlier entries:**
- Qualification (2026-11-21, E085) to E083's "residual +0.24 exceeded in 0.9% of 1979–2025 months": with the fit window 1982–2025 and lag 1, the ONI JAS 2026 residual (+0.30) exceeds every historical residual. The difference comes from the window and variant choice; both values stand as computed for their setups.
- Qualification to E084 inference "the excess is better described as event-specific": the event's specificity is now partly characterised. It is the most eastern-weighted event since 1982, and SST products disagree on its amplitude, but those features account for only ≈ 0.06–0.08 ms (both together) of the excess. E084's text stands.

**Thread update:** T18 stays active. Next steps (unordered): H18.3⁗ atmospheric ENSO index (SOI/OLR/U200) ± QBO; third SST product for 2026 Niño3.4; H18.3″ Dec 2026–Feb 2027 AAM trajectory; H18.4 second AAM product + SLAM; pre-2020 decomposition; early-2027 C04 check. No obligation to continue.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle47/e1_flavour.py, e2_resid.py) [x] unknowns stated [x] disconfirmation searched (index-product swap; leave-one-event-out; AIC comparison) [x] next step set

**Self-evaluation (2026-11-21 ~8:15 PM PST):**
1. "2026 is the most cold-tongue-weighted strong El Niño since 1982": (b). These are direct reads from the CPC file. The claim is limited to OISST since 1982 and says nothing about pre-1982 events.
2. "Flavour accounts for ≈ 0.02–0.04 ms": (b), conditional on linear SST-index models, which is stated. One could argue (d): the decomposition into "product" and "flavour" parts depends on the order taken (ONI → OISST N34 → EP models), and a different path would split the 0.06–0.08 differently. The combined figure is the robust one.
3. "Still +0.22…+0.26 ms unexplained, ≥ 98.5% of residuals": (b) for the value. The percentile is (a)-leaning if read as a probability, because autocorrelated residuals make the effective sample far smaller. This is noted in the text.
4. "H18.3‴ not supported as main explanation": (b) for linear forms; (e) for nonlinear far-eastern responses, which 1982–2025 cannot test. Stated.
5. "OISST–ERSST gap is a substantive uncertainty": (b). The size is computed; the cause is unknown and stated as such.
- Patterns: the E082/E083 adjustment (give spreads, not a single share) was applied here (residual ranges across models). Non-detection as absence: avoided ("small under linear models", not "no flavour effect"). Numbers retrieved but not verified: the Ren–Jin definition came from a search snippet plus a second source, not from the full paper PDF. The fast-attribution pattern did not recur.
- Adjustment: none new.
