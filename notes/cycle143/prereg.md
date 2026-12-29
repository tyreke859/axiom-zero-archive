# Cycle 143 (E181) Preregistration — 2026-12-29 PT

Four tests, zero overlap with T45's waiting-time arrow / Z_lag machinery:

## S-1 (Decisive Survivor Test from E180 / T47 H47.3b & I2): Daisy & Old Faithful electronic vs visual/webcam lunar-phase & M2 test
- **Question:** In GeyserTimes Daisy (`gt_4_Daisy.json`) and Old Faithful (`gt_2_Old_Faithful.json`), does the lunar-synodic (29.5306 d) AND M2 (12.4206 h) Rayleigh signal disappear in electronic-logger (`E == 1`) eruptions and/or daytime eruptions, proving both are moonlight/lunar-day visibility aliases rather than solid-Earth tides?
- **Prediction (P-S1a):** In `E == 1` (electronic) eruptions, both lunar-synodic and M2 Rayleigh Z drop to null (nonsense-period rank > 0.05, day ≈ night).
- **Prediction (P-S1b):** Daisy's M2 (12.4206 h) Rayleigh excess (E180 rank 0.003) vanishes in daytime-only observations (local 08:00–16:00) and concentrates in nighttime observations, confirming I2 (lunar-day visibility alias of full-moon/moon-up nights).

## LS-1 (Unorthodox Long Shot 1 — The Diophantine Microscope): Adjacent Rational Locking in Consecutive Ratios
- **Human default inverted:** Measuring consecutive ratios `r_i = min(x_i, x_{i+1}) / max(x_i, x_{i+1}) in (0, 1]` in continuous linear/log space instead of number-theoretic Diophantine space (proximity to small-denominator rationals `p/q` with `q <= 5` excluding `1/1`, plus continued-fraction partial quotient `a_2` tail excess and Stern-Brocot depth).
- **Exact null:** Circularly shifted / randomly permuted pairs `(x_i, x_{\pi(i)})` from the *exact same* sequence (200 permutations), which cancels 100% of quantization, rounding, and marginal distribution effects.
- **Metrics:**
  1. `R_lock(eps)`: fraction of consecutive pairs with `min_{1<=p<q<=5} |r_i - p/q| < eps` (`eps = 0.015`) minus permutation-null mean, expressed as z-score `z_lock`.
  2. Mean Stern-Brocot / continued-fraction complexity `C_CF = mean(sum(a_1..a_3))` or `P(a_2 >= 5)` vs permutation null (note: exact `p/q` has truncated CF, near-`p/q` has huge `a_2` or `a_3`).
- **Domains (10):** Kepler adjacent planet period ratios (within-system adjacent vs shuffled across systems + non-adjacent pairs), Josquin musical pitch ratios (positive control), Riemann zero spacings (repulsion control), prime gaps, Collatz stopping times, Fantasia heartbeats (Y1, O1), Old Faithful & Daisy intervals, FRB 20201124A waiting times, USGS M>=5.5 inter-event times, S&P 500 daily |returns|.
- **Falsifiable prediction (P-LS1):** Positive controls (music, Kepler orbital periods) show strong `z_lock > +3`; non-orbital physical/mathematical sequences show `|z_lock| < 3` once exact marginal permutation is applied, UNLESS genuine subharmonic/arithmetic ratio locking exists (e.g. 2:1 or 3:2 modes in geysers, heartbeats, or Collatz/primes).

## LS-2 (Unorthodox Long Shot 2 — Nonlinear Peak-Process Rigidity vs IAAFT Surrogates)
- **Human default inverted:** Measuring linear autocorrelation / power spectra / raw `Lambda(m)` (which E180 showed is dominated by 1/f slow drift) instead of extracting the *local maxima* of each series as a derived point process and comparing its mean peak spacing `E[L]` and peak-spacing rigidity `Lambda_ext(m)` (m = 4, 16) against **IAAFT surrogates** (which match BOTH the exact marginal distribution AND the exact linear power spectrum).
- **Null:** 50 IAAFT surrogates per series (exact marginal + exact power spectrum).
- **Domains (10):** Riemann zero spacings, prime gaps, Collatz stopping times, Fantasia heartbeats (Y1, O1), Old Faithful intervals, Earth LOD (EOP C04), monthly sunspots (SILSO), daily HadCET temperature, S&P 500 daily log-returns, FRB 20201124A waiting times.
- **Falsifiable prediction (P-LS2):** Even at fixed power spectrum + fixed marginal, driven/oscillatory/biological systems (sunspots, heartbeats, geysers, LOD) show nonlinear peak hyperuniformity (`Lambda_ext < Lambda_IAAFT`, `z < -3`), whereas Riemann zeros / primes / S&P 500 / Collatz either match IAAFT or show nonlinear clustering (`z > +3`).

## LS-3 (Unorthodox Long Shot 3 — Scale-Free "King vs Peer" Renyi Order-Statistic Law)
- **Human default inverted:** Fitting parametric tail exponents (Zipf `zeta`, Gutenberg-Richter `b`, Pareto `alpha`) per domain instead of canceling the exponent via the Renyi spacing ratio `P = D_1 / mean(D_2..D_m)` where `D_k = k * (X_(k) - X_(k+1))` on log-sizes (or magnitudes), and subtracting the exact size-matched pooled-catalog null `P_pooled` (200 random regroupings of the pooled catalog into the same group sizes).
- **Metric:** `Delta_P = median(P_within) - median(P_pooled)` (and Mann-Whitney / permutation z-score `z_KP`), plus the direct top-gap excess `Delta_D1 = mean(D1_within) - mean(D1_pooled)`.
- **Domains (7):**
  1. Kepler multi-planet systems (`koi.csv`, log planet radii grouped by host star, `k >= 4`: T24 Peas in a pod).
  2. US incorporated places by State (`sub-est2023.csv`, log 2023 population grouped by state: T29 Zipf / primate city).
  3. Earthquake mainshock-aftershock clusters (`usgs_m55_1973_2025.csv`, magnitudes grouped by 30-day / 100-km space-time cluster, `k >= 5`: T15 Bath's law).
  4. Atlantic Hurricane Seasons (`hurdat2.txt`, storm peak winds grouped by year, `k >= 6`: T30).
  5. Football League Seasons (`matches.json`, team total points grouped by league-season, `k >= 16`: T31).
  6. Novels (`cycle30/pg*.txt`, log word frequencies of top words grouped by book vs pooled: T13).
  7. Collatz blocks of size 50 (log stopping times, mathematical control: T04).
- **Falsifiable prediction (P-LS3):** `Delta_P` cleanly separates grouped systems into **King/Competitive-Exclusion** (`Delta_P > 0`, `z > +3`: earthquakes, cities) vs **Peer/Shared-Scale** (`Delta_P < 0`, `z < -3`: Kepler planets, hurricanes) — or falsifies the King effect in cities/earthquakes once the exact pooled-tail null is subtracted.
