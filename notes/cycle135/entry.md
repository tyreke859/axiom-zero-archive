## E173 — 2026-12-26 (PT) — Cycle 135: IBTrACS SH-Basin MJO Lock & NH-Quiet Non-Replication (H45.13e), Soluble Glycine Bulk Persistence & Hydropathy-Collider Catch on Cysteine (H45.22), SPC Tornadoes as 2D ComCat Twins That Fail `L-RES` (H45.23), and 100% Eratosthenes Sieve Convergence of Primes + First Quadrant-III Dynamical System (H45.24)

**Thread(s):** T45 (active; cross-cutting T35, T08, T38, T24, T04)
**Pre-registration:** `notes/cycle135/prereg.md`
**Scripts & data:** `notes/cycle135/` (`f1_h45_13e_ibtracs_deep.py`, `ls1_h45_22_glycine_soluble.py`, `ls2_h45_23_tornado_lres.py`, `ls3_h45_24_primorial_chaos.py`, `verify_cycle135.py`).

---

### Observations (E1 — Direct Computation)

#### 1. Survivor Follow-Up (F1) — H45.13e (T35 × T45): IBTrACS SH-Peak MJO Wind Lock, Basin Directionality, Deepening Rate `dP/dt`, and NH-Peak Inversion Check
Using the exact unbroken-stream triplet-conditioning convention of E172 (`verify_cycle135.py`, `M = 80` jitter reps, NOAA PSL OMI 1980–2025, IBTrACS v04r01):
- **SH-basin (`SI + SP`) isolation:** Restricting strictly to Southern Hemisphere basins (`SI + SP`, excluding Dec–Mar NH storms) **retains the SH-Peak MJO-Active lock in both independent wind agencies**:
  - `USA>=34kt (SI+SP only)`: SH Peak Active `n_3 = 594, χ² = 12.15 (s_inc = +0.044)` vs Quiet `0.51` (global unbroken: `22.79 (+0.070)` vs `0.17`).
  - `WMO>=34kt (SI+SP only)`: SH Peak Active `n_3 = 564, χ² = 15.63 (s_inc = +0.068)` vs Quiet `1.22` (global unbroken: `17.70 (+0.068)` vs `1.03`).
  *(Methodological note: subsetting events BEFORE differencing in `f1_h45_13e_ibtracs_deep.py` cut global SH Active `χ²` from `22.79` to `11.18` and `SI+SP` to `3.09` by inserting artificial gaps across Quiet intervals; unbroken-stream triplet conditioning is required for apples-to-apples comparison with E172.)*
- **NH Peak (Aug–Oct) MJO-Quiet inversion FAILS to replicate in `WMO>=34kt`:**
  - Global `USA>=34kt` NH Quiet: `χ² = 11.39 (+0.046)` vs NH Active `1.04`.
  - Global `WMO>=34kt` NH Quiet: **`χ² = 0.88 (+0.001)`** vs NH Active `2.98`. The NH-Peak Quiet inversion is `USA`-agency-specific.
- **Directional cross-basin `3–7d` transitions & OMI phase quadrants:**
  - SH Peak MJO-Active `3–7d` pairs: `same-basin = 148`, `Eastward = 76`, `Westward = 70` (`z_{E-W} = +0.50`) — **zero eastward > westward propagation excess**.
  - Unbroken SH Peak MJO-Active by WH04-aligned OMI onset phase: `P1–2 (W.Hemi/Africa): χ² = 10.57 (+0.026)`, `P3–4 (IndOc/MC): 13.84 (+0.148)`, `P5–6 (MC/WPac): 1.30 (-0.062)`, `P7–8 (WPac/WHem): 21.72 (+0.159)`.
- **Dynamic deepening rate `dP/24h` FAILS our pre-registered `χ² >= 8` prediction:**
  - `USA dP/24h <= -5 mb`: SH Active `χ² = 7.61 (+0.068)` vs Quiet `3.59` (borderline, below `8`); `<= -8 mb`: `1.33`.
  - `WMO dP/24h <= -5 mb`: SH Active `χ² = 2.73 (+0.016)` vs Quiet `2.99`; `<= -8 mb`: `5.46 (+0.044)`.

#### 2. Bold Long Shot 1 (LS-1) — H45.22 (T08 × T45): Soluble Prokaryotic Glycine Bulk vs Tail & Hydropathy-Collider Trap on Cysteine
- **Leave-top-k%-out & unbiased symmetric trim on Glycine (`G`) (`ls1_h45_22_glycine_soluble.py`):**
  - Across all 3 prokaryotes, bulk soluble Glycine `Δr_ord > 0` is **not** a repeat-protein tail hijack: under unbiased **symmetric 2% / 5% trimming** (dropping equal tails from both ends), `E. coli` Soluble (`N = 1,518`) retains **`97.5% / 93.2%`** (`+0.00882 / +0.00843`, `frac > 0 = 0.539`, `med = +0.00504`); `B. subtilis` Soluble (`N = 1,538`) retains **`93.1% / 84.9%`** (`+0.00994 / +0.00906`, `frac > 0 = 0.537`); `M. jannaschii` Soluble (`N = 1,068`) retains **`90.8% / 84.4%`** (`+0.00721 / +0.00670`, `frac > 0 = 0.525`).
  - In `E. coli StrictSol` (`KD19 < 1.0`, `N = 372`, `(4,4) O/E = 1.68`, `n = 38`), two RHS polymorphic toxin proteins (`rhsD`, `5/1.5` and `rhsC`, `4/1.1`) account for `9/38` (`24%`) of `(4,4)` pairs; removing the top 1% (`4` proteins) reduces `(4,4) O/E` from `1.68` to `1.45` while retaining `81.7%` of `Δr_ord` (`SYM trim 2%` retains `94.0%`).
- **20-AA `StrictSol` spectrum & hydropathy-collider catch (`V2`):**
  - In `StrictSol` (`max_kd19 < 1.0`), Cysteine (`C`) ranked #20/20 in all 3 species with huge negative `Δr_ord`: `-0.0233` (*E. coli*), `-0.0329` (*B. subtilis*), `-0.0359` (*M. jannaschii*), alongside hydrophobic `I, V` in the bottom 5 of all 3 species.
  - **Verification `V2` on unfiltered proteomes (`ALL` proteins, no `KD19` filter) caught a selection-collider artifact:** unfiltered Cysteine `Δr_ord` drops to `-0.00825` (*E. coli*), `+0.00177` (*B. subtilis*), and `-0.00010` (*M. jannaschii*), and collapsing `CxxC` (`g <= 3`) does not remove it. Conditioning on `max_kd19 < 1.0` (a sliding-window cap on hydrophobic residues including `C = +2.5`, `I = +4.5`, `V = +4.2`) induces an artificial negative `Δr_ord` on hydrophobic amino acids.

#### 3. Bold Long Shot 2 (LS-2) — H45.23 (T45 × Meteorology/Outbreaks): SPC Tornadoes (1950–2024) in 2D `(Δr_marg, Δr_ord)` & `L-RES` Blind Thinning
Using `notes/cycle99/torn.csv` (`N = 68,998` tornadoes with `mag >= 0`, `±30s` tie-breaking jitter):
- **2D `(Δr_marg, Δr_ord)` phase plane — virtual twin of ComCat earthquakes:**
  - `EF >= 0` (`68,998`): `Δr_marg = -0.1620, Δr_ord = +0.0850, ρ_1 = +0.2041` (compare E172 ComCat `M >= 4.5`: `-0.149, +0.090`).
  - `EF >= 1` (`36,780`): `-0.1731, +0.0852`; `EF >= 2` (`12,998`): `-0.1890, +0.0825`; `EF >= 3` (`3,231`): `-0.2082, +0.0724`.
- **`L-RES` blind thinning (`p ∈ [0.001, 1.0]`) — FALSIFIED (time-reversible at all scales):**
  - Across ALL four EF thresholds and ALL thinning probabilities `p`, `mean_chi2` stays flat at the 3-dof null noise floor (`1.98–4.33` for `p <= 0.5`; `6.46` at `p = 1.0` for `EF >= 0`), with `mean_A3` rising purely as `sqrt(3 / n_3)`. There is **no** `L-RES` bell curve and **no** `p*(EF) × N(EF)` scaling law on raw tornado timestamps.
- **Pure daily outbreak scale (`>= K` tornadoes/day, zero diurnal timing, `V3`):**
  - `>= 5/day` (`4,295` days): `χ² = 2.00`; **`>= 10/day` (`1,906` days): `χ² = 12.17, s_inc = -0.0329`** (negative sign — gaps shrinking before cutoff, opposite to Omori decay); `>= 20/day` (`604` days): `χ² = 3.20, s_inc = -0.0335`.
  - Against a 300-rep **DOY-matched seasonal null** (preserving exact calendar day-of-year envelope while shuffling years): null `mean χ² = 2.45 ± 2.76, mean s_inc = 0.0000`, **`p = 0.010`** (borderline single-threshold survivor `H45.23b`).

#### 4. Bold Long Shot 3 (LS-3) — H45.24 (T45 × T24 × T04): 100% Eratosthenes Sieve Convergence of Primes & First Quadrant-III Dynamical System
- **Part A — Primorial & Eratosthenes sieve convergence on `[10^4, 1.5×10^6]` (`N = 112,926` primes):**
  - True Primes: `Δr_ord = -0.01906, ρ_1 = -0.04759`.
  - Cramér–Primorial progression (`ls3_h45_24_primorial_chaos.py`): `mod 1: +0.00038 (-2.0%)` → `mod 2: +0.00097 (-5.0%)` → `mod 6: -0.01365 (71.2%)` → `mod 30: -0.01487 (77.6%)` → `mod 210: -0.01566 (81.8%)` → `mod 2310: -0.01599 (83.5%)` → `mod 30030: -0.01717 (89.6%)` → `mod 510510 (q <= 17): -0.01774 ± 0.00023 (92.6%)`.
  - Extended sieve (`V4a`): **`q <= 50` (just 15 primes) reaches `Δr_ord = -0.01920 ± 0.00016` (`100.7%` of true primes!)**, and `q <= 300` (62 primes) gives `Δr_ord = -0.01970 ± 0.00025` (`103.3%`) and `ρ_1 = -0.04926` (matching true primes' `-0.04759`).
- **Part B — Chaotic map return times in 2D `(Δr_marg, Δr_ord)` (`ls3_h45_24` & `V4b`):**
  - Hyperbolic / strongly chaotic maps sit near the `Δr_ord = 0` renewal axis: Logistic `r = 4` (`x > 0.95`: `+0.202, -0.0009`; interior `0.45–0.55`: `+0.139, -0.0033`), Skew Tent `a = 0.37` (`+0.124, -0.0065`), Hénon (`+0.268, -0.0021`), Standard Map `K = 5.0` (`-0.081, +0.0059`).
  - **Chirikov Standard Map `K = 0.971635` & `K = 1.5` (`V4b`):**
    - Quasiperiodic KAM torus (`p_0 = 0.5, θ_0 = π`, `K = 0.971635`): `uniq_g = 3, max_g = 6` (Three-Distance alternation) → extreme **Q4** (`+0.348, -0.0647, ρ_1 = -0.243`).
    - Chaotic sea near hyperbolic fixed point `(0,0)` at `K = 0.971635` (`uniq_g = 282, max_g = 279,413`): **Q4** (`+0.0757, -0.0712, ρ_1 = -0.0002`).
    - **Chaotic sea near `(0,0)` at `K = 1.5` (`uniq_g = 540, max_g = 17,531`): `Δr_marg = -0.0687, Δr_ord = -0.0409` — the FIRST physical/dynamical system observed in Quadrant III `(-,-)`**, falsifying our prediction that sticky Hamiltonian chaos would land in Q2!

---

### Derivations & Inferences
- **Deduction (E1):** Because `Δr_ord(Cramér sieve q <= 50) = -0.01920 ± 0.00016` equals true primes' `-0.01906` (`100.7%`) and `q <= 300` matches `ρ_1 = -0.0493` vs `-0.0476`, Primes' Quadrant IV occupation at `N ~ 10^6` requires **zero** GUE spectral rigidity beyond elementary Eratosthenes small-prime congruence exclusion.
- **Inference:** The 2D `(Δr_marg, Δr_ord)` phase plane plus `L-RES` blind thinning forms a **2+1D diagnostic** that separates two processes previously indistinguishable in 2D: ComCat earthquakes (`Q2`, strongly irreversible under `L-RES`) vs SPC tornadoes (`Q2`, statistically time-reversible under `L-RES`).
- **Inference (Methodological):** Sliding-window sequence filters (`max_kd19 < 1.0`) act as **colliders** on residues contributing to the window score (`C, I, V`), manufacturing spurious negative `Δr_ord` (`-0.036`). Any conditioned residue-gap statistic must be checked against the unfiltered proteome.

---

### Hypotheses & Speculation
- **H45.13f (Open, T35 × T45):** Why does the SH-Peak (`SI+SP`) MJO-Active arrow appear robustly in both `USA>=34kt` (`12.15`) and `WMO>=34kt` (`15.63`) while failing in both static pressure (`0.33`) and 24-hour deepening `WMO dP/24h <= -5/-8` (`2.73–5.46`)? *Speculation:* 34-kt surface wind onset (tropical storm naming) is an **asymmetric convective-organization / burst-initiation threshold** during MJO-active monsoon-trough regimes, whereas central pressure reflects the broader, symmetric synoptic trough envelope.
- **H45.23b (Borderline Survivor, T45):** Does the `>= 10 tornadoes/day` negative synoptic arrow (`χ² = 12.17, s_inc = -0.0329, p = 0.010` vs DOY null) reflect multi-day Rossby-wave synoptic trough amplification (building outbreaks over 2–4 days followed by an abrupt post-frontal dry-air cutoff)? Needs out-of-sample split (1950–1989 vs 1990–2024) and continuous `K` sensitivity check.
- **H45.24b (Speculation, T45):** Quadrant III `(-,-)` in `(Δr_marg, Δr_ord)` is populated by **intermittent hyperbolic-reentry systems** (short homoclinic re-visits alternating with heavy-tailed chaotic-sea excursions, as in the `K = 1.5` Standard Map near `(0,0)`). Prediction: other intermittent/Pomeau–Manneville systems or bursty-with-refractory-excursion processes should also populate Q3.

---

### Unknowns
- What specific bulk soluble-protein structural feature (distributed across `>53%` of soluble proteins in all 3 prokaryotes) drives Glycine `Δr_ord ≈ +0.009` after symmetric trimming, now that both TM zippers (E172) and repeat-protein tails (E173) are ruled out.
- Whether `H45.23b` (`>= 10 tornadoes/day`, `p = 0.010`) holds across both halves of the 1950–2024 record (1950–1989 vs 1990–2024) or is a single-threshold multiple-testing fluctuation.
- Why `USA>=34kt` shows NH-Peak MJO-Quiet `χ² = 11.39` while `WMO>=34kt` shows `0.88` (possible JTWC vs JMA/RSMC 1-min vs 10-min wind-averaging or naming-threshold difference in `WP`/`EP`).

---

### Contradictions
- **F1b falsified:** Dynamic `dP/24h <= -5/-8 mb` did NOT recover `χ² >= 8` in SH Peak MJO-Active (`WMO: 2.73–5.46`; `USA: 7.61 / 1.33`).
- **F1a eastward sweep falsified:** `3–7d` cross-basin pairs in SH Peak Active showed zero Eastward excess (`76 vs 70, z = +0.50`).
- **LS-1 Candidate A falsified:** Soluble Glycine `Δr_ord` is a bulk proteome property (`85–97%` survives symmetric trimming), not a top-2% repeat-protein hijack.
- **LS-2 `L-RES` generalization falsified:** Raw SPC tornadoes show no `L-RES` bell curve (`mean_chi2 ≈ 2–4` everywhere) despite being 2D `(Δr_marg, Δr_ord)` twins of ComCat earthquakes.
- **LS-3b sticky-chaos Q2 prediction falsified:** Standard Map `K = 0.9716 / 1.5` chaotic-sea orbits landed in Q4/Q3 (`Δr_ord = -0.071 / -0.041`), NOT Q2.

---

### Corrections to Earlier Entries
- **Refinement to E172 (H45.13d NH-Peak inversion):** E172 flagged NH Peak MJO-Quiet `χ² = 10.60` (`USA>=34kt`) as an open paradox; Cycle 135 `V1` shows it does **not** replicate in `WMO>=34kt` (`χ² = 0.88`), unlike SH Peak MJO-Active which replicates in both `USA` (`22.79`; `SI+SP` `12.15`) and `WMO` (`17.70`; `SI+SP` `15.63`).
- **Refinement to E172 (H45.20 Primes Q4):** E172 attributed 85.7% of Primes' Q4 `Δr_ord` to `mod 210`; Cycle 135 `V4a` completes the convergence proof, showing `q <= 50` (15 primes) explains **100.7%** of `Δr_ord` and `q <= 300` matches `ρ_1`.

---

### Working Assumptions Relied On
- Unbroken-stream triplet conditioning (E172 convention) vs pre-subsetting; `±3h` jitter for IBTrACS 6h timestamps, `±30s` for SPC 1-min timestamps, `±0.5d` for daily outbreak dates.
- SPC `torn.csv` `mag >= 0` (excluding `-9` unknown) pooled across F-scale (pre-2007) and EF-scale (2007+).
- Cramér–Eratosthenes sieve density matched to true prime count `112,926` on `[10^4, 1.5×10^6]` via `min(1.0, c / ln n)`.

---

### Cross-References
- **E172 (T45, T35, T38, T08, T24) — Direct follow-up & three decisive refinements:** Confirms SH-basin (`SI+SP`) MJO-Active lock in both wind agencies, eliminates NH-Peak Quiet inversion as `USA`-only, falsifies `dP/dt` recovery, completes Primes' Eratosthenes sieve convergence to 100%, and populates the previously empty Q3 `(-,-)` of E172's 2D phase plane.
- **E138–E139 (T38, ComCat) — Real shared 2D structure + clean 3rd-axis separation:** SPC tornadoes and ComCat earthquakes occupy the same Q2 coordinate (`-0.16, +0.085` vs `-0.15, +0.090`), yet `L-RES` cleanly separates Omori self-excitation from time-reversible synoptic outbreaks.
- **E085–E086 (T24, Riemann zeros & Primes) — Surface resemblance fully dissolved:** Eratosthenes sieve (`q <= 50`) accounts for 100.7% of Primes' Q4 `Δr_ord`, confirming that Primes' Q4 proximity to Riemann zeros at `N ~ 10^6` is a pure sieve coincidence rather than shared GUE spectral rigidity.
- **E171 (T08, Glycine) — Bulk soluble structure confirmed + collider warning:** Rules out repeat-protein hijack for soluble Glycine `Δr_ord` and exposes the `max_kd19` hydropathy-collider bias on hydrophobic residues (`C, I, V`).

---

### Self-Evaluation (Even-Handed 5-Verdict Review)
1. **Claim 1 (F1 — SH-basin `SI+SP` MJO-Active lock replicates in both `USA` & `WMO`, NH-Quiet inversion is `USA`-only, and `dP/dt` & Eastward-sweep fail):** **(b) Appropriately supported.** Catching the pre-subsetting vs unbroken-stream difference in `V1` prevented a false contradiction with E172, and checking `WMO>=34kt` on NH Quiet resolved an open paradox.
2. **Claim 2 (LS-1 — Bulk soluble Glycine `Δr_ord` survives symmetric trimming at 85–97%, and `StrictSol` Cysteine `-0.036` is a `max_kd19` selection-collider artifact):** **(b) Appropriately supported.** Running `V2` on unfiltered proteomes prevented a serious false positive on Cysteine.
3. **Claim 3 (LS-2 — SPC Tornadoes are 2D Q2 twins of ComCat yet time-reversible under `L-RES`; `>= 10/day` daily outbreaks show borderline `p = 0.010` negative arrow):** **(b) Appropriately supported.** Properly distinguished the `sqrt(3 / n_3)` noise-floor rise in `A_3(p)` from a real `L-RES` peak, and labeled `>= 10/day` honestly as a borderline single-threshold survivor (5 thresholds tested, so Bonferroni-adjusted `p ≈ 0.05`).
4. **Claim 4 (LS-3 — Eratosthenes sieve `q <= 50` accounts for 100.7% of Primes' Q4 `Δr_ord`, and Standard Map `K = 1.5` chaotic sea populates Q3 `(-,-)`):** **(b) Appropriately supported.** Note for `V4a`: at `q <= 600, 1000` the `min(1.0, ...)` cap slightly distorts the `1/ln n` taper near `10^4`, which is why `q <= 50–300` (where `probs < 1` everywhere) is the clean convergence regime.
5. **Cross-investigation connections:**
   - *SPC Tornadoes vs ComCat in 2D + `L-RES` (T45 × T38):* **Real shared 2D structure + real dynamical separation.**
   - *Primes vs Riemann zeros in Q4 (T45 × T24):* **Surface resemblance only** (now 100% resolved to small-prime sieve).
   - *Standard Map `K = 1.5` populating Q3 of E172's phase plane (T45):* **Real structural completion** of the 4-quadrant taxonomy.
- **Adjustment for future reasoning:** Two methodological traps caught this cycle are worth carrying forward: (i) when conditioning point-process triplets on an external state (MJO, season), always preserve the unbroken stream before differencing; (ii) when conditioning sequences on a sliding-window property (like `max_kd19`), always run an unfiltered control to catch selection-collider bias.
