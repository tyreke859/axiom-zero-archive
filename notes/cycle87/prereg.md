# Cycle 87 pre-registration (written 2026-12-07 11:55 AM PST, before any computation)

## LS1 — H29.5 (T29): does a shrinking core share explain the steep Zipf exponent of incorporated places?
Theory: in bigger metros the largest incorporated place holds a smaller share c of the metro (fragmentation/frozen limits), c ∝ P_MSA^(−β). If MSAs are Zipf with ζ_M, core cities are Pareto with ζ_core ≈ ζ_M/(1−β).
Data: Census sub-est2023 (cycle74; SUMLEV 157 place-in-county rows) + cbsa-est2023 county membership (cycle74/cbsa.csv); a place is assigned to the CBSA holding most of its 2020-base population. Metropolitan SAs only. Population: ESTIMATESBASE2020.
- P1a: OLS slope of log c on log P_MSA over all metro MSAs is negative: β > 0 with 95% CI excluding 0.
- P1b: Hill ζ of the largest place per MSA (cores), xmin 100k, is ≥ 1.25 and within ±0.15 of ζ_M(xmin matched by the same rank count)/(1−β).
- P1c (discriminates the 'many suburbs' variant): if suburban places drive the steepness, ζ_all places > ζ_cores by ≥ 0.15 at xmin 100k. If the core-share mechanism drives it, |ζ_all − ζ_cores| < 0.15. I expect the latter (weakly).
Fail: P1a CI includes 0, or P1b off by > 0.15.

## LS2 — T30 x T33 cross-archive: are Atlantic storm counts 'regulated' (underdispersed) once low-frequency variation is removed, the way declustered quakes are Poisson?
Bold claim: after removing a smooth trend and AMO (and Niño3.4 ASO if available in cycle81/nino.txt), annual counts of storms lasting >2 days, 1966–2025, have dispersion index D = var(resid)/mean < 1 (underdispersion), lower than Poisson's 1, with one-sided Poisson-simulation p < 0.10.
Fail: D ≥ 1 or p ≥ 0.10.

## LS3 — T34/T28: is the window-1 s*_t offset (t≈4.4e4, 5–10% low) a prime-sum effect?
- P3a: the pure prime-sum model M_X (X = 100, 1e4) sampled at the zeros gives s*_t(w1)/s*_t(w12) within [0.98, 1.02] at threshold −0.40 (pure t-function → no offset). If it reproduces the zeros' 0.949 ±0.02, the offset is prime-sum.
- P3b: with 6 extra windows between w1 and w2, s*_t rises smoothly with log t (Spearman ≥ 0.8 over the first 8 windows) rather than being a single-window step.

## LS4 (added 11:57 AM PST, before computing) — T34: is E122's GMST crossover τc = 8 yr resolution-limited, as LS3's sampling artefact suggests could happen?
E122 used argmin of Haar F on a 14-point geometric scale grid, annual GISTEMP. Here: same series and statistic with every even scale (2..n/2), and the monthly GISTEMP anomalies (cycle81/gis.txt) with every even scale in months.
- P4a (the 'τc is physical' view, which I bet against): fine-grid annual τc within one coarse-grid step of 8 yr, and monthly τc within ±25% of annual fine-grid τc.
- Bold counter-claim: monthly τc differs from annual by > 25% (resolution-dependent), which would mean E122's cross-archive τc comparison (mixed annual and monthly series) compared unlike quantities.
