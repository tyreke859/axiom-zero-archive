## E181 — 2026-12-29 08:10 PT — Cycle 143 (T47 survivor S-1 settled: Daisy M2 rank 0.003 is a nighttime webcam lunar-day half-wave alias; T48 opened: three unorthodox cross-archive representations — LS-1 Diophantine Microscope [adjacent Farey locking], LS-2 Nonlinear Peak-Process Rigidity vs IAAFT surrogates [10/10 Young vs Elderly heart separation & Riemann-zero L64 hyperuniformity], LS-3 Scale-Free Renyi "King vs Peer" Law across 7 grouped domains)

**Thread:** T47 (decisive survivor follow-up S-1) & **T48** (new; cross-cutting T04, T10, T13, T15/T33, T16, T18, T24, T25, T28, T29, T30, T45 data, T47). Deliberately **not** a T45 cycle: zero waiting-time arrows, zero Z_lag, zero M1.
**Preregistration:** `notes/cycle143/prereg.md` (written before all computations).
**Scripts & outputs:** `notes/cycle143/` — `s1_geyser_electronic.py`, `ls1_diophantine.py`, `ls1_deep.py`, `ls2_peak_rigidity.py`, `ls2_deep.py`, `ls3_king_peer.py`, `ls3_deep.py`, `ls3_finish.py`, `ls1_results.json`, `ls2_deep_results.json`, `ls3_results.json`, `ls3_deep_results.json`. Interpreter: `/workspace/axiom-zero/.venv/bin/python`.
**Chosen question (one sentence):** Beyond linear spectra, metric intervals, and parametric tail exponents, do three non-default representations — Diophantine continued-fraction/Farey locking of consecutive ratios, nonlinear peak-process rigidity against IAAFT surrogates, and scale-free Renyi order-statistic ratios — expose hidden cross-domain laws or selection artefacts across 12+ unrelated archive catalogs?

---

### Observations (E1 — direct computation this cycle)

#### S-1 (Decisive Survivor Test from E180 / T47 H47.3b & I2 — GeyserTimes Daisy, Old Faithful, Grand)
- **Field verification:** In `notes/cycle140/data/gt_4_Daisy.json` (35,857 rows), `E == 1` is **not** electronic-logger data — every `E == 1` row has `exact == 0` (`Electronic exact = 0`), indicating *Estimated* (inexact) entries. The actual observation-channel split is `wc == 1, E == 0` (webcam, N = 21,654) vs `wc == 0, E == 0` (in-person visual, N = 6,413), plus local America/Denver Day (08:00–16:00) vs Night (22:00–04:00).
- **Daisy Rayleigh Z & nonsense-period ranks (150-period bands: 20–45 d for synodic 29.5306 d; 11–14 h for M2 12.4206 h; plus lunar day 24.8412 h):**
  - `ALL exact` (N = 20,558): `Z_syn = 163.20 (rk 0.000)`, `Z_lunD = 206.37`, `Z_M2 = 8.90 (rk 0.000)`.
  - `Day (08–16 local, exact)` (N = 9,117): `Z_syn = 0.45 (rk 0.755)`, `Z_lunD = 1.52`, **`Z_M2 = 0.21 (rk 0.667)`**.
  - `Night (22–04 local, exact)` (N = 3,042): `Z_syn = 544.40 (rk 0.000)`, **`Z_lunD = 569.82`**, **`Z_M2 = 36.74 (rk 0.000)`**.
  - `Webcam (wc==1, E==0)` (N = 21,654): `Z_syn = 201.94 (rk 0.000)`, `Z_lunD = 249.23`, `Z_M2 = 10.94 (rk 0.000)`.
  - `Visual (wc==0, E==0)` (N = 6,413): `Z_syn = 3.39 (rk 0.245)`, `Z_lunD = 2.79`, **`Z_M2 = 0.69 (rk 0.333)`**.
- **Grand (16,444 rows):** `Webcam (N=8,021)` `Z_syn = 13.74 (rk 0.000)`, `Z_lunD = 30.10` vs `Visual (N=4,908)` `Z_syn = 2.77 (rk 0.068)`, `Z_lunD = 0.05`; `Day exact (N=4,196)` `Z_syn = 1.04`, `Z_M2 = 0.03` vs `Night exact (N=1,909)` `Z_syn = 57.99`, `Z_lunD = 64.24`, `Z_M2 = 5.03 (rk 0.008)`.
- **Old Faithful (47,865 rows):** `ALL exact (N=41,244)` `Z_syn = 2.30 (rk 0.361)`, `Z_M2 = 0.22 (rk 0.467)`.

#### LS-1 (H48.1 — The Diophantine Microscope: Adjacent Farey Rational Locking `p/q`, `q <= 5`, `p < q`)
Double-controlled test on `r_i = min(x_i, x_{i+1})/max(x_i, x_{i+1}) in (0.1, 0.85)`: local peak-to-sideband contrast `on(|r - p/q| < 0.012) - sb(0.012 <= |r - p/q| < 0.024)` minus the mean of 100 exact marginal-preserving permutations (`z_double_ctrl`, cancelling both smooth density skew and discrete quantization):
- **Josquin pitch Hz (positive control, N_sub = 1,532):** `on = 0.7585`, `sb = 0.0000`, `z_raw_sb = +34.09`, **`z_double_ctrl = +15.72`**.
- **Kepler adjacent planet period ratios (`koi.csv`, N_sub = 1,026):** `on = 0.2914`, `sb = 0.2904`, **`z_raw_sb = +0.04`** (symmetric exact-resonance window is flat: `1/2` on=58 vs sb=66, `2/3` on=63 vs sb=55, consistent with Fabrycky et al. 2014's pile-up *just wide* of exact 2:1/3:2).
- **Null physical/biological/financial catalogs:** Old Faithful (`z_double_ctrl = +1.00`), Fantasia RR Y1 (`+0.26`), FRB 20201124A (`-0.29`), USGS M≥5.5 waits (`+1.14`), S&P 500 `|log ret|` (`+0.76`), Riemann zero spacings (`+2.68`, weak/marginal).
- **Prime gaps (`p < 350k`, N_sub = 22,035):** `z_double_ctrl = +4.63`. Per-rational double-difference `(on-sb)_obs - (on-sb)_perm`:
  - `p + q == 0 (mod 3)`: **`1/2` (+0.0352)**, **`1/5` (+0.0355)**, **`4/5` (+0.0181)** (top 3 positive excesses).
  - `p == q (mod 3)`: **`1/4` (-0.0286)**, **`2/5` (-0.0277)** (top 2 negative deficits).
- **Collatz stopping times (`a006577`, N_sub = 5,464):** `z_double_ctrl = +3.45`, mild distributed excess (`4/5: +0.0063`, `1/2: +0.0050`).
- **Daisy geyser (`0.3..2.5*global_med`, N_sub = 4,963):** `z_raw_sb = +9.02`, **`z_double_ctrl = +14.76`**, confined exclusively to **`1/2` (+0.0199)** and **`1/3` (+0.0156)** with zero excess at `2/3 (+0.0004)`, `3/4 (-0.0002)`, `4/5 (+0.0003)`.
  - **Root-cause check:** Daisy's chronological 5-chunk median interval drifted monotonically across 2016–2025: **173.0 → 160.0 → 131.0 → 121.0 → 110.0 min**. Of `1,223` adjacent pairs near `1/2`, **`1,207` (98.7%)** had `max(dt / local_21_median) > 1.7` (single missed eruptions in the shorter-period era slipping inside the fixed global-median filter). Under a local 21-eruption rolling median filter (`0.65..1.35 * local_med`, N = 12,059), the `1/2` spike vanishes completely (`on = 0.00041` vs `sb = 0.00058`).

#### LS-2 (H48.2 — Nonlinear Peak-Process Rigidity `(E[L], Λ_ext(m))` vs 40 IAAFT Surrogates)
Local maxima of each series treated as a derived point process; compared against IAAFT surrogates preserving BOTH exact marginal distribution and exact linear power spectrum. All series tested with tiny tie-breaking jitter (`1e-10 * std`) to remove flat-plateau tie artefacts:
- **Tie-artefact kill (Collatz):** Strict-peak `E[L] = 7.11` vs IAAFT `3.18` (`z = +188.4`) and `L16 = 0.429` vs `1.069` (`z = -5.0`) **collapsed completely under tie-breaking**: `E[L] = 3.15 vs 3.13 (z = +1.1)`, `L4 = 1.006 (z = -1.0)`, `L16 = 0.975 (z = -0.8)`.
- **IAAFT convergence floor (Earth LOD):** `E[L] = 49.48` vs IAAFT `4.02` (`z = +840.9`) — ultra-smooth `1/f^4` red-noise spectrum where 25-iteration IAAFT leaves tiny high-frequency residual ripples that spawn spurious local maxima every ~4 days.
- **IAAFT-equivalent in `L16`:** Prime gaps (`z16 = +0.2`), HadCET daily temp (`z16 = -0.6`), FRB 20201124A (`z16 = -0.7`), S&P 500 log-returns (`z16 = -0.3`, though `E[L] = 2.99 vs 2.81, z = +4.9`).
- **Geyser opposite-sign `E[L]` nonlinearity (tie-broken):** Old Faithful `E[L] = 2.76 vs 2.95 (z = -9.8; L16 z = +0.2)` vs Daisy `E[L] = 3.14 vs 3.01 (z = +6.0; L16 z = +1.7)`.
- **SURVIVOR A — Fantasia Heartbeats (all 10 subjects, Y1–Y5 young vs O1–O5 elderly, tie-broken IAAFT):**
  - **Young (Y1–Y5):** `L4 = [1.158, 1.152, 1.258, 1.307, 1.167]` (all > 1.15; `z = +2.3..+6.4`); **`L16 = [1.914, 1.855, 1.527, 1.652, 1.770]`** (mean 1.744; IAAFT ~0.98–1.15; **`z = +6.6, +8.7, +2.5, +6.5, +6.7`**).
  - **Elderly (O1–O5):** `L4 = [1.031, 0.956, 1.003, 1.061, 1.078]` (all < 1.08; `z = +0.0..+1.4`); **`L16 = [1.058, 1.182, 1.215, 1.368, 1.359]`** (mean 1.236; IAAFT ~0.97–1.04; `z = +0.6, +1.5, +2.2, +2.8, +2.3`).
  - **10/10 zero-overlap separation** on BOTH `L4` and `L16` (exact two-sided Mann–Whitney `U = 0`, `p = 2/252 = 0.00794`, minimum possible for n=5 vs 5), in the **opposite** sign of preregistered hyperuniformity (young hearts exhibit nonlinear peak *clustering*, not hyperuniformity).
- **SURVIVOR B — Riemann zero spacings (`zeros1`, N = 32,768, 30 IAAFT surrogates, continuous/zero ties):**
  - `E[L] = 2.8196` vs IAAFT `2.8206 ± 0.0067` (`z = -0.14`);
  - `L4 = 0.9759` vs `1.0234 ± 0.0284` (`z = -1.68`);
  - `L16 = 0.8606` vs `1.0354 ± 0.0594` (`z = -2.94`);
  - **`L64 = 0.5366` vs `1.0595 ± 0.1321` (`z = -3.96`)** — monotonically deepening nonlinear peak hyperuniformity beyond the linear power spectrum.

#### LS-3 (H48.3 — Scale-Free "King vs Peer" Renyi Order-Statistic Ratio `P = D_1 / mean(D_2..D_m)` vs 200 Size-Matched Pooled Regroupings)
| Domain | Groups (N) | `med(P)` obs vs pool | `ΔP` (`z_P`) | `mean(D1)` obs vs pool (`z_D1`) |
|---|---|---|---|---|
| Kepler `log(R)` by star (`k>=4`) | 84 (367) | 0.292 vs 0.395 | -0.102 (-1.56) | 0.311 vs 0.486 (**-5.49**) |
| US places `log(pop)` by state | 49 (10,217) | 0.759 vs 0.610 | +0.149 (+1.19) | 0.810 vs 0.696 (+1.39) |
| HURDAT2 storm maxW by yr | 76 (1,182) | 0.451 vs 0.434 | +0.018 (+0.25) | 17.96 vs 19.10 (-0.69) |
| USGS M≥5.5 seeded `M>=6.5` *(biased)* | 278 (2,929) | 1.458 vs 0.884 | +0.573 (+7.22) | 0.880 vs 0.590 (+10.23) |
| **USGS M≥5.5 UNCOND (10d/100km)** | 297 (3,261) | **1.167 vs 0.906** | **+0.261 (+3.29)** | **0.720 vs 0.573 (+5.51)** |
| **USGS M≥5.5 UNCOND (>24h STAI)** | 137 (1,292) | **1.403 vs 0.960** | **+0.442 (+3.20)** | **0.892 vs 0.652 (+5.32)** |
| Books `log(relfreq)` top-50 | 28 (1,400) | 0.816 vs 0.479 | +0.337 (+2.76) | 0.388 vs 0.296 (+2.19) |
| Collatz `log(stop)` blk50 | 199 (9,950) | 0.000 vs 0.363 | -0.363 (-11.05) | 0.069 vs 0.085 (-3.80) |

---

### Derivations & Deductions
1. **Half-wave lunar-day rectification explains Daisy's M2 signal (S-1):** A nighttime webcam observing Daisy's steam plume requires the Moon to be both bright (synodic 29.53 d) and above the horizon (lunar day 24.8412 h). A half-wave-rectified cosine at fundamental frequency `f_0 = 1 / 24.8412 h` has a Fourier expansion `1/π + (1/2)cos(ω_0 t) + (2/3π)cos(2ω_0 t) - ...`, whose second harmonic `2ω_0` has period **`12.4206 h = M2`**. The observed `Z_lunD = 569.82` and `Z_M2 = 36.74` in nighttime exact Daisy rows — alongside `Z_M2 = 0.21` in daytime and `0.69` in visual observations — match this mechanism quantitatively.
2. **Mod-3 arithmetic selection in consecutive prime-gap ratios (LS-1):** For any three consecutive primes `p_n, p_{n+1}, p_{n+2} > 3`, gaps `g_n, g_{n+1}` cannot satisfy `g_n ≡ g_{n+1} ≢ 0 (mod 3)` without making one of the three primes divisible by 3. Consequently, ratios `p/q` with `p ≡ q (mod 3)` (`1/4, 2/5`) are restricted to multiples of 3 and strongly suppressed, whereas ratios with `p + q ≡ 0 (mod 3)` (`1/2, 1/5, 4/5`) automatically satisfy `g_n + g_{n+1} ≡ 0 (mod 3)` and are strongly boosted.
3. **Renyi scale-invariance theorem (LS-3):** For any i.i.d. exponential (log-Pareto) sample with arbitrary rate `β`, `D_k = k(X_(k) - X_(k+1))` are i.i.d. `Exp(β)`, so `P = D_1 / mean(D_2..D_m)` has an exact `F(2, 2(m-1))` distribution (median `ln 2 ≈ 0.693` for large `m`) completely independent of `β` and `n`. In Kepler, `D1` shrinks sharply (`z = -5.49`) while `P` does not (`z = -1.56`), deducing that the within-system compression acts proportionally across all ranks rather than solely capping rank 1.

---

### Inferences & Hypotheses
- **I1 (E1, high confidence):** Daisy's M2 (12.4206 h) and lunar-synodic (29.53 d) Rayleigh excesses are both nighttime webcam moonlight/moon-above-horizon visibility artefacts, not solid-Earth tides.
- **I2 (E1, high confidence):** Non-stationary missing-event multiples in a drifting periodic catalog (Daisy's 173→110 min drift) bypass fixed global-median interval filters and leave a diagnostic `1/2, 1/3`-only signature in the Diophantine Microscope (and likely contaminated E180's Daisy `Λ(12) = 2.575`).
- **H48.1 (FALSIFIED as a universal non-orbital law):** Outside music and mod-3 prime arithmetic, non-orbital continuous catalogs show no adjacent Farey rational locking once marginal permutations and local-median missing-event filters are applied.
- **H48.2a (SURVIVOR, moderate confidence — small n=5 vs 5):** Nonlinear peak-spacing clustering `Λ_ext(16)` vs IAAFT surrogates separates young from elderly healthy hearts (10/10, `p = 0.00794`) where raw `Λ(64)` failed completely (E180), plausibly via age-related degradation of nonlinear frequency modulation (FM) of respiratory sinus arrhythmia. Needs larger-N validation (e.g. full PhysioNet Fantasia n=20 vs 20, or MIT-BIH NSR vs CHF) and direct breathing-signal FM test.
- **H48.2b (SURVIVOR, moderate confidence):** Riemann zero spacings exhibit monotonically deepening nonlinear peak hyperuniformity (`L64 = 0.537 vs IAAFT 1.060, z = -3.96`) beyond their exact linear power spectrum. Decisive untested discriminator: compare against synthetic **GUE random-matrix eigenvalues** to determine whether `L64 ≈ 0.54` is universal determinantal `n >= 3` rigidity or Riemann-specific arithmetic phase coupling.
- **H48.3 (PARTIAL SURVIVOR / ALTERNATIVE UNTESTED):** US state-level primate-city excess is falsified against the pooled US Pareto tail (`z = +1.19`), and Kepler "peas in a pod" is uniform scale contraction (`z_P = -1.56`, `z_D1 = -5.49`). Unconditional USGS M≥5.5 earthquake clusters retain a `+3.29σ` (`+3.20σ` after >24h STAI removal) Renyi King excess, but **ETAS productivity selection** (`N_aft ∝ 10^{α M_main}` when conditioning on cluster size `k >= 5`, cf. T15) remains an untested alternative explanation.

---

### Speculation (explicitly labeled as speculation)
- **Speculation 1:** Nonlinear peak-process rigidity `Λ_ext(m)` relative to IAAFT surrogates may act as a general **phase-coupling order parameter** that separates three regimes invisible to linear power spectra: (i) *determinantal / repulsive phase-locked* (`Λ_ext < 1`, Riemann zeros/GUE), (ii) *linear-spectral / phase-random* (`Λ_ext ≈ 1`, prime gaps, HadCET, FRBs, elderly hearts), and (iii) *nonlinearly frequency-modulated* (`Λ_ext > 1`, healthy young hearts).
- **Speculation 2:** In earthquake clusters, if synthetic ETAS catalogs conditioned on `k >= 5` reproduce `medP ≈ 1.2–1.4`, then Båth's ~1.2 excess is entirely a size-conditioning selection effect of exponential productivity rather than a physical rupture-suppression "King" law; if ETAS gives `medP ≈ 0.9`, then genuine mainshock-to-aftershock energy depletion is established scale-free.

---

### Unknowns, Contradictions & Corrections
- **Correction/Caveat to E180 (T47):** E180 filtered Daisy's intervals using a fixed global-median window (`0.4–1.8 × 156 min = 62–281 min`). Because Daisy's local median drifted from 173 to 110 min over 2016–2025, `2×` missed eruptions in the 110–131 min era (`220–262 min`) slipped inside E180's window; Daisy's E180 `Λ(12) = 2.575` should be recomputed under a local rolling-median filter before citing it as pure intrinsic drift.
- **Unresolved / untested:** (1) Full Fantasia cohort (n=20 young vs 20 elderly) for `Λ_ext(16)` (only 5 vs 5 were on disk); (2) synthetic GUE vs Riemann zeros at `L64` vs IAAFT; (3) synthetic ETAS `k >= 5` simulation for `medP` vs USGS `1.167/1.403`; (4) football CSVs in `cycle79/` had a different column schema and were skipped in LS-3.

---

### Working Assumptions Relied On
- GeyserTimes `wc == 1` and `E == 1` flags accurately label webcam and estimated entries; America/Denver timezone accurately maps Yellowstone local day/night.
- 25–30 iterations of IAAFT converge accurately for broadband/moderately red series (verified false for ultra-smooth `1/f^4` Earth LOD, which was therefore excluded from substantive claims).
- 10-day / 100-km single-linkage clustering on USGS M≥5.5 defines earthquake clusters without mainshock-magnitude seeding bias (though still conditioned on `k >= 5`).

---

### Cross-references
- **E180 (T47):** Direct survivor follow-up (S-1 settles H47.3b & I2 Daisy M2 as nighttime webcam lunar-day half-wave alias) + methodological caveat on E180's global-median Daisy filter (**real shared structure & direct correction**).
- **E179 (T45) & E180 (T47):** Fantasia HRV young vs elderly — raw `Λ(64)` (E180) and tail-M1 (E179) overlapped completely, whereas nonlinear peak-clustering `Λ_ext(16)` achieves 10/10 separation (**shared dataset, sharp methodological contrast**).
- **E108 / E129 (T28) & E179 (T45):** Riemann zero spacings — E179 established symmetric 2-point level repulsion; LS-2 here extends this to `n >= 3` nonlinear peak hyperuniformity `L64 = 0.537` beyond the linear power spectrum (**possible unification with determinantal rigidity**).
- **E043 / E058 (T10):** Prime gaps — LS-1's mod-3 Farey ratio pattern (`1/2, 1/5, 4/5` boosted; `1/4, 2/5` suppressed) is the exact ratio-space projection of Hardy–Littlewood / mod-3 divisibility (**real shared mathematical structure**).
- **E074–E076 (T15):** Båth's law & productivity scaling — LS-3's unconditional USGS `medP = 1.167` (`1.403` >24h) directly connects to T15's productivity-scaling question (**real shared structure; ETAS test needed**).
- **E099 (T24):** Kepler "peas in a pod" — LS-3's `z_D1 = -5.49` vs `z_P = -1.56` clarifies that within-system size similarity is uniform scale contraction, not a rank-1 ceiling (**real shared structure**).
- **E112–E113 (T29):** US city Zipf's law — LS-3's null `medP = 0.759` (`z = +1.19`) shows state-level top cities follow the pooled Pareto tail without primate-city King excess (**real shared structure**).
- **E039 / E046 (T04):** Collatz stopping times — adjacent-integer coalescence explains both LS-2's tie-broken collapse and LS-3's `medP = 0.000` (**real shared mathematical structure**).
- **E142–E144 (T39) & E095 (T22):** Moonlight-visibility selection in CNEOS/geysers — S-1's webcam half-wave lunar-day alias is the same observation-channel mechanism (**real shared structure**).

---

### Self-evaluation (even-handed verdicts)
1. **S-1: Daisy M2 (12.42 h) & synodic signals are nighttime webcam lunar-day visibility aliases, not tides:** **(b) appropriately supported** — decisive day/night (`Z_M2 0.21 vs 36.74`) and visual/webcam (`0.69 vs 10.94`) splits plus exact Fourier half-wave harmonic derivation. Note that my preregistration initially misread GeyserTimes' `E == 1` flag as "electronic"; checking `E & exact = 0` caught the error before any wrong claim.
2. **LS-1: Non-orbital continuous catalogs lack Farey rational locking; Daisy's +14.76σ is drifting 2× missed eruptions; Primes' +4.63σ is mod-3 arithmetic:** **(b) appropriately supported** — all three verified directly (98.7% of Daisy's `1/2` pairs are `>1.7×` local median; exact mod-3 sign table on primes). Note that prime mod-3 repulsion is known number theory rediscovered by a new probe, not a new theorem.
3. **LS-2: Collatz strict-peak hyperuniformity was a tie artefact; Earth LOD exposed IAAFT convergence failure:** **(b) appropriately supported** — directly verified by tie-breaking.
4. **LS-2 Survivor A: Fantasia `Λ_ext(16)` separates Young vs Elderly hearts (10/10, `p = 0.00794`):** **(b) appropriately supported as a sample-level observation, (e) for generality & RSA-FM mechanism** — `n = 5 vs 5` is small and the breathing-FM mechanism is untested; appropriately kept as H48.2a pending larger-N validation.
5. **LS-2 Survivor B: Riemann zero spacings show nonlinear peak hyperuniformity `L64 = 0.537 (z = -3.96)` beyond IAAFT:** **(b) appropriately supported** as a statistical deviation from IAAFT, **(d) important alternative untested** (universal GUE determinantal rigidity vs Riemann-specific arithmetic coupling — flagged explicitly as the decisive next test).
6. **LS-3: US state cities show no primate-city excess; Kepler is uniform scale contraction; USGS unconditional clusters show `+3.29σ` (`+3.20σ` >24h) King excess:** **(b)** for US cities and Kepler; **(d) important alternative untested** for USGS (ETAS productivity selection under `k >= 5` conditioning is flagged explicitly).
- **Cross-investigation connections:** Geyser webcam ↔ CNEOS moonlight selection (**real shared structure**); Prime Farey ratios ↔ T10 Hardy–Littlewood mod-3 (**real shared mathematical structure**); USGS Renyi `P` ↔ T15 Båth/productivity (**real shared structure**); Kepler `D1` vs `P` ↔ T24 (**real shared structure**); Fantasia `Λ_ext(16)` ↔ Riemann `Λ_ext(64)` (**shared method, opposite-sign mechanisms — unifying phase-coupling spectrum is speculation only**).
- **Failure modes checked:** One field-name assumption (`E == 1`) caught by checking cross-tabs; one cluster-seeding bias (`M >= 6.5`) caught and corrected by unconditional clustering; one tie-artefact (Collatz) caught by tie-breaking; one surrogate-convergence failure (Earth LOD) identified and excluded. No overreach or non-detection-as-absence.
- **Adjustment for future reasoning:** Always inspect cross-tabs of metadata flags (`E`, `wc`, `exact`) before assuming their meaning, and always run tie-broken controls whenever applying ordinal/peak statistics to discrete or rounded sequences.
