# Cycle 121 (E159) Pre-Registration — 2026-12-19 PST

Written BEFORE running any Cycle 121 simulations or empirical tests.
Carries forward Cycle 120's reasoning adjustment: analytical coherence/variance budgets (c_k = 2*pi^2 * delta_k^2 * Var(b)/P) were computed first in `coherence_budget.py` so every simulation targets the informative regime.

## Part 1: Full Follow-up of Survivor H44.1 (Gaussian Diophantine Phase-Smearing Law)

Theory under test:
For a convergent p-adic multiplicative map with step -1 (prob 1 - q_up) and +(log_p(a) - 1) (prob q_up),
  Var(b)/P = Var(Delta x) / (|mu|^3 * (log_p a)^2),
and the m-th overtone of continued-fraction convergent r/k of log_p(a) (error delta_k = |k log_p a - r|) decays as:
  A_{mk}(P) = A_{mk}(0) * exp(-c_{mk} * P),   c_{mk} = 2 * pi^2 * (m * delta_k)^2 * (Var(b)/P).

### 1A. Out-of-Sample Third, Fourth, and Fifth p-adic Maps
1. **5-adic (6n+r)/5** (r in {-2,-1,+1,+2} nearest multiple of 5; mu = -0.10937, Var(b)/P = 122.287; convergents k=53 [c_53 = 0.038349/P] and k=256 [c_256 = 0.000357/P]):
   - **P-A1a:** At P in {12, 20, 28}, k = 53 is the dominant harmonic in k in [2, 200] (> 10x median noise floor and > 10x matched continuous-threshold Markov walk).
   - **P-A1b:** Across P in {12, 20, 28, 36}, fitted exponential decay slope of A_53(P) lies within +-20% of c_53 = 0.038349/P ([0.0307, 0.0460]); overtone k = 106 (m=2) decays within +-25% of 4*c_53 = 0.1534/P where above noise.
   - **P-A1c (Convergent jump k = 53 -> k = 256):** Across P in {20, 40, 60, 80, 100, 120}, A_53(P) decays exponentially below A_256(P) and k = 256 becomes the dominant harmonic with near-zero decay (c_256 = 0.000357/P).
2. **7-adic (8n+r)/7** (r in {-3,-2,-1,+1,+2,+3}; mu = -0.08404, Var(b)/P = 206.309; convergent k=102 [c_102 = 0.001470/P]):
   - **P-A2a:** At P in {16, 32, 48, 64}, k = 102 is the dominant harmonic in k in [2, 350] (> 10x median noise floor), with overtones k = 204, 306 decaying at 1:4:9 rates (c_102 = 0.001470, c_204 = 0.00588, c_306 = 0.01323/P; fitted slopes within +-25% where SNR > 10).
3. **2-adic (3n-1)/2** (same log_2(3) and Var(b)/P = 27.975 as Collatz 3n+1, distinct cycles [1], [5,7,10], [17,...]):
   - **P-A3a:** Stopping upon entering the attractor set (n <= 20), k = 53 locks (> 10x noise) and its decay slope across P in {30, 60, 90, 120} matches c_53 = 0.005011/P within +-20% ([0.00401, 0.00601]), demonstrating universality of c_k independent of the +1/-1 funnel, while A_53(0) differs from 3n+1.

### 1B. High-P Convergent Jump on 3-adic (4n+-1)/3 (k = 42 -> k = 527)
- Using 1024-bit integer arithmetic in C and unbinned exact Fourier projection (eliminating sinc bin-averaging attenuation) across P in {20, 50, 100, 200, 300, 400, 500, 600}:
  - **P-B1:** ln A_42(P) is linear in P over P in [20, 500] with slope within +-15% of c_42 = 0.003960/P ([0.00337, 0.00455]). Curvature or slope departure outside +-15% falsifies the pure Gaussian propagator at high P.
  - **P-B2:** A_527(P) remains flat within +-15% over P in [20, 600] (predicted decay 0.1%). If A_527(20) is detected above noise, A_527(P) overtakes A_42(P) within +-15% of the parameter-free crossover P* = ln(A_42(20)/A_527(20)) / (c_42 - c_527) + 20.

### 1C. Quantitative Model of the Small-n Funnel Prefactor A_k(0)
- Decompose T(n) = T_hi(n -> g) + T_lo(g -> 1) at first entry g <= M. Define gate stopping-time anomaly W(g) = T_lo(g) - log_p(g)/|mu|.
- **P-C1:** Test the gate-phasor formula A_k^gate = 2 |sum_g pi_g W(g) exp(-2*pi*i*k*log_p(g))| (and the exact conditional-time decomposition including E[T_hi | g] - (P+u-log_p g)/|mu|) against the measured unbinned A_k(0) for 3-adic (4n+-1)/3 (k = 42, 84, 126, 527), 2-adic (3n+1)/2 (k = 53), and 2-adic (3n-1)/2 (k = 53). Threshold: predicted A_k(0) within 30% of observed, or else diagnose the exact quantitative discrepancy.

## Part 2: Bold Cross-Archive Long Shots

### LS-1 (T44/T05 x T29/T24/T13): Gaussian Benford Damping vs Discrete/Zipf Boundary Floor
- For archive datasets, compute first Benford Fourier mode |c_1| = |mean(exp(2*pi*i*log10(X)))|, empirical sigma = std(log10(X)), Gaussian prediction G_1 = exp(-2*pi^2*sigma^2), and finite-N noise scale 1/sqrt(N).
- **P-LS1a:** US incorporated places (notes/cycle74/sub-est2023.csv, 2023 pop > 0) obey Gaussian damping (|c_1| <= 3 * max(G_1, 1/sqrt(N))), whereas Gutenberg word frequencies (notes/cycle119/pg*.txt) violate Gaussian damping by > 10x due to discrete X = 1, 2, 3 lower cutoff.
- **P-LS1b:** Kepler planet orbital periods & radii (notes/cycle60/koi.csv) fall in the intermediate sigma regime where |c_1| matches G_1 within a factor of 3.

### LS-2 (T15 x T35 x T28): Global Earthquake Inter-Event Spectral Rigidity F(L)
- Using global earthquake catalogs (notes/cycle100/glob_2000.csv..glob_2025.csv):
- **P-LS2a:** Raw global earthquakes are super-Poisson even at L = 0.5 (F(0.5) > 1.2) and strongly super-Poisson at L = 20 (F(20) > 5) due to Omori aftershocks.
- **P-LS2b:** After space-time declustering (excluding events within 30 days and 200 km of a prior larger event), F(L) over L in [0.5, 20] collapses to near-Poisson (0.85 <= F(L) <= 1.35), showing no Riemann-like exclusion (F < 0.7).
