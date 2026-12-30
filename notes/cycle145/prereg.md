# Cycle 145 preregistration (written 2026-12-29 ~19:55 PT, before any computation)

D-1 (decisive test of H48.2b' survivor): Riemann-zero peak-interval block rigidity Lambda_ext(64) vs IAAFT as a function of height.
 Data: Odlyzko zeros6 (first 2,001,052 zeros) cut into 10,000-zero chunks at log-spaced heights; zeros3 (10^12), zeros4 (10^21), zeros5 (10^22), 10,000 zeros each. Spacings unfolded by log(t/2pi)/(2pi).
 Matched-N calibration: CUE (one 10,000-size spectrum is too big; use 20 x 512 Haar spectra) at N=10,000 spacings; 40 IAAFT surrogates per chunk.
 H48.2b' predicts: deviation D = L64_obs - L64_surr shrinks toward 0 with height (approaches GUE/CUE null). Falsified if D at 10^21/10^22 is as negative as at low heights (within noise).
 Secondary (scaling law, blind): fit D vs 1/log(t/2pi) on zeros6 chunks only; predict D at 10^12, 10^21, 10^22 before looking.

D-2 (decisive test of H49.1a survivor): MLE-fit GJR-GARCH(1,1) to S&P500 and NASDAQ daily log returns (same series as cycle 144). Simulate 200 paths each with (a) Gaussian innovations, (b) bootstrapped standardized residuals (filtered historical simulation). Compute Elder-rule chi_PH on each path (same function as cycle 144).
 H49.1a survives only if real chi_PH exceeds the 97.5th percentile of BOTH fitted-model distributions. Killed if real chi_PH lies inside the fitted-model (b) distribution.

LS-1 (exploratory long shot, duality speculation): prime gaps near x = 1e6, 1e8, 1e10, 1e12 (about 10,000 consecutive primes each, segmented sieve), unfolded by log p, Lambda_ext(64) vs IAAFT. Speculative prediction: if peak rigidity is an explicit-formula phenomenon, prime-gap D should also show a systematic monotone trend with log x. Null: D ~ 0 at all heights. Either outcome recorded.
