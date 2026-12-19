# Cycle 120 Pre-Registration (2026-12-18 PST)

Four cross-archive long shots, each testing a falsifiable quantitative prediction before looking at the cycle120 outputs.

## LS-1 (T24 × T28 × T35.a): Orbital log-period spacing repulsion & radius coupling in Kepler 3+ planet systems
- Data: `notes/cycle60/koi.csv` (confirmed + candidate KOIs, filtered to 3+ planet systems, using `koi_period` and `koi_prad`).
- Metric 1: Adjacent log-period spacing ratio `r_tilde = min(s_i, s_{i+1}) / max(s_i, s_{i+1})` where `s_i = ln(P_{i+1}/P_i)`.
- Metric 2: Within-system lag-1 correlation of log-spacings `corr(s_i, s_{i+1})` after removing system-mean spacing (or standardized within 4+ planet systems), compared against a hard-core (shifted-exponential / empirical-marginal) renewal null (i.i.d. draws from the empirical spacing distribution of the same multiplicity).
- Metric 3: System-level coupling between spacing regularity (mean `r_tilde`) and radius similarity (`-|Delta ln R|`).
- Predictions:
  - P1a: `mean(r_tilde)` exceeds Poisson (0.386) AND exceeds GUE (0.600), because Hill stability + dynamical packing imposes a sharper lower cutoff than linear/quadratic level repulsion.
  - P1b: Unlike a pure hard-core renewal process (which has zero lag-1 correlation of spacings after removing system scale), within-system consecutive spacings in 4+ planet systems show non-zero lag-1 correlation (either negative from alternating tight/wide packing or positive from uniform resonant chains) distinguishable from within-system permutation null at p < 0.01.
  - P1c: More regularly spaced systems (higher `r_tilde`) have more similar adjacent planet radii (positive Spearman correlation between system `r_tilde` and `-|Delta ln R|`, p < 0.01).

## LS-2 (T04 × T05): Continued-fraction convergent harmonic locking in the 3-adic (5n+r)/3 Collatz-like map
- Map: `T(n) = n/3` if `n % 3 == 0`; `(5n+1)/3` if `n % 3 == 1`; `(5n+2)/3` if `n % 3 == 2`.
  - Drift per step: `(1/3) ln(1/3) + (2/3) ln(5/3) = -0.02565 < 0`.
  - Ratio of log step sizes: `log_3(5) = 1.46497352...`, continued fraction `[1; 2, 6, 1, 1, 2, ...]`, convergents `1/1, 3/2, 19/13, 22/15, 41/28, 104/71, ...`.
- Test: Compute stopping-time profile `tau(x)` (steps to reach `<= 100` or cycle) averaged in fine bins of `u = log_3(x) mod 1` across `3^20` to `3^40` (large random/stratified samples, compiled C), take the Fourier spectrum in `u`, and compare against a matched i.i.d. Markov random walk on `log_3(x)` with step `-1` (p=1/3) and `log_3(5)-1` (p=2/3).
- Predictions:
  - P2a: The dominant Fourier harmonic `k >= 2` of the detrended stopping-time profile over `u = log_3(x) mod 1` is a convergent denominator of `log_3(5)` — specifically `k in {13, 15, 28, 71}` — and NOT 12 or 53.
  - P2b: Just as E061 found for standard Collatz (real harmonic-53 amplitude ~3.3x larger than the narrow-landing Markov walk), the deterministic 3-adic map's dominant convergent harmonic amplitude exceeds the matched i.i.d. Markov random walk's amplitude by at least 1.5x.

## LS-3 (T15 × T24 × T13 × T29): Båth's-law top-gap ratio `R = E[ln(X_1/X_2)] / E[ln(X_2/X_3)]` across heavy-tailed domains
- Theory: For i.i.d. Pareto(alpha) draws of size N >= 3, `G_12 = ln(X_(1)/X_(2)) ~ Exp(alpha)` and `G_23 = ln(X_(2)/X_(3)) ~ Exp(2 alpha)`, independent of N and alpha, giving universal ratio `R = E[G_12] / E[G_23] = 2.0` (and `E[G_12 / (G_12 + G_23)] = 1/3`? Wait: check exact math: if `U ~ Exp(1), V ~ Exp(2)`, `U/(U+V)` has PDF `2/(1+x)^2`? Compute exact value in code!).
- Domains tested (all on disk):
  1. Kepler 3+ planet systems (`koi.csv`): planet radii `R_(1), R_(2), R_(3)`.
  2. English books (`notes/cycle119/pg*.txt`, 40 books): top word frequencies `f_(1), f_(2), f_(3)`, AND content words (excluding top-20 function words) `f_(21), f_(22), f_(23)`? No, top 3 after stripping stopwords.
  3. US states' cities / counties (from `notes/cycle74` or `cycle112`).
  4. Synthetic i.i.d. Pareto(1.0) and Lognormal(0, 1) baselines.
- Predictions:
  - P3a (Anti-Båth in Kepler): Kepler planet radii have `R < 2.0` (95% bootstrap CI below 2.0) — disk-mass/peas-in-a-pod compression suppresses "primate planets".
  - P3b (English books): Raw top-3 words have `R != 2.0` (fixed syntactic function words), while stopword-stripped top-3 content words shift closer to Pareto `R ~ 2.0`.
  - P3c (US states' cities/counties): Within US states, city/county population top-gap ratio `R > 2.0` (primate-city excess) OR matches Pareto `R ~ 2.0`.

## LS-4 (T28 × T27 × T24 × T30/T35): Long-range spectral rigidity / Fano factor `Sigma^2(L)/L` across archive 1D point processes
- Measure: Unfolded number variance `Sigma^2(L) = Var(N(L))` and Fano factor `F(L) = Sigma^2(L) / L` for window sizes `L in {0.5, 1, 2, 5, 10, 20}`.
- Processes:
  1. Riemann zeros (`zeros6.gz`) — positive control (hyperuniform, `F(L) ~ (ln L)/(pi^2 L) -> 0`).
  2. Solar-cycle extrema / sunspot-cycle intervals (T27 data on disk) — phase-clock vs random walk.
  3. Unfolded Atlantic TC genesis times (`hurdat2.txt`, 1966–2025, unfolded by climatological day-of-year rate).
  4. Unfolded Kepler multi-planet log-periods (within 4+ planet systems, `L in {0.5, 1, 2}`).
- Predictions:
  - P4a: Riemann zeros show monotonic decay `F(L) < 0.15` by `L = 5`.
  - P4b: Atlantic TC genesis is sub-Poisson at `L = 0.5` (exclusion core) or near 1, then becomes **super-Poisson** (`F(L) > 1.2`) by `L = 10` due to interannual/ENSO/MJO modulation — refuting long-range rigidity despite the short-range exclusion core.
  - P4c: Solar-cycle intervals stay sub-Poisson (`F(L) < 0.5`) through `L = 5` if phase-locked, vs approaching/exceeding constant `c` if random walk.
