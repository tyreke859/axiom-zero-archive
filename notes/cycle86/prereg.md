# Cycle 86 pre-registration (written before computing, 2026-12-07 8:01 AM PST by box clock (TZ=America/Los_Angeles))

Survivor follow-up (E123 P-A2 "zeros' Haar crossover fixed in t units", untested alternative = its own threshold choice; real test = H34.3).
 SV1 (threshold robustness): recompute s* with thresholds -0.25, -0.40, -0.55 on the 12 E123 windows. Survives if for each threshold s*_t (t units) has sd/mean <= 0.06 over windows 2-12 while s* in zeros grows by >= 1.25x low->high. Fails otherwise.
 SV2 (H34.3, the strong prediction): replace delta_n+1/2 by the truncated prime sum M_X(t) = (1/pi) sum_{p^m<=X} sin(m t ln p)/(m p^{m/2}) sampled at the same zeros, X in {10, 100, 1e4}. Predictions:
   (a) for X >= 100 the first local minimum of Haar F (in t units) lies within +-10% of the zeros' value (20.4-21.3 t) in low, mid and high windows;
   (b) corr(log F_model, log F_zeros) over window sizes 10-200 t units >= 0.8 for X = 1e4;
   (c) at small scales (< 4 t units) the model F is BELOW the zeros' F (truncation removes the jump structure), so the model alone cannot fix s*; s* belongs to the large-prime/X cutoff, not to p=2.
   Fails if (a) misses in 2 of 3 windows, or (b) < 0.6.
 Independent route: closed-form Haar response for a sum of sinusoids under uniform t sampling, F^2 = sum a_k^2/2 * R(w_k h)^2, R(x) = 2 sin^2(x/2)/(x/2) / ... (derive in code), compared with sampled-at-zeros model.

Long shot LS1 (H34.4): E110's s^2 block-variance ratio rescaled so that blocks are fixed in t units (B_t = B * rho_ref / rho(t), B_ref = 1000 at the median-density window). Bold prediction: the height trend collapses: Spearman(ratio, Lmax) |rho| < 0.4 (vs +0.89 at fixed B in zeros). Fails if rho >= +0.6. (My prior: likely fails, because ratio falls with B and the B change across windows is only ~1.36x.)

Long shot LS2 (dual domain, primes side of the explicit formula): E(u) = (psi(e^u) - e^u) / e^{u/2}, u in [5, 23] (x up to ~9.7e9), own segmented sieve.
   (a) Haar large-scale slope over window sizes 1.5-6 u-units <= -0.7 ("bounded-sum" regime like the zeros);
   (b) bold: first local minimum of F at window s_u within +-15% of 1.15 x 2 x (2 pi / gamma_1) = 1.02 u-units (i.e. the same ratio to the dominant period's Haar null as the zeros showed for p=2: 20.85/18.12);
   (c) the minimum location is the same (+-10%) in u in [5,14] and [14,23].
   Fails per item.

Long shot LS3 (added 8:06 AM PST before computing; cross-investigation T29 x E123 "units" speculation): legal city limits steepen Zipf (places zeta 1.44 vs metro/UA ~1.0, E112-E113) because big cities' boundaries are frozen where annexation is hard (Northeast/Midwest township states) and elastic elsewhere.
   (a) Hill zeta (MLE, xmin = 100k, 2020 base) for incorporated places in Census Northeast+Midwest exceeds that for South+West by >= 0.30. Fails if difference < 0.15 or reversed.
   (b) For density-built Urban Areas (if state is recoverable), the same regional difference is |d| < 0.15 (the unit removes the boundary effect). Fails if UA shows a difference of the same sign >= 0.30.

Extra check SV3 (added 8:08 AM PST before computing): pointwise, corr(delta_n+1/2, M_X(gamma_n))^2 for X = 10, 100, 1e4 equals var(M_X)/var(delta) within +-0.03 (residual S - S_X uncorrelated with S_X, diagonal picture), in low and high windows. Fails if off by > 0.05 in either.

Extra test H34.5 (added 08:07 PST, after writing it as a hypothesis in the draft entry, before computing): in E110's 22 windows, replace spacings s_n by s'_n = 1 + diff(delta_n - M_100(gamma_n)) (small-prime component removed). Prediction: the high-minus-low difference in the s^2 block-variance ratio at B = 1000 (mean of windows with Lmax > 2.6 minus window 1) shrinks by >= 70%, and Spearman vs Lmax falls below +0.4. Fails if the difference shrinks by < 30% or Spearman stays >= +0.7.
