## E174 — 2026-12-26 (PT) — Cycle 136: SPC Tornado Outbreak Arrow Retired (H45.23b), Symplectic Involution Reversibility & Q3 Target-Geometry Dependence (H45.25), 3.5-Gyr Conserved 20-AA `Δr_ord` Spectrum (H45.26), Collatz Number-Line Arrow Survivor (H45.27), and Solar Flare Full-Disk Reversibility vs Within-AR Lifecycle Arrow (H45.28)

**Thread(s):** T45 (active; cross-cutting T38, T37, T08, T04, T44, T36)
**Pre-registration:** `notes/cycle136/prereg.md`
**Scripts & data:** `notes/cycle136/` (`f1_h45_23b_tornado_followup.py`, `f2_h45_25_q3_chaos.py`, `ls1_h45_26_aa20_phase.py`, `ls2_h45_27_collatz_2d1d.py`, `ls3_h45_28_goes_flares.py`, `verify_cycle136.py`; primary NOAA NGDC GOES XRS 1996–2016 data in `notes/cycle136/goes/`).

---

### Observations (E1 — Direct Computation)

#### 1. Survivor Follow-Up (F1) — H45.23b (T37 × T45): SPC Daily `>=10 Tornadoes/Day` Negative Arrow FAILS Out-of-Sample & Controls (RETIRED)
Using SPC Tornadoes (1950–2024, `notes/cycle99/torn.csv`) and SPC Hail (1955–2024, `notes/cycle99/hail.zip`, `1955-2025_hail.csv`), tested against 300-rep DOY+annual-count-preserving seasonal nulls (`f1_h45_23b_tornado_followup.py`):
- **Out-of-sample era split (`ALL >=10/day`):**
  - Full 1950–2024 (`N=1,906`): `χ² = 12.50` (null `2.53`, `p = 0.013`), `s_inc = -0.0341` (`p_neg = 0.003`, `z_m = -2.51`).
  - Early 1950–1989 (`N=685`): `χ² = 10.67` (`p = 0.017`), `s_inc = -0.0412` (`p_neg = 0.047`); Early 1950–1979 (`N=467`): `χ² = 14.55` (`p = 0.003`), `s_inc = -0.0706` (`p_neg = 0.010`).
  - **Late 1990–2024 (`N=1,221`): `χ² = 4.74` (`p = 0.113`), `s_inc = -0.0267` (`p_neg = 0.053`).**
  - **Late 1980–2024 (`N=1,439`): `χ² = 3.18` (`p = 0.253`), `s_inc = -0.0168` (`p_neg = 0.127`).**
- **Intensity & detrending controls:**
  - `EF>=1 >=5/day` (immune to EF0 Doppler inflation, `N=2,225`): `χ² = 3.58` (`p = 0.260`), `s_inc = -0.0117` (`p_neg = 0.173`); Early `3.10`, Late `1.84`.
  - Year-detrended top-`K` days/year: Top 15 (`N=1,110`, `χ² = 1.74, p = 0.553`), Top 25 (`N=1,850`, `χ² = 5.89, p = 0.090`), Top 40 (`N=2,960`, `χ² = 2.76, p = 0.340`).
- **Independent severe-convective catalog (SPC Hail 1955–2024):** `>=50/day` (`N=2,554, χ² = 2.06`), `>=100/day` (`N=1,021, χ² = 3.16`), `>=150/day` (`N=478, χ² = 3.46`) — all strictly time-reversible.

#### 2. Survivor Follow-Up (F2) — H45.24b / H45.25 (T45): Quadrant-III Intermittent Chaos & Symplectic Involution Reversibility
Using `f2_h45_25_q3_chaos.py` and `verify_cycle136.py` (V1):
- **Pomeau–Manneville map `x_{n+1} = (x_n + x_n^z) mod 1` (800,000 steps):**
  - Turbulent target (`x > 0.7`): `z=1.5` lands in Q4 `(+0.0828, -0.0016)`, `χ² = 106.89`; `z=2.0` in Q1 `(+0.0244, +0.0032)`; `z=2.5` in Q3 `(-0.0385, -0.0069)` (falsifying our P1 prediction that turbulent target lands in Q2).
  - Mid-laminar target (`0.25 < x < 0.35`) at `z=2.0` lands in **Q3 `(-0.0010, -0.1030)`** with a massive dissipative time-reversal arrow (**`χ² = 281.89, s_inc = -0.0391`**).
- **Chirikov Standard Map target geometry (1,000,000 steps):**
  - Hyperbolic saddle `(|θ|<0.35, |p|<0.35)` stays in **Q3 `(-, -)`** across `K = 1.2, 1.5, 2.0, 5.0`: e.g. `K=1.2 (-0.0206, -0.0517)`, `K=1.5 (-0.0701, -0.0412)`, `K=2.0 (-0.0895, -0.0246)`, `K=5.0 (-0.0833, -0.0046)`.
  - Interior sea `(1.2 < θ, p < 1.9)` moves across quadrants: Q1 at `K=1.2 (+0.0743, +0.0179)`, Q2 at `K=1.5 (-0.0321, +0.0017)`, weak Q3 at `K=2.0, 5.0`; near `(π, 0)` at `K=5.0` lands in Q2 `(-0.1002, +0.0323)`.
- **Symplectic time-reversal involution catch (V1):** The unsymmetric kick-drift box `|θ|<0.35, |p|<0.35` broke the exact involution `R(θ, p) = (-θ, p + K sin θ)`, producing spurious `χ² = 12.73` (`K=1.2`) and `12.26` (`K=2.0`). Replacing it with the **exact `R`-invariant box `|θ|<0.35, |p + 0.5 K sin θ|<0.35`** collapses `χ²` to **`1.86` (`K=1.2`), `2.10` (`K=1.5`), `0.38` (`K=2.0`), `0.36` (`K=5.0`)** (`|s_inc| <= 0.0050`).

#### 3. Bold Long Shot 1 (LS-1) — H45.26 (T08 × T45): 20-Amino-Acid `Δr_ord` Spectrum Across 3 Prokaryotes
On unfiltered proteomes (`ls1_h45_26_aa20_phase.py`; `E. coli` 4,157 proteins / 1.33M aa; `B. subtilis` 4,119 / 1.23M aa; `M. jannaschii` 1,809 / 0.50M aa), computing strictly within-protein `Δr_ord` for all 20 amino acids:
- **Both pre-registered hypotheses FAILED:** Chou–Fasman `P_turn` gives `r = +0.226, +0.220, +0.133` (all n.s., `|t| < 1`); `|KD|` gives *negative* `r = -0.394, -0.407, -0.352` (n.s.); V2 also rules out side-chain volume (`r = -0.199`) and TOP-IDP disorder (`r = +0.133`).
- **Unexpected strong survivor — deep cross-domain conservation of the 20-AA `Δr_ord` profile:**
  - `r(E. coli, B. subtilis) = +0.886`, `r(B. subtilis, M. jannaschii) = +0.825`, `r(E. coli, M. jannaschii) = +0.713`.
  - Consistently **highest (`Δr_ord > 0`)** across Bacteria & Archaea: **`G` (`+0.0069, +0.0087, +0.0105`), `A` (`+0.0037, +0.0052, +0.0080`), `Q` (`+0.0040, +0.0051, +0.0135`)**.
  - Consistently **lowest (`Δr_ord < 0`)**: **`C` (`-0.0092, -0.0059, -0.0066`; local `<25 aa` = `-0.0222, -0.0448, -0.0374`), `I` (`-0.0025, -0.0015, -0.0068`), `V` (`-0.0031, -0.0019, -0.0017`), `L` (`-0.0015, -0.0021, -0.0004`)**.

#### 4. Bold Long Shot 2 (LS-2) — H45.27 (T04 × T44 × T45): Collatz `3n+1` Stopping-Time Exceedances in 2+1D (MAJOR SURVIVOR)
Computing total stopping times `T(n)` for `n in [10^4, 10^6]` (`ls2_h45_27_collatz_2d1d.py`, `verify_cycle136.py` V3):
- **2D Q2 placement (P1 confirmed):** Top 2% (`K=263, N=19,801`) lands at `(-0.0750, +0.0402)`, top 0.5% (`K=305, N=4,976`) at `(-0.1301, +0.0480)`; Odd-only Syracuse top 2% (`N=10,212`) at `(-0.1053, +0.0647)`, top 0.5% (`N=2,673`) at `(-0.1390, +0.0617)`.
- **Positive "arrow of the number line" (P2 SURVIVED detrending & out-of-sample split!):**
  - Raw top 2% full `n`: `χ² = 32.31, z_m = +4.51, s_inc = +0.0089`; odd `m`: `χ² = 17.97, z_m = +4.09, s_inc = +0.0241` (top 10% odd: `χ² = 32.36, z_m = +4.22`).
  - **Detrended excess stopping time `T_det(n) = T(n) - (10.465 ln n - 2.69)` (top 2%, stationary density):**
    - Full `n` `[10^4, 10^6]` (`N=19,801`): **`χ² = 35.77, z_m = +5.17, s_inc = +0.0108`** (`p < 10^{-7}`).
    - Out-of-sample split: `[10^4, 5e5]` (`N=9,801`, **`χ² = 27.89, z_m = +4.52, s_inc = +0.0169`**) AND `[5e5, 10^6]` (`N=10,000`, **`χ² = 13.03, z_m = +2.89, s_inc = +0.0047`**).
    - Odd-only detrended `m`: full (`N=9,900`, **`χ² = 15.15, z_m = +3.70, s_inc = +0.0223`**); first half (`χ² = 17.84, z_m = +3.72`); second half (`χ² = 4.90, z_m = +2.03, s_inc = +0.0163`).
  - Gap-scale decomposition (odd detrended top 2%): arrow is strongest at short (`<=4`, `s_inc = +0.0505, z = +1.52`) and mid (`5–30`, `s_inc = +0.0376, z = +2.02`) gaps, fading at long (`>30`, `s_inc = +0.0098, z = +0.73`) gaps.

#### 5. Bold Long Shot 3 (LS-3) — H45.28 (T36 × T38 × T45): NOAA GOES XRS Solar Flares (1996–2016) — Full-Disk Reversibility vs Within-AR Lifecycle Arrow
Using primary NOAA NGDC GOES XRS flare catalogs (1996–2016, `N = 36,534` flares, 0 skipped; `ls3_h45_28_goes_flares.py`, `verify_cycle136.py` V4):
- **Full-disk 2D Q2 placement & `L-RES` reversibility:** As threshold increases from `>=C5.0` (`N=5,150`) to `>=M1.0` (`2,293`) to `>=X1.0` (`170`), flares move deep into Q2: `(-0.0650, +0.0740) -> (-0.0903, +0.0800) -> (-0.1600, +0.0890)` (2D twins of ComCat & SPC Tornadoes). Under `L-RES` blind thinning across `>=C1.0, >=C5.0, >=M1.0` and `p = 1.0 .. 0.01`, full-disk flares are **strictly time-reversible (`mean χ² = 1.10–3.87`)**, confirming Wheatland's piecewise-Poisson model on the full disk.
- **Within-NOAA-Active-Region (`Within-AR`) exposes an `L-SUPER`-hidden positive arrow — driven by AR lifecycle decay, NOT short-timescale Omori cascades:**
  - Pooled within-AR (`1,125` ARs, `n_3 = 14,310`, `>=A`): **`χ² = 11.29, z_m = +3.08, s_inc = +0.0161`** (`>=C1.0`: `868` ARs, `n_3 = 9,461, χ² = 10.35, z_m = +2.42, s_inc = +0.0150`).
  - Replicates with the same positive sign in **Solar Cycle 23** (1996–2007: `z_m = +1.49, s_inc = +0.0100`) and **Solar Cycle 24** (2008–2016: `χ² = 10.29, z_m = +3.09, s_inc = +0.0274`).
  - **Gap-scale & lifecycle decomposition (V4):** Sub-6-hour pairs are **strictly reversible (`<6h`: `n_3 = 5,092, χ² = 0.88, z_m = +0.44, s_inc = +0.0053` — ruling out short-timescale Omori aftershock triggering!)**; `6–24h` rises to `χ² = 5.92, s_inc = +0.0168`; **`>=24h` carries the signal (`n_3 = 3,259, χ² = 16.00, z_m = +3.58, s_inc = +0.0406`)**. Simultaneously, median inter-flare gap lengthens **+24%** from the first half to the second half of each AR's disk lifetime (**`3.59 h -> 4.46 h`**; Cycle 23 `3.63 -> 4.34 h`, Cycle 24 `3.47 -> 4.71 h`).

---

### Retrieved Information (E2 — Primary Sources)
- **NOAA NGDC GOES XRS Solar Flare Reports (1996–2016):** `https://www.ngdc.noaa.gov/stp/space-weather/solar-data/solar-features/solar-flares/x-rays/goes/xrs/` (21 annual fixed-width files `goes-xrs-report_1996.txt` .. `goes-xrs-report_2016.txt`, saved in `notes/cycle136/goes/`, `N = 36,534` parsed flares with peak time, X-ray class, and NOAA Active Region ID).
- **Archive primary datasets reused:** SPC Tornadoes 1950–2024 (`notes/cycle99/torn.csv`), SPC Hail 1955–2024 (`notes/cycle99/hail.zip`), prokaryotic CDS proteomes (`notes/cycle126/data/ecoli_cds.fna`, `notes/cycle127/data/bsubtilis_cds.fna`, `mjannaschii_cds.fna`).

---

### Derivations & Deductions
- **Symplectic involution condition for kick-drift Standard Map (V1):** For `p' = p + K sin θ, θ' = θ + p'`, the exact time-reversal involution satisfying `R ∘ M ∘ R = M^{-1}` is `R(θ, p) = (-θ, p + K sin θ)`, so `p_mid = p + (K/2) sin θ` is invariant under `R`. Any Poincaré box symmetric in `(θ, p)` rather than `(θ, p_mid)` is mapped onto a *different* box under time reversal, allowing non-zero triplet asymmetry `χ² > 0` in a strictly time-reversible Hamiltonian system.
- **L-SUPER erasure on the solar disk (LS-3):** Superposing independent NOAA Active Regions with staggered emergence/decay envelopes cancels each AR's asymmetric `>=24h` decay arrow (`χ² = 16.00 -> 0.74–2.52` on the full disk), directly instantiating the Superposition-Erasure law (E169) in real astrophysical data.

---

### Inferences
- **H45.23b (SPC daily tornado outbreak arrow) is retired** (high confidence): it fails out-of-sample in 1980–2024/1990–2024, fails on `EF>=1`, fails under year-detrending, and fails on SPC Hail.
- **Solar flares sit in a third physical regime of the 2+1D taxonomy** (high confidence): unlike ComCat earthquakes (short-scale Omori cascade, survives full-catalog `L-RES`) and unlike SPC tornadoes (reversible even at outbreak scale), GOES solar flares are **sub-6h reversible** within an AR (no short-scale Omori triggering) while carrying an **AR-lifecycle decay arrow at `>=24h`** that full-disk superposition erases.
- **The 20-AA `Δr_ord` hierarchy (`G, A, Q` positive vs `C, I, V, L` negative) is a genuine, evolutionarily conserved proteome property** (high confidence, `r = 0.71–0.89` across Bacteria & Archaea), NOT explained by standard secondary-structure, hydropathy, volume, or disorder scales.

---

### Hypotheses
- **H45.26b (new, open):** The conserved 20-AA `Δr_ord` profile (`G, A, Q` top; `C, I, V, L` bottom) is a sum of two distinct sequence mechanisms: (i) **short-long alternation in `CxxC` metal-binding / redox motifs** driving `C` strongly negative (`-0.022..-0.045` at `<25 aa`), plus hydrophobic `3.6`/`2` periodic spacing in `I, V, L`, versus (ii) **low-complexity / linker / domain-scale clustering** in `G, A, Q`.
- **H45.27 (SURVIVOR — needs full follow-up):** Detrended Collatz `3n+1` stopping-time exceedances carry a genuine `5.2σ` positive number-line arrow (`z_m = +5.17`, replicating in both halves and in odd-only Syracuse) caused by **right-skewed `2^k`-adic trajectory coalescence** under `3n+1`.

---

### Speculation (explicitly labeled as speculation)
- **Killer test for H45.27 (speculation):** Because the `3n - 1` map is conjugate to `-(3(-n) + 1)`, reversing the sign of `+1` reverses the parity-coalescence tree on the number line. **Prediction:** Detrended `3n - 1` stopping-time exceedances (restricted to orbits reaching `1`, or `5n+1`/`3n+1` vs `3n-1` finite-horizon `k`-step height exceedances `H_k(n) >= K` so divergence is never an issue!) will flip the sign of the number-line arrow from **`z_m > 0, s_inc > 0`** to **`z_m < 0, s_inc < 0`**!

---

### Unknowns
- What exact sequence/structural feature drives the 3.5-Gyr conserved 20-AA `Δr_ord` ranking (`G, A, Q` vs `C, I, V, L`) after ruling out `P_turn`, `P_alpha`, `P_beta`, `KD`, `|KD|`, volume, and TOP-IDP?
- Does the Collatz `3n+1` number-line arrow (`z_m = +5.17`) persist to `n in [10^6, 10^7]`, and does it flip sign under `3n-1` finite-horizon height exceedances?
- In GOES Within-AR flares, how much of the `>=24h` arrow (`χ² = 16.00`) is intrinsic magnetic flux emergence/decay vs East-limb/West-limb rotational foreshortening bias (a testable longitude-restricted check: `|lon| < 45°`)?

---

### Contradictions & Corrections to Earlier Entries
- **Retires H45.23b (E173):** The borderline `p = 0.010` negative arrow for SPC `>=10 tornadoes/day` does not replicate in 1980–2024/1990–2024, `EF>=1`, year-detrended top-`K`/yr, or SPC Hail.
- **Refines E173 H45.24b:** Q3 `(-, -)` in Standard Map `K=1.5` is target-geometry-dependent (hyperbolic saddle `(0,0)`, not universal across the chaotic sea), and unsymmetric phase-space boxes break symplectic time-reversal involution `R`.

---

### Working Assumptions Relied On
- Fixed-width NOAA NGDC GOES XRS column parsing (`YYMMDD`, peak `HHMM`, class/intensity, NOAA AR) accurately reflects flare peak times and AR associations.
- Uniform `±0.5 min` (GOES) and `±0.5 d` (daily SPC) jitter breaks discrete timestamp ties without biasing time-reversal symmetry.
- Linear `T(n) ~ a ln n + b` detrending removes secular density drift of Collatz exceedances on `[10^4, 10^6]`.

---

### Cross-References
- **E173 (T45):** Directly follows up both survivors — retires H45.23b and sharpens H45.24b (Q3 chaos + symplectic involution). *Shared method + direct resolution.*
- **E169 (T45, L-SUPER):** GOES full-disk (`χ² = 0.74–2.52`) vs Within-AR (`χ² = 11.29`, `>=24h χ² = 16.00`) is a clean real-world instantiation of Superposition Erasure (`L-SUPER`). *Real shared structure.*
- **E172 (T45, 2D Phase Plane & L-RES):** GOES flares (`>=M1.0..X1.0`) join ComCat and SPC Tornadoes as 2D Q2 twins, while separating cleanly on the 3rd axis + scale (`<6h` reversible, `>=24h` AR-decay). *Real shared structure.*
- **E158–E161 (T04 × T44, Collatz stopping times):** Bridges T44's arithmetic stopping-time maps into T45's 2+1D point-process framework, uncovering the detrended `5.2σ` number-line arrow (H45.27). *Possible unification (coalescence-tree asymmetry).*
- **E171–E173 (T08 × T45, Prokaryotic Glycine):** Generalizes the Glycine puzzle to all 20 amino acids, uncovering `r = 0.71–0.89` cross-domain conservation while falsifying turn/hydropathy/volume/disorder explanations. *Shared method + reframed mystery.*

---

### Self-Evaluation
1. **Claim 1 (F1 — H45.23b retired):** **(b) Appropriately supported.** Four independent controls (1980–2024/1990–2024 split, `EF>=1`, year-detrended top-`K`, SPC Hail) all converge cleanly on time-reversibility.
2. **Claim 2 (F2 — Symplectic `R`-invariant box collapses Standard Map `χ²` from `12.7/12.3` to `0.36–2.10`, while Pomeau–Manneville is strongly irreversible):** **(b) Appropriately supported.** Catching the kick-drift involution asymmetry in V1 prevented a false claim of Hamiltonian irreversibility.
3. **Claim 3 (LS-1 — 20-AA `Δr_ord` is conserved across 3 prokaryotes at `r = 0.71–0.89`, not explained by `P_turn`, `|KD|`, volume, or TOP-IDP):** **(b) Appropriately supported.** Unfiltered proteomes avoided the E173 collider trap, and all 4 tested scales failed cleanly; note that `r` across 20 AAs has `df=18`, so moderate true effects (`|r| ~ 0.35`) have limited power — do not over-claim zero contribution of hydropathy/volume, only that none explains the dominant `r = 0.85` conserved axis.
4. **Claim 4 (LS-2 — Detrended Collatz `3n+1` exceedances show a `5.2σ` positive number-line arrow replicating in both halves and odd-only Syracuse):** **(b) Appropriately supported (as a survivor needing follow-up).** Detrending ruled out logarithmic density drift, and the out-of-sample split replicated, though the second half of odd-only `m` was modest (`χ² = 4.90, z_m = +2.03`) and the `3n-1` sign-reversal test is still untested (properly labeled as speculation).
5. **Claim 5 (LS-3 — GOES full-disk flares are `L-RES`-reversible while Within-AR flares show a `>=24h` decay arrow `χ² = 16.00` and `<6h` reversibility `χ² = 0.88`):** **(d) An important alternative explanation was noted but not yet tested** — specifically, solar rotational foreshortening / East-to-West limb visibility asymmetry across an AR's ~13-day disk transit could contribute to the `>=24h` early-vs-late gap lengthening alongside intrinsic magnetic flux decay. Testing central-meridian-restricted (`|lon| < 45°`) flares is recorded as the exact next step.
6. **Cross-investigation connections:**
   - *GOES Full-Disk vs Within-AR ↔ E169 L-SUPER:* **Real shared structure** (superposition erasing within-source asymmetry).
   - *GOES vs ComCat vs Tornadoes in 2+1D:* **Real shared 2D structure + real 3-way dynamical separation.**
   - *Collatz exceedances ↔ Omori bursts in Q2 + positive arrow:* **Real shared statistical signature** (clusters with sharp left edge / decaying right tail), though underlying mechanism (deterministic `2^k`-adic coalescence vs stochastic triggering) is **surface resemblance only** unless a common branching-tree structure is proved.
- **Adjustment for future reasoning:** When testing time-reversal symmetry on discrete dynamical maps, always derive the exact involution `R` of the map's discretization before choosing a Poincaré target box; otherwise box geometry alone can fabricate `χ² > 10` arrows.
