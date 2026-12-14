# Cycle 108 pre-registration (written 2026-12-14 ~11:58 AM PST, before any of the tests below were run)

Question (one sentence): can a "strata-fineness" diagnostic (observed within-stratum z ÷ z expected if the marginal effect were fully within-stratum) tell within-stratum effects from compositional ones, and what does it say when turned on the CNEOS PM excess and, as a cross-domain long shot, on the metabolic-scaling exponent?

## F1 (T41 validation, simulation)
Synthetic catalogs, N=20,000, nested strata (5 coarse ⊃ 50 medium ⊃ 500 fine), binary label y, binary "PM" covariate x.
World W: true within-stratum log-odds effect of x; stratum base rates vary; P(x) varies by fine stratum independently of base rate.
World C: no within-stratum effect; fine strata with high base rate also have high P(x) (composition), tuned so the marginal effect is similar to W.
Diagnostic r_s = z_obs(s) / median z_inj(s), where z_inj is from labels simulated from stratum means + the *marginal* PM difference injected within strata.
Prediction (method works): at the finest scheme, W gives r ≥ 0.5 and C gives r < 0.5 in ≥ 90% of 100 replicate worlds each. Fail → T41 dropped per its own drop rule.

## F2 (T39 × T41: CNEOS PM excess of velocity solutions)
888 located events, y = speed listed, x = local time 12–24 h. Schemes: none; era (cuts 2005.00, 2009.27, 2012.56); era × 45° lon sector; era × sector × energy tertile; era × sector × energy tertile × |lat| (<30°, ≥30°).
Prediction (registered; my expectation from E142–E144 that the PM excess is within-stratum): r ≥ 0.7 at the finest scheme whose injected power (P(z_inj>1.96)) ≥ 0.5. Compositional reading: r ≤ 0.3. Between: inconclusive.

## LS3 (H39.8 duration/penetration mediation, bold)
Among located events with altitude listed (2005+): lower peak altitude → more likely to have a speed, and adding altitude (linear, km) to logit(speed ~ PM + era + lon sector + log E) shrinks the PM coefficient by ≥ 30%. Both needed to pass. Mechanism story (speculation): afternoon (catching-up) meteoroids are slower, penetrate deeper, burn longer, so give more frames for a speed solution.

## LS4 (cross-domain long shot, T06 × T41: is the mammal BMR exponent partly compositional across clades?)
BAS mammal data (bas_mammals_used.csv, use==1) + gbif_orders.csv (order, family; genus = first word of species). OLS log10 MR on log10 M with fixed effects for: none; order; family; genus (only strata with ≥2 species and log-mass range ≥0.3 contribute to the within slope).
Bold prediction: the slope falls as strata get finer, within-genus slope ≤ 0.675 (≥0.05 below within-order). Fails if within-genus ≥ 0.70. Known alternative that would also produce a fall: regression dilution (mass measurement error relative to the small within-genus mass range). Check: the within-genus slope among genera with mass range ≥ 0.6 log units should be ≥0.03 higher than among genera with range 0.3–0.6 if dilution drives it.

## LS5 (bold, T38 × T39: does an "association radius" exist in CNEOS?)
ComCat merges cross-network duplicates inside ~100 km/16 s (E138). If CNEOS de-duplicates multi-sensor detections by a similar rule, there should be no pairs of events within 1 day closer than some radius, but that's untestable at n=1,074 (E143: 3 pairs <1 h, all >8,000 km). Instead: prediction that the energy-to-location-missing share differs by sensor era? — dropped before running as underspecified; recorded here so the omission is visible.
