# Cycle 109 pre-registration (written 2026-12-14 ~7:54 PM PST (box clock UTC 03:53), before any test ran)

Question: (a) is the T41 strata diagnostic blind to clustering (H41.1)? (b) does the *shape* of an exclusion core near zero separation (onset exponent) sort catalogs into "smooth physical repulsion" vs "rule/blur" classes, across sunspot-group catalogs (T36) and TC genesis (T35)?

Cross-reference rationale: T10/E110 (Riemann zeros, level repulsion g ~ x^2), T35 (TC genesis exclusion), T36 (sunspot new-group exclusion core, catalog-set) and T38 (ComCat association hole) all found exclusion cores, always compared by *depth* only. None looked at the *shape of onset*. Derivation (to check in-entry): any smooth isotropic conditional intensity in 2D with g(0)=0 has zero gradient at 0, so g ~ c r^2 (beta=2) generically; a sharp distance rule gives a step (large beta); a blurred or partial rule gives g(0)>0.

Model for all onset fits: g(r) = g0 + (1-g0)(1-exp(-(r/r0)^beta)), Poisson likelihood of observed pair counts given null-expected counts per fine bin.

LS1 (H41.1, clustered worlds, sim): no true effect; events in clusters (heavy-tailed sizes) that share stratum, PM label propensity and Mw-label propensity independently drawn per cluster.
 Predictions: (i) event-level within-stratum permutation FPR at 0.05 > 0.15; (ii) among false-positive worlds, median r >= 0.7 (diagnostic reads cluster noise as within-stratum); (iii) one-event-per-cluster FPR within 0.02-0.08.
 Fail of the 'blind' claim: median r < 0.5 among false positives.

LS2 (sunspots, DPD and NOAA same-day data, cycle98 machinery, 1 deg bins 0-12 deg):
 Bold prediction: DPD onset is smooth-type: g0 < 0.10 and beta in [1.4, 2.6]. NOAA is floor-type: g0 > 0.25.
 Fail: DPD beta outside [1.4, 2.6] or g0 >= 0.10; or NOAA g0 <= 0.25.

LS3 (TC genesis, cycle89 genesis.csv, def 'usa' and 'any' as available, all basins 1981-2025, |dt|<3 d, 100 km bins 0-1500 km, within basin-season permutation of times):
 Bold prediction: TC onset is smooth-type (g0 < 0.15, beta in [1.4, 2.6]).
 Fail otherwise. If the fit is unidentifiable (CI of beta spans >2 units), record inconclusive.

Method check (before reading real fits): fit recovers beta on synthetic expected-count profiles with beta=2, step+blur, and floor.
Uncertainty: profile/bootstrap of beta by Poisson resampling of observed counts (200 draws); registered here per E146's adjustment.
