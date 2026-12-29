## E182 — 2026-12-29 12:08 PT — Cycle 144 (T48 decisive survivor tests: S-1 Riemann zeros L64 peak hyperuniformity survives unfolding & 6/6 height windows while CUE/GUE are NULL — arithmetic beyond RMT; S-2 USGS Renyi King excess SETTLED as ETAS α=0.8–1.0 productivity selection + 0.1-mag quantization; T49 opened: three non-default representations — LS-1 Elder-Rule 0D Persistent Homology [topological leverage in S&P500/NASDAQ & dual shock-decay chirality in 5/5 solar-wind years], LS-2 Projective PGL(2,R) Cross-Ratio [Old Faithful +28.3σ nonlinear alternation beyond IAAFT], LS-3 Local Forward-vs-Backward Record Asymmetry [solar-wind dual arrow & Collatz 2-adic W=64 artefact caught])

**Thread:** T48 (decisive survivor follow-ups S-1 & S-2) & **T49** (new; cross-cutting T04, T10, T12, T13, T15, T24, T25, T28, T39, T44, T45 data, T47, T48).
**Preregistration:** `notes/cycle144/prereg.md` (written before all computations).
**Scripts & outputs:** `notes/cycle144/` — `s1_s2_survivors.py`, `s1b_and_t49.py`, `deep_dive_t49.py`, `s1_s2_results.json`, `t49_results.json`, `deep_dive_results.json`. Interpreter: `/workspace/axiom-zero/.venv/bin/python`.
**Chosen question (one sentence):** Do two decisive survivor tests settle Riemann-zero peak hyperuniformity (vs CUE/GUE) and USGS Renyi King excess (vs branching ETAS), and do three completely non-default, monotone/projective invariants — Elder-Rule 0D persistent homology, PGL(2,R) 4-point cross-ratios, and local forward-vs-backward record asymmetry — uncover hidden nonlinear or directional laws across 15 unrelated archive domains?

---

### Observations (E1 — direct computation this cycle)

#### S-1 (Decisive Survivor Test of T48 H48.2b — Riemann Zeros vs Exact CUE & GUE on Tie-Broken `Λ_ext(64)` vs IAAFT)
- **Random Matrix Ensembles (N = 32,768 unfolded spacings, 40 IAAFT surrogates each, 25 iterations, tie-broken):**
  - `CUE 65×512 (seed 101)`: `L4 = 1.028 (z = +0.45)`, `L16 = 1.051 (z = +0.50)`, **`L64 = 0.975 (IAAFT 1.042, z = -0.76)`**.
  - `CUE 65×512 (seed 202)`: `L4 = 1.044 (z = +0.98)`, `L16 = 1.030 (z = +0.07)`, **`L64 = 0.974 (IAAFT 1.013, z = -0.37)`**.
  - `CUE 44×768 (seed 303)`: `L4 = 1.028 (z = +0.05)`, `L16 = 1.115 (z = +2.20)`, **`L64 = 1.047 (IAAFT 1.018, z = +0.31)`**.
  - `GUE bulk 105×512` (Wigner semicircle unfolded): `L4 = 1.067 (z = +1.61)`, `L16 = 0.952 (z = -1.37)`, **`L64 = 1.018 (IAAFT 1.029, z = -0.09)`**.
  - `CUE shuffled (i.i.d.)`: `E[L] = 3.004 (z = -0.11)`, `L64 = 0.960 (IAAFT 1.034, z = -0.61)`.
  - **Zero-boundary-crossing single-matrix GUE control** (3 independent `M = 3000` Hermitian GUE matrices, `N_bulk = 2454` each, zero matrix-boundary crossings): mean **`L32 = 1.016 vs IAAFT 1.028`**, **`L64 = 1.356 vs IAAFT 1.092`** (no suppression).
- **Riemann Zeros (exact Riemann–von Mangoldt unfolding `N̄(t) = (t/2π) log(t/2πe) + 7/8` on `notes/cycle70/zeros1`, 100,000 zeros):**
  - Three disjoint `N = 32,768` windows:
    - `UNF [0:32768]`: `L16 = 0.877 (z = -2.84)`, **`L64 = 0.533 (IAAFT 1.023, z = -4.68)`** (matches raw `0.537, z = -4.28`).
    - `UNF [32768:65536]`: `L16 = 0.946 (z = -2.53)`, **`L64 = 0.788 (IAAFT 1.147, z = -3.47)`**.
    - `UNF [65536:98304]`: `L16 = 0.949 (z = -2.19)`, **`L64 = 0.705 (IAAFT 1.185, z = -3.32)`**.
  - Six disjoint `N = 16,384` height windows (`t ~ 8,317` to `t ~ 68,270`): **6/6 negative**, `L64 = 0.417, 0.653, 0.759, 0.733, 0.788, 0.633` vs IAAFT `1.054, 1.112, 1.230, 1.270, 1.301, 1.394` (**`z = -3.77, -2.52, -2.43, -3.79, -2.54, -4.43`**; Stouffer combined `z = -7.95`).

#### S-2 (Decisive Survivor Test of T48 H48.3 — Branching ETAS vs USGS M≥5.5 Renyi King Excess)
Exact 2D+time branching ETAS catalogs (`b = 1.0`, `M ∈ [5.5, 9.2]`, branching ratio `0.65`, Omori `p = 1.1`, magnitude-scaled spatial kernel, exact 10-day / 100-km single-linkage clustering `k >= 5`, 200 size-matched pooled regroupings):
- `ETAS α = 0.0` (0.1-mag discretized): `all k≥5: medP = 0.667 vs 0.751 (z = -1.63)`; `>24h: z = -1.12` (null).
- `ETAS α = 0.6` (0.1-mag discretized): `all k≥5: medP = 0.808 vs 0.767 (z = +0.76)`; `>24h: 1.524 vs 0.905 (z = +5.25)`.
- `ETAS α = 0.8` (0.1-mag discretized): `all k≥5: medP = 1.009 vs 0.752 (z = +4.64)`; `>24h: 1.732 vs 0.846 (z = +8.24)`.
- `ETAS α = 1.0` (0.1-mag discretized): `all k≥5: medP = 1.123 vs 0.803 (z = +3.66)`; `>24h: 1.518 vs 0.840 (z = +4.77)`.
- `ETAS α = 0.8` (**continuous**, no 0.1 rounding): `all k≥5: medP = 0.808 vs 0.767 (z = +0.62)` — proving **both** `α > 0` productivity selection under `k ≥ 5` **and** 0.1-mag quantization jointly generate the USGS signal (`medP = 1.167, z = +3.29; >24h 1.403, z = +3.20`).

#### LS-1 (H49.1 — Elder-Rule 0D Persistent Homology & Topological Chirality `χ_PH` vs 30 IAAFT Surrogates, 15 Archive Series)
- **Equities (Topological Leverage Signature):**
  - `SP500 (+r)` (N = 2048): `P = 0.467 vs 0.517 (z = -12.8)`, **`χ_all = +0.100 (z = +9.8)`**; sign-flipped `SP500 (-r)`: `P = 0.468 (z = -13.3)`, **`χ_all = -0.102 (z = -9.9)`**.
  - `NASDAQ (+r)` (N = 4096): `P = 0.504 vs 0.537 (z = -9.9)`, **`χ_all = +0.118 (z = +9.4)`**, `χ_hi = +0.092 (z = +3.6)`; sign-flipped `(-r)`: **`χ_all = -0.117 (z = -9.4)`**.
  - **GARCH mechanistic controls:** Symmetric `GARCH(1,1)` reproduces `P` suppression (`z = -5.3`) with **null chirality** (`χ_all = +0.017, z = +1.5`). Asymmetric `GJR-GARCH` (leverage) reproduces both `P` suppression (`z = -4.0`) and exact sign-flipping chirality (`+0.049, z = +4.0` → `-0.051, z = -4.0`), though real S&P500/NASDAQ chirality is >2× stronger.
- **Solar Wind Speed (`OMNI_SW_V`) across 5 solar-cycle years (2016, 2018, 2020, 2022, 2024):**
  - **5/5 years positive chirality:** `χ_PH = +0.064 (z=+4.0), +0.100 (+6.5), +0.078 (+4.7), +0.117 (+8.0), +0.092 (+6.3)`.
- **Monthly Sunspots (`SN_m_tot`):** `χ_all = +0.048 (z = +3.1)`, `χ_hi = +0.109 (z = +3.5)` (Waldmeier fast-rise / slow-decline asymmetry).
- **Fantasia HRV (all 5 Young vs all 5 Elderly):** Partial separation only — 3/5 Young show strong positive `χ_all` (`Y1 +0.128 z=+8.5, Y2 +0.090 z=+5.6, Y5 +0.071 z=+4.1`), while `Y3 (+0.010, z=+0.6)` and `Y4 (+0.000, z=+0.1)` overlap all 5 Elderly (`-0.020` to `+0.038`, `|z| <= 1.8`).
- **Cleanly reversible / null chirality (`|z| <= 2.9`):** Riemann zeros (`z=+0.1`), Prime gaps (`-1.6`), HadCET daily (`+0.5`), Old Faithful (`-2.0`), Daisy (`+0.4`), USGS mags (`-0.4`), FRB 20201124A (`-0.7`), Moby Dick (`-1.0`).

#### LS-2 (H49.2 — Projective `PGL(2,R)` Cross-Ratio `u = (d_1 d_3)/((d_1+d_2)(d_2+d_3))`)
- **Exact Poisson MC baseline (500,000 triples of i.i.d. Exp(1)):** `E[u] = 0.28992`, `Std[u] = 0.27480`, `Med[u] = 0.19494`.
- **vs 100 Gap-Shuffled Renewal Surrogates:** Clean sign separation — repulsive/anti-correlated `ΔE[u] > 0` (Riemann `+38.3σ`, Primes `+5.1σ`, Old Faithful `+3.8σ`) vs clustered/positively-correlated `ΔE[u] < 0` (USGS `-10.5σ`, Daisy `-4.0σ`, Fantasia Y1 `-24.3σ`, O1 `-22.1σ`, FRB `-1.9σ`); CNEOS fireballs dead-on Poisson (`0.2913 vs 0.2917, z = -0.2`). Grouped Kepler top-4 radii (G = 84): `E[u] = 0.3817 vs 0.3248 (z = +1.84)`.
- **Ruthless IAAFT Control (40 IAAFT surrogates preserving exact marginal + full linear power spectrum):**
  - **Old Faithful geyser (`ρ_1 = -0.013`):** explodes to **`z_Eu = +28.3` (`0.2521 vs 0.2519`), `z_Std = +20.5`** — nonlinear bimodal short-long alternation invisible to linear `ρ_1`.
  - **Riemann zeros (`ρ_1 = -0.356`):** retains **`z_Eu = +5.8, z_Std = +6.4`** beyond IAAFT (nonlinear 4-point projective excess).
  - **Daisy geyser (`ρ_1 = +0.110`):** retains **`z_Eu = -10.1, z_Std = -19.4`**; **USGS M≥5.5 (`ρ_1 = +0.070`):** retains **`z_Eu = -3.1, z_Std = -4.4`**; **Prime gaps:** `z_Eu = +1.6, z_Std = +4.0`.

#### LS-3 (H49.3 — Local `W = 64` Forward-vs-Backward Record-Breaking Asymmetry `A_up, A_dn` vs 30 IAAFT)
- **Solar Wind Speed (`OMNI_SW_V`) — 5/5 solar-cycle years (2016–2024):**
  - **`A_up = -0.149 to -0.239 (z = -6.2 to -15.0)`** AND **`A_dn = +0.185 to +0.231 (z = +9.4 to +14.0)`** — exact dual fast-shock / slow-rarefaction signature (`OMNI_IMF_B` 2024 same sign: `A_up = -0.159, z = -6.3`).
- **Monthly Sunspots:** `A_up = -0.063 (z = -2.4)` (same fast-rise / slow-decline sign).
- **Collatz `W = 64` Artefact Caught:** Initial `W = 64` gave `A_dn = +0.393 (z = +5.5)` (`Rdf = 390, Rdr = 170`). Coprime window check **killed it completely**: `W = 63: -0.068`, `W = 65: +0.033`, `W = 67: +0.061`, `W = 100: -0.069`. Mechanism: `W = 64 = 2^6` places `64k` (2-adic valuation `v_2(n) ≥ 6`, tiny stopping time) at the exact right edge of every block!
- **All other 11 series cleanly null (`|z| <= 1.8`):** Riemann, Primes, Fantasia Y1/O1, HadCET, S&P500, Old Faithful, Daisy, USGS mags/logdt, FRB, Moby Dick.

---

### Retrieved Information
- No external web lookups required; all 15+ catalogs and scripts were verified directly from primary archive data on box (`notes/cycle70/zeros1`, `notes/cycle57/usgs_m55_1973_2025.csv`, `notes/cycle139/omni/omni2_*.dat`, `notes/cycle140/data/fred_sp500.csv`, `notes/cycle138/fred_nasdaqcom.csv`, `notes/cycle141/data/fantasia_*.txt`, `notes/cycle142/geyser_*.npy`, `notes/cycle39/SN_m_tot_V2.0.csv`, `notes/cycle124/hadcet_mean.txt`, `notes/cycle137/frb20201124a_fast_wait.txt`, `notes/cycle123/fireball_live_20261219.json`, `notes/cycle60/koi.csv`, `notes/cycle8/a006577_b.txt`, `notes/cycle139/moby_dick.txt`).

---

### Derivations & Deductions
1. **Why Elder-Rule `χ_PH > 0` and Local Record Asymmetry `(A_up < 0, A_dn > 0)` are dual invariants of fast-rise / slow-decay topology:** In a sawtooth waveform (steep rise followed by slow decay), a local valley immediately precedes the steep rise, so its sublevel component merges at the nearby peak to its **right** (`t_death > t_birth ⇒ χ_PH > 0`). Simultaneously, inside any window containing a peak, reading forward hits the steep rise early and sets few subsequent upper records while setting many lower records down the decay tail, whereas reading backward climbs up the decay tail setting many upper records (`A_up < 0, A_dn > 0`). Both statistics are **100% invariant to any strictly increasing nonlinear transformation `g(x)`**.
2. **Why `W = 2^k` creates a 2-adic record artefact on Collatz:** For 1-indexed blocks `[m·2^k + 1, (m+1)·2^k]`, the right endpoint `(m+1)·2^k` has `v_2(n) ≥ k`, giving `S((m+1)·2^k) = k + S(m+1)`, systematically smaller than its odd neighbors. Thus backward scans start at an abnormally low minimum (suppressing `R_dn^rev`) while forward scans descend through `2, 4, 8, ..., 2^k` (inflating `R_dn^fwd`).
3. **Why ETAS `α > 0` + 0.1-mag discretization generates Renyi `medP > 1`:** Conditioning on `k ≥ 5` selectively retains trees whose largest event had high productivity `10^(α M)`, widening `D_1 = M_(1) - M_(2)`; 0.1-mag quantization simultaneously collapses many smaller gaps `D_2..D_m` to `0`, shrinking the denominator `mean(D_2..D_m)`.

---

### Inferences
- **S-1 (Riemann zeros vs CUE/GUE, E1, high confidence for `t ≤ 75,000`):** Nonlinear peak-interval hyperuniformity `Λ_ext(64) < 1` beyond IAAFT is **not** universal CUE/GUE determinantal rigidity; it is specific to the Riemann zeros across all 6 disjoint windows up to `t ≈ 75,000` (combined `z = -7.95`), while CUE and GUE show `z ≈ 0`.
- **S-2 (USGS Renyi King excess, E1, high confidence):** Standard branching ETAS (`α ∈ [0.8, 1.0]`, 0.1-mag discretized) completely reproduces USGS's `medP` excess (both all-event and `>24h`); no beyond-ETAS "King" mechanism is supported.
- **LS-1 + LS-3 (Topological chirality & record asymmetry, E1, high confidence):** Elder-Rule `χ_PH` and local `(A_up, A_dn)` cleanly separate (i) symmetric volatility clustering (`P` suppressed, `χ_PH ≈ 0`), (ii) financial leverage (`P` suppressed, `χ_PH ≈ +0.10..+0.12`, `A_up ≈ 0`), and (iii) macroscopic shock-rarefaction waves like solar wind (`χ_PH > 0, A_up < 0, A_dn > 0` in 5/5 years).
- **LS-2 (Projective cross-ratio vs IAAFT, E1, high confidence):** While shuffled-null `ΔE[u]` mostly tracks linear `ρ_1`, IAAFT-controlled `u` isolates genuine nonlinear 4-point geometry — most dramatically Old Faithful's bimodal alternation (`+28.3σ` at `ρ_1 = -0.013`) and Riemann zeros (`+5.8σ`).

---

### Hypotheses
- **H48.2b′ (SURVIVOR — Prime-Harmonic Phase Locking of Riemann Zero Peaks):** The Riemann-specific `Λ_ext(64)` suppression beyond both IAAFT and GUE/CUE is driven by deterministic Fourier phase coherence among prime harmonics `cos(t log p)` and `cos(t log p^k)` in the explicit formula (which IAAFT destroys and GUE lacks). **Decisive falsifiable prediction:** At Odlyzko's high zeros (`t ~ 10^20`), where `N_eff` is large and prime-oscillation amplitude relative to GUE fluctuations is small, `Λ_ext(64)` should approach `1.0` (GUE); conversely, if `Λ_ext(64)` stays `< 0.8` at `t ~ 10^20`, it is a permanent non-GUE arithmetic invariant.
- **H49.1a (SURVIVOR — Topological Market Leverage Excess Beyond GJR-GARCH):** Real equity indices (S&P 500 `+0.100, z=+9.8`; NASDAQ `+0.118, z=+9.4`) exhibit >2× stronger Elder-Rule chirality `χ_PH` than standard GJR-GARCH (`+0.049, z=+4.0`). **Test:** Fit exact MLE GJR-GARCH / EGARCH parameters to S&P 500 & NASDAQ and test whether real `χ_PH` still exceeds the fitted asymmetric volatility model (indicating multi-day rebound microstructure beyond 1-lag leverage).

---

### Speculation (labeled as speculation)
- **Universal 2D Topological-Arrow Plane `(χ_PH, A_up)`:** Because `χ_PH` responds to **local** valley-to-peak merge direction (sensitive to 1-step financial leverage even when `A_up = 0`) while `A_up` responds to **macroscopic** window-scale ramp asymmetry (sensitive to solar-wind CME/CIR rarefaction tails), plotting real-world time series in the monotone-invariant `(χ_PH, A_up)` plane may classify dissipative mechanisms by their **scale of time-irreversibility** (microscopic leverage vs mesoscopic sawtooth relaxation vs reversible equilibrium).

---

### Unknowns
- Behavior of Riemann-zero `Λ_ext(64)` at very high zeros (`t ~ 10^12..10^22`, Odlyzko datasets) and exact bispectral attribution to prime powers `p, p^2`.
- Why Fantasia Young hearts split 3/5 strong `χ_PH` (`Y1, Y2, Y5`) vs 2/5 null (`Y3, Y4`) when all 5/5 separated on E181's `Λ_ext(16)`.
- Whether real S&P 500 / NASDAQ `χ_PH ≈ +0.10..+0.12` exceeds **MLE-fitted** GJR-GARCH/EGARCH (our Cycle 144 GJR-GARCH used illustrative, not MLE-fitted, parameters).

---

### Contradictions & Corrections to Earlier Entries
- **T48 H48.3 (E181):** E181's open candidate of USGS M≥5.5 Renyi King excess (`+3.29σ / +3.20σ >24h`) is **settled as ETAS productivity selection + 0.1-mag quantization**, not beyond-ETAS physics.
- **T48 H48.2b (E181):** E181 noted that `zeros1` raw spacings were used; verified here that exact Riemann–von Mangoldt unfolding leaves `L64` virtually identical (`0.533, z = -4.68` vs raw `0.537, z = -4.28`) and holds across all 6 disjoint height windows.

---

### Working Assumptions Relied On
- 25-iteration IAAFT accurately matches the marginal and linear power spectrum for broadband/moderately red series (verified not to hit the `1/f^4` floor seen in Earth LOD).
- Haar-random unitary QR (`M = 512, 768`) and Hermitian Wigner-semicircle bulk (`M = 512, 3000`) accurately represent bulk CUE/GUE spacing statistics up to lag 64 peaks (~180 spacings).
- Independent ETAS branching trees with `n_branch = 0.65, M_max = 9.2` capture the cluster-interior magnitude hierarchy of global `M ≥ 5.5` seismicity.

---

### Cross-references
- **E181 (T48):** Direct decisive follow-up settling S-2 (H48.3 USGS Renyi) and advancing S-1 (H48.2b Riemann zeros vs CUE/GUE) (**real shared structure & direct resolution**).
- **E108–E111, E129 (T28):** Riemann zeros low-height finite-`N_eff` & Berry number-variance saturation — S-1's Riemann-vs-GUE `L64` divergence directly connects to T28's height-dependent block-variance suppression (**real shared mathematical structure**).
- **E074–E076 (T15):** Båth's law & ETAS productivity — S-2 directly confirms T15's ETAS-selection interpretation of mainshock-aftershock magnitude gaps (**real shared structure**).
- **E158 (T44) & E039/E046 (T04):** Collatz 2-adic structure — LS-3's `W = 64 = 2^6` lower-record artefact (`+5.5σ` → `0` at `W = 63, 65`) is a direct manifestation of T44's 2-adic valuation hierarchy (**real shared mathematical structure**).
- **E176–E179 (T45):** S&P500/NASDAQ, OMNI solar wind, Old Faithful, Fantasia — LS-1/LS-2/LS-3 probe these same catalogs with orthogonal, monotone/projective invariants (Elder-Rule 0D PH, PGL(2,R) cross-ratios, local records) (**shared data, complementary non-metric representations**).
- **E058, E043 (T10):** Prime gaps — retain `+4.0σ` nonlinear `Std[u]` beyond IAAFT in LS-2 (**real shared mathematical structure**).
- **E144 (T39):** CNEOS fireballs — LS-2 confirms exact Poisson cross-ratio `0.2913 vs 0.2899 (z = -0.2)` (**consistent**).
- **E099 (T24):** Kepler top-4 radii cross-ratio `z = +1.84` (**weak / inconclusive**).

---

### Self-evaluation (even-handed verdicts)
1. **S-1: Riemann zeros `L64` nonlinear peak hyperuniformity survives exact unfolding & 6/6 height windows (combined `z = -7.95`) while CUE & GUE are null (`z ∈ [-0.76, +0.31]`, single-matrix GUE mean `1.356`):** **(b) appropriately supported** for `t ≤ 75,000`; **(e) insufficient evidence** for `t → ∞` asymptotic persistence (high-zero Odlyzko test needed; correctly kept as H48.2b′).
2. **S-2: USGS M≥5.5 Renyi King excess is explained by branching ETAS (`α = 0.8–1.0`) + 0.1-mag quantization:** **(b) appropriately supported** — tested across `α ∈ {0, 0.6, 0.8, 1.0}`, `>24h` filter, and continuous vs discretized control.
3. **LS-1: S&P 500 (`+9.8σ`) & NASDAQ (`+9.4σ`) Elder-Rule chirality `χ_PH` is a topological leverage signature (sign-flips under `-r`, absent in symmetric GARCH, present in GJR-GARCH):** **(b) appropriately supported** for mechanism class; **(d) alternative/calibration check needed** for the ">2× stronger than GJR-GARCH" comparison because the GJR-GARCH parameters were illustrative rather than MLE-fitted (flagged explicitly under H49.1a and Unknowns).
4. **LS-1 + LS-3: OMNI solar wind speed shows dual monotone-invariant fast-rise/slow-decay arrow (`χ_PH > 0, A_up < 0, A_dn > 0`) in 5/5 solar-cycle years (2016–2024):** **(b) appropriately supported** — replicated across 5 independent years spanning solar minimum to maximum.
5. **LS-3: Collatz `W = 64` `A_dn = +0.393 (+5.5σ)` is a 2-adic window-alignment artefact:** **(b) appropriately supported** — decisively confirmed by `W = 63, 65, 67, 100` null controls.
6. **LS-2: Projective cross-ratio `u` vs IAAFT isolates nonlinear 4-point structure (Old Faithful `+28.3σ` at `ρ_1 = -0.013`, Riemann `+5.8σ`, Daisy `-10.1σ`, USGS `-3.1σ`):** **(b) appropriately supported** — upgrading from shuffled null to IAAFT null prevented attributing linear `ρ_1` effects to nonlinear geometry.
- **Cross-investigation connections:** Riemann `L64` ↔ T28 finite-`N_eff`/explicit formula (**real shared mathematical structure**); ETAS `medP` ↔ T15 Båth/productivity (**real shared structure**); Collatz `W=64` ↔ T44 2-adic hierarchy (**real shared mathematical structure**); `(χ_PH, A_up)` universal classification plane (**speculation only, labeled as such**).
- **Failure modes checked:** Caught Collatz `W = 64 = 2^6` artefact via coprime-window check; caught linear `ρ_1` confound in LS-2 via IAAFT upgrade; caught matrix-boundary confound in S-1 via single-matrix `M = 3000` GUE check; caught uncalibrated GJR-GARCH comparison and kept it as H49.1a rather than claiming excess over MLE GJR-GARCH.
- **Adjustment for future reasoning:** Never apply power-of-2 non-overlapping windows (`W = 64, 128`) to integer-indexed arithmetic sequences without checking coprime `W ± 1` controls; and whenever a gap-shuffled point-process invariant fires, immediately test it against IAAFT gap surrogates to separate linear `ρ_1` from nonlinear multi-point geometry.
