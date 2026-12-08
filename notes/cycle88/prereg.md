# Cycle 88 pre-registration (written 2026-12-07 ~7:53 PM PST, before any of these computations)

## LS1 — held-out test of H30.6 (hurricane-count underdispersion), bold "basin capacity" theory
Theory (speculation): hurricanes in one basin draw on a shared, depletable resource (upper-ocean heat / favourable environment); each hurricane makes the next less likely for a while, so seasonal hurricane counts are more regular than Poisson once known climate drivers are removed. Weaker storms do not deplete it.
Data: HURDAT2 NE Pacific (hurdat2-nepac-1949-2025-092926.txt), held out from E125 (which used Atlantic only).
P1a: NE Pacific hurricane counts 1971–2025 (satellite era), Poisson GLM with linear trend + Niño3.4 (Aug–Oct mean, same index as E125): dispersion D < 1 and P(sim D ≤ obs) < 0.10. Fails otherwise.
P1b: NE Pacific named storms that never reached hurricane strength: NOT underdispersed (P(sim ≤ obs) > 0.10).
P1c: Atlantic hurricanes 1900–1965 (pre-satellite era, independent of E125's 1966–2022), trend + AMO + Niño3.4: D < 1, P < 0.10. (Weak test: undercount in this era adds thinning, which keeps Poisson.)

## LS3 — within-season spacing (direct test of the same theory)
If depletion operates, successive hurricane formation times (first 6-hourly fix at ≥64 kt) within a season should be more evenly spaced than a seasonally inhomogeneous null.
Null: for each season keep the hurricane count, draw formation day-of-year from the pooled empirical distribution of all formation days in the era (with ±3 d jitter), 4000 replicates.
P3 (bold): fraction of successive-formation gaps < 3 days is BELOW the null's 10th percentile, in the Atlantic 1966–2025 AND NE Pacific 1971–2025. Opposite (clustering, e.g. MJO/wave trains) or null counts as failure.

## LS2 — why do non-core places cap at ~300–400k? (H29.6)
Two rival theories. "Fixed fraction": largest non-core place ∝ MSA population (slope ≈ 1). "Saturation/land cap" (bold one I state as my bet): largest non-core place grows sublinearly and saturates; for metros ≥ 1M the log–log slope of largest non-core place vs MSA population is < 0.5.
P2: OLS slope (MSAs ≥ 1M, cycle87 join) < 0.5 with its 95% CI upper bound < 0.8. Fails if slope ≥ 0.5.
