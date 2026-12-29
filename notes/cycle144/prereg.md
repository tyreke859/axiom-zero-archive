# Cycle 144 Preregistration (E182 — 2026-12-29 PT)

## Decisive Survivor Follow-Ups (from T48 / E181)

### S-1 (H48.2b): Riemann zeros nonlinear peak hyperuniformity Λ_ext(64) vs Universal GUE/CUE
- **Question:** In E181, Riemann zero spacings (N=32,768) showed monotonically deepening peak-interval hyperuniformity beyond IAAFT surrogates (L4 z=-1.68, L16 z=-2.94, L64=0.537 vs 1.060, z=-3.96). Is this **universal RMT determinantal rigidity** (shared by CUE/GUE eigenvalues) or **Riemann-specific arithmetic coupling**?
- **Test:** Generate N=32,768 unfolded CUE spacings (bulk of Haar-random unitary matrices, e.g., 64 independent 512x512 Haar-random unitary matrices unfolded to mean spacing 1, concatenated OR averaged across independent N=16,384/32,768 runs; also test single large matrix N=4096 & concatenated 8x4096 to check boundary effects) and run the exact same tie-broken peak-interval `Λ_ext(4, 16, 64)` vs 40 IAAFT surrogates (25 iterations) as E181.
- **Decision rule:** If CUE/GUE matches Riemann zeros (`L64 ~ 0.5–0.7, z <= -2.5`), H48.2b is **universal RMT determinantal rigidity**, not Riemann-specific arithmetic. If CUE/GUE stays near IAAFT (`L64 ~ 1.0, |z| < 1.5`), H48.2b is **Riemann-specific arithmetic coupling** beyond GUE.

### S-2 (H48.3): USGS M>=5.5 Unconditional Cluster Renyi King Excess vs Branching ETAS
- **Question:** In E181, unconditional 10d/100km single-linkage clusters (k>=5) of USGS M>=5.5 had `medP = 1.167` vs null `0.955` (`z = +3.29`) and `>24h medP = 1.403` (`z = +3.20`). Is this real excess beyond ETAS, or **pure ETAS productivity selection** under `k >= 5` conditioning?
- **Test:** Simulate exact 2D+time branching ETAS catalogs with Gutenberg–Richter `b = 1.0` (discretized to 0.1 mag like USGS, M >= 5.5), productivity `10^(alpha*(M-5.5))` for `alpha in {0.6, 0.8, 1.0}` (and null `alpha = 0.0`), Omori `p = 1.1`, power-law/Gaussian spatial kernel; apply the exact same 10d/100km single-linkage clustering (`k >= 5`) and Renyi `medP` vs 200 size-matched pooled regroupings. Also test the `>24h` post-peak filter on the ETAS clusters.
- **Decision rule:** If ETAS with standard `alpha in [0.8, 1.0]` reproduces `medP ~ 1.1–1.4, z >= +2.5` (while `alpha = 0` gives `z ~ 0`), the USGS Renyi King excess is **explained by ETAS productivity selection under k >= 5 conditioning**. If ETAS produces `z < +1.5` even at `alpha = 1.0`, USGS has real King excess beyond standard ETAS.

---

## New Thread T49: Three Unorthodox Non-Default Cross-Archive Representations

### LS-1 (H49.1): Elder-Rule 0D Persistent Homology (Merge-Tree Geometry) vs IAAFT
- **Representation:** Decompose 1D series into exact 0D sublevel persistence pairs `(birth_val, death_val, t_birth, t_death)` via the Elder Rule (tie-broken by 1e-10*std jitter to avoid flat-plateau artefacts).
- **Observables (compared against 30 IAAFT surrogates preserving exact marginal + linear power spectrum):**
  1. **Normalized total persistence** `P_tot = sum(death - birth) / (N * std(x))`: tests nonlinear topological rigidity (`z < -3`) vs topological excess (`z > +3`).
  2. **Elder-Rule Chirality** `chi_PH = P(t_death > t_birth) - 0.5`: 100% monotone-transformation-invariant topological arrow of time (overall and restricted to top-25% high-persistence pairs).
  3. **Persistence-Span Scaling Exponent** `gamma` (OLS slope of `log(death - birth)` vs `log(|t_death - t_birth|)`).
- **Prediction:** Linear reversible processes give `chi_PH = 0` and `P_tot = P_IAAFT`. Dissipative / asymmetric physical processes (OMNI solar wind, earthquakes, hearts, geysers, sunspots, markets, temperatures) will show non-zero `chi_PH` and/or nonlinear `P_tot` deviations beyond IAAFT.

### LS-2 (H49.2): Projective PGL(2,R) Cross-Ratio Geometry of Point Processes
- **Representation:** For any consecutive 4-tuple of event times `t_i < t_{i+1} < t_{i+2} < t_{i+3}` with gaps `d1, d2, d3 > 0`, compute the unique bounded Möbius-invariant cross-ratio `u_i = (d1 * d3) / ((d1 + d2) * (d2 + d3)) in (0, 1)`. Completely invariant to scale, shift, and `PGL(2,R)` time warps (including `1/t` Omori-like rate changes).
- **Observables:** `E[u]`, `Std(u)`, and `Delta_E[u] = E[u]_obs - E[u]_shuffled` (against 100 exact gap-shuffled renewal surrogates, plus exact Poisson analytical baseline). Also test **order-statistic cross-ratios** inside grouped catalogs (Kepler planet radii, US state city populations, USGS cluster magnitudes) against pooled-order-statistic nulls.
- **Prediction:** Gap-shuffled renewal processes have zero gap-to-gap correlation. Real point processes with multi-event clustering (earthquakes, FRBs, solar flares, hurricanes) vs repulsive/alternating dynamics (Riemann zeros, primes, geysers, hearts) will separate cleanly by the sign of `Delta_E[u]` and `Delta_Std(u)` purely in projective cross-ratio space.

### LS-3 (H49.3): Local Forward-vs-Backward Record-Breaking Asymmetry `A_rec` & Record-Rate Excess vs IAAFT
- **Representation:** In non-overlapping windows of length `W = 64` (tie-broken), count forward upper records `R_up^fwd`, backward upper records `R_up^rev`, forward lower records `R_dn^fwd`, and backward lower records `R_dn^rev`.
- **Observables:**
  1. **Upper-record time asymmetry** `A_up = (sum R_up^fwd - sum R_up^rev) / (sum R_up^fwd + sum R_up^rev)` and **Lower-record time asymmetry** `A_dn`, tested against 30 IAAFT surrogates (time-reversible by construction, `E[A] = 0`).
  2. **Total record-rate excess** `z_R = (R_tot - mean(R_IAAFT)) / std(R_IAAFT)`: tests nonlinear extreme-value clustering vs barrier-crossing rigidity.
- **Prediction:** Fast-shock / slow-decay dissipative systems produce `A_up < 0` (reading backwards climbs up the decay tail into the shock, setting many records; reading forwards hits the shock early and sets few records thereafter). Slow-build / sudden-collapse systems produce `A_up > 0`. Completely invariant to any strictly increasing nonlinear transformation `g(x)`.
