## E175 — 2026-12-27 (PT) — Cycle 137: Collatz `3n+1` vs `3n-1` 15σ–16σ Mirror-Image Number-Line Arrow (H45.27b), GOES Within-AR East–West Limb Confound Catch (H45.28b), 20-AA `Δr_ord` Mechanism Falsified (H45.26b), Multiplicative `d(n)` / Mertens Controls (H45.29), and Repeating FRB 20201124A Reversibility vs Crustquake Models (H45.30)

**Thread(s):** T45 (active; cross-cutting T04, T44, T36, T38, T08, T37)
**Pre-registration:** `notes/cycle137/prereg.md`
**Scripts & data:** `notes/cycle137/` (`f1_h45_27b_collatz.c`, `f1_h45_27b_collatz.py`, `f1_h45_27b_verify.py`, `f2_h45_28b_goes_lon.py`, `f3_h45_26b_aa20_mech.py`, `ls1_h45_29_arith.c`, `ls1_h45_29_arith.py`, `ls2_h45_30_frb.py`, `extra_checks.py`, `verify_cycle137.py`; primary FRB data `frb121102_arecibo.csv`, `frb20201124a_fast_bursts.txt`, `frb20201124a_fast_wait.txt`).

---

### Observations (E1 — Direct Computation)

#### 1. Survivor Follow-Up (F1) — H45.27b (T04 × T44 × T45): Collatz `3n+1` Out-of-Sample `[10^6, 10^7]` & `3n-1` Mirror-Image Sign-Reversal (ESTABLISHED)
Computing exact total stopping times `T_+(n)` (to `1`), `T_-(n)` (to attracting cycle set `{1, 5, 17}`), and cycle-free first-drop times `σ_±(n)` for all `n <= 10^7` (`f1_h45_27b_collatz.c`, 0 max-iter hits, `T_+(27)=111`):
- **Out-of-sample `3n+1` on `[10^6, 10^7]` (9,000,000 new integers):**
  - Detrended full `n` top 2% (`N=180,000`): Q2 `(-0.0624, +0.0466)`, **`χ² = 250.49, z_m = +12.26, z_t = +10.00, s_inc = +0.0065`** (`p < 10^{-50}`).
  - Detrended odd-only Syracuse top 2% (`N=90,000`): Q2 `(-0.1086, +0.0773)`, **`χ² = 78.21, z_m = +8.67, s_inc = +0.0179`**.
  - Top 0.5% `[10^6, 10^7]`: full `χ² = 57.28, z_m = +5.57`; odd `χ² = 9.94, z_m = +2.93`.
  - **Flat-density block-quantile control** (exact top 2% inside each of 90 blocks of width `10^5`, eliminating variance-growth density drift): full **`χ² = 371.42, z_m = +15.15, z_t = +11.88, s_inc = +0.0076`**; odd **`χ² = 122.24, z_m = +10.47, s_inc = +0.0187`**.
- **Decisive Sign-Reversal Test (`3n-1`) — EXACT MIRROR INVERSION:**
  - `[10^4, 10^6]` top 2%: full **`χ² = 29.17, z_m = -4.13, z_t = -3.44, s_inc = -0.0048`**; odd **`χ² = 13.95, z_m = -3.58, s_inc = -0.0224`**.
  - `[10^6, 10^7]` top 2%: full **`χ² = 367.85, z_m = -14.99, z_t = -11.96, s_inc = -0.0100`**; odd **`χ² = 156.10, z_m = -12.13, s_inc = -0.0253`**.
  - `[10^6, 10^7]` top 0.5%: full **`χ² = 189.57, z_m = -12.18`**; odd **`χ² = 112.18, z_m = -10.03, s_inc = -0.0414`**.
  - Flat-density block-quantile `[10^6, 10^7]`: full **`χ² = 407.04, z_m = -16.18, z_t = -12.05, s_inc = -0.0101`**; odd **`χ² = 145.41, z_m = -11.80, s_inc = -0.0224`**.
- **Exact algebraic & cluster-geometry mechanism (`f1_h45_27b_collatz.py`, `f1_h45_27b_verify.py`, `verify_cycle137.py`):**
  - Exact coalescence ties verified on `k=1..999,999`: `T_+(8k+4) == T_+(8k+5)` for `999,999/999,999` (100%); `T_-(8k+3) == T_-(8k+4)` for `999,997/999,999` (exact for all `k >= 3`; `k=1,2` hit the `5`-cycle early).
  - Gap-transition asymmetries invert sign term-by-term between `3n+1` and `3n-1` on `[10^6, 10^7]` full top 2%: `g=3` (`z = -23.95` vs `+22.15`), `g=4` (`+13.44` vs `-11.92`), `g=5` (`-10.25` vs `+8.78`), `g=8` (`+12.42` vs `-12.89`).
  - Within-cluster center-of-mass (`odd [10^6, 10^7]`, clusters separated by `gap > 20`, size `>=4`):
    - `3n+1` (`5,790` clusters): **left-dense** (`mean(CoM - 0.5) = -0.0144`, `3,180` left-dense vs `2,373` right-dense, **`z = +10.83`**).
    - `3n-1` (`5,788` clusters): **right-dense** (`mean(CoM - 0.5) = +0.0184`, `2,320` left-dense vs `3,228` right-dense, **`z = -12.19`**).
  - `L-RES` thinning on odd `[10^6, 10^7]` decays monotonically from `p=1.0` (`χ²=78.21 / 156.10`) to `p=0.5` (`36.38 / 58.13`) to `p=0.25` (`8.15 / 22.62`).
  - **Cycle-free first-drop control `σ(n)`:** lands in **Q4 `(+0.052, -0.004)`** rather than Q2, with weak/inconsistent arrow (`3n+1` `[10^6, 10^7]` odd `z_m = +3.13`; `3n-1` `z_m = -0.54`).

#### 2. Survivor Follow-Up (F2) — H45.28b (T36 × T38 × T45): GOES XRS Within-AR Limb-Foreshortening & East–West Control (PARTIAL CONFOUND CAUGHT)
Parsing heliographic longitudes from NOAA GOES XRS 1996–2016 (`36,541` flares, `19,592` with AR across `2,282` ARs, `15,530` with heliographic longitude; `f2_h45_28b_goes_lon.py`):
- **Central meridian (`|lon| <= 45°`, symmetric foreshortening):**
  - `>=A` (`649` ARs, `n_3 = 5,551`): `χ² = 6.60, z_m = +1.98, s_inc = +0.0114`, `med_g 3.68h -> 4.40h` (`|lon| <= 35°`: `χ² = 3.54, z_m = +1.58, med_g 3.58h -> 4.28h`).
  - `>=C1.0` (`505` ARs, `n_3 = 4,008`): `χ² = 7.51, z_m = +1.88, s_inc = +0.0126`, `med_g 3.88h -> 4.97h`.
  - Scale split inside `|lon| <= 45°`: `>=24h` triplet sum (`n_3 = 1,898`) gives **`χ² = 9.04, z_m = +1.73, s_inc = +0.0313`** vs `<6h` (`n_3 = 1,083`) **`χ² = 1.20, z_m = -0.53`**.
- **East vs West hemisphere split (revealing the rotational visibility confound):**
  - **East hemisphere `[-60°, 0°]`** (improving visibility): `>=A` `χ² = 0.95, z_m = +0.46, s_inc = +0.0048`; `>=C1.0` `χ² = 0.93, z_m = -0.14, s_inc = +0.0004`; `>=24h` sum `z_m = -1.39, s_inc = -0.0042`.
  - **West hemisphere `[0°, +60°]`** (worsening visibility): `>=A` `χ² = 4.27, z_m = +1.78, s_inc = +0.0219`; `>=C1.0` **`χ² = 8.75, z_m = +2.65, s_inc = +0.0355`**; `>=24h` sum `z_m = +1.98, s_inc = +0.0476`.

#### 3. Survivor Follow-Up (F3) — H45.26b (T08 × T45): 20-AA `Δr_ord` Two-Mechanism Hypothesis FALSIFIED
Testing `Fano30` (30-aa intra-protein window Fano factor) + `DyadEx` (isolated `gap <= 5` dyad excess flanked by `gap > 10`) across *E. coli* (`4,112` proteins), *B. subtilis* (`4,022`), and *M. jannaschii* (`1,766`) (`f3_h45_26b_aa20_mech.py`):
- **P1 FALSIFIED (`R² > 0.65` failed in all 3):** `R² = 0.378` (*E. coli*: `r(Fano30)=+0.020, r(DyadEx)=-0.519`), `0.523` (*B. subtilis*: `+0.233, -0.409`), `0.322` (*M. jannaschii*: `+0.385, -0.176`).
- **P2 FALSIFIED (`>60%` Cysteine reduction failed in 2/3):** Collapsing `C` pairs with `gap <= 5` reduced `|Δr_ord(C)|` by `68.3%` in *B. subtilis* (`-0.00224 -> +0.00071`), only `12.5%` in *E. coli* (`-0.00918 -> -0.00803`), and **increased** negativity by `69.4%` in *M. jannaschii* (`-0.00713 -> -0.01208`).
- **Sharp counter-pattern:** `G` has sub-Poisson `Fano30 = 0.956–0.998` yet the highest `Δr_ord` (`+0.0073..+0.0091`), whereas `C` has the highest `Fano30 = 1.110–1.275` yet the lowest `Δr_ord`.

#### 4. Bold Long Shot 1 (LS-1) — H45.29 (T04 × T45): Multiplicative Number Theory Controls — Divisor Function `d(n)` & Mertens `M(n)`
Using `ls1_h45_29_arith.c`, `ls1_h45_29_arith.py`, `extra_checks.py` (`M(10^7) = 1,037`, `12,546` zeros of `M(n)`, `d(720)=30`):
- **Divisor function `d(n)` top-2% exceedances on `[10^4, 10^6]`:**
  - Detrended full `n` (`N=19,800`): **`(+0.1197, +0.0018)`**, strictly reversible **`χ² = 2.23, z_m = -1.07, s_inc = -0.0030`** (top 0.5%: `χ² = 7.03, z_m = -1.83`).
  - Detrended odd `m` (`N=9,900`): **`(+0.0927, -0.0065)`**, strictly reversible **`χ² = 1.15, z_m = +0.84, s_inc = +0.0070`**.
- **Mertens `M(n) == 0` zero-crossings on `[1, 10^7]` (`N = 12,546`):**
  - Raw `M(n) == 0`: **`(+0.0244, -0.0389)`** (Q4!), strictly reversible `χ² = 0.18, z_m = -0.19` — contrasting with a 1D symmetric random walk (`+0.0672, +0.0027, χ² = 0.19`).
  - **Excursion mechanism confirmed (`extra_checks.py`):** Removing `gap == 1` flat stalls caused by non-squarefree `μ(n) = 0` integers collapses `Δr_ord` from `-0.0388` to **`+0.0030`** (`n = 8,765`, `χ² = 4.54, z_m = -1.25`), matching the 1D random walk (`+0.0027`).

#### 5. Bold Long Shot 2 (LS-2) — H45.30 (Astrophysics × T45): Repeating Fast Radio Bursts in 2+1D — Magnetar Crustquakes (Omori) vs Solar-Flare Piecewise-Poisson
Using two independent primary repeating-FRB catalogs across two telescopes (`ls2_h45_30_frb.py`, `extra_checks.py`, `verify_cycle137.py`):
- **FAST FRB 20201124A (Xu et al. 2022 *Nature*, `N = 1,863` bursts, 89 continuous sessions with `gap > 30 min` split):**
  - Within-session raw (`min_sep = 0s, n_3 = 1,575`): **Q2 `(-0.0698, +0.0098)`**, strictly time-reversible **`χ² = 3.98, z_m = +1.05, s_inc = +0.0168`**.
  - Distinct bursts (`min_sep = 0.1s / 1.0s`, removing multi-component sub-bursts): `(-0.0177, +0.0129)` / `(-0.0019, +0.0136)`, **`χ² = 4.91 / 6.16, z_m = +1.62 / +1.64, s_inc = +0.0250 / +0.0262`**.
  - **Bright-burst controls (`min_sep = 1.0s`):** `SNR >= 15` (`N = 1,542, n_3 = 1,123`): **`χ² = 1.22, z_m = -0.42, s_inc = -0.0166`**; `SNR >= 30` (`N = 1,103, n_3 = 750`): **`χ² = 1.07, z_m = -0.69, s_inc = -0.0231`**.
  - **`L-RES` blind thinning (`sep >= 1s`, 50 reps):** `p = 0.50` **`mean χ² = 3.26`** (`z_m = +0.40`); `p = 0.25` **`2.00`** (`+0.12`); `p = 0.10` **`2.63`** (`+0.41`).
  - **Independent check on authors' published `WaitingTime.txt` (`n = 1,745`):** raw Q2 `(-0.0802, +0.0253), χ² = 4.05, z_m = +1.04`; `>= 1s` (`n = 1,568`): `(-0.0135, +0.0296), χ² = 6.00, z_m = +1.49`.
- **Arecibo FRB 121102 (Aggarwal et al. 2021 *ApJ*, `N = 144` sub-bursts, 2 sessions, small-N):**
  - Raw (`n_3 = 138`): `(-0.0764, -0.0025), χ² = 1.69, z_m = +0.93`; `sep >= 1s` (`n_3 = 117`): `(+0.0372, -0.0027), χ² = 4.85, z_m = +1.98`; `L-RES p = 0.50 / 0.25`: `mean χ² = 4.56 / 2.28`.

---

### Retrieved Information (Primary Sources)
- **Xu et al. (2022) *Nature* 609, 685** — FAST FRB 20201124A primary burst table (`1,863` bursts, April–May 2021, MJD 59307.33–59360.18) and waiting-time table via Figshare dataset [19688845](https://figshare.com/articles/dataset/Burst_Information_waiting_time/19688845) (`FRB20201124A_FAST_2021AprMay_burstInfo.txt`, `WaitingTime.txt`) [E2].
- **Aggarwal et al. (2021) *ApJ* 923, 27** (DOI `10.3847/1538-4357/ac2577`) — Arecibo FRB 121102 barycentric burst catalog via [thepetabyteproject/FRB121102](https://github.com/thepetabyteproject/FRB121102/blob/master/data/all_bursts_bary.csv) [E2].
- **Totani & Tsuzuki (2023) *MNRAS* 526, 2795** — Proposed magnetar crustquake (earthquake-like Omori) origin of repeating FRB clustering based on 2-point correlation functions `ξ(Δt)` (referenced as background hypothesis to test against 3-point time-reversal symmetry) [E3].

---

### Derivations & Deductions
1. **Algebraic Mirror Theorem for `3n+1` vs `3n-1` [E1/Deductive]:** Under spatial reflection `n -> -n`, the Collatz map `T_+(n) = (3n+1)/2^k` satisfies `-T_+(-n) = (3n-1)/2^k = T_-(n)`. Therefore every finite `2^k`-adic parity tree and coalescence cluster of `3n+1` maps bijectively onto the spatially reflected cluster of `3n-1`, strictly inverting all odd-parity time-reversal statistics (`z_m, z_t, s_inc`, and cluster center-of-mass skewness `CoM - 0.5`). The empirical `+15.15σ` vs `-16.18σ` mirror inversion on `[10^6, 10^7]` is the exact statistical realization of this conjugacy.
2. **Mertens `M(n) == 0` Q4 Mechanism [E1/Deductive]:** Because `μ(n) = 0` on non-squarefree integers (density `1 - 6/π² ≈ 0.392`), whenever `M(n) = 0` and `n+1` is non-squarefree, `M(n+1) = 0` creates a `gap = 1` stall flanked by heavy-tailed excursion gaps, generating `(long, 1, long)` alternation (`Δr_ord = -0.0388`). Collapsing `gap = 1` stalls recovers renewal-like `Δr_ord = +0.0030`.

---

### Inferences, Hypotheses & Speculation
- **Inference (E1, high confidence):** The Collatz number-line arrow (H45.27b) is a genuine, large-scale (`15σ–16σ` on `[10^6, 10^7]`) algebraic asymmetry of `2^k`-adic trajectory coalescence — NOT a logarithmic density-drift artifact (survives flat-density block-quantile detrending), NOT a generic arithmetic-exceedance artifact (`d(n)` is strictly reversible `χ² = 1.15–2.23`), and NOT an initial-parity artifact (`σ(n)` lands in Q4 with weak/inconsistent arrow).
- **Inference (E1, moderate–high confidence):** On the largest homogeneous repeating-FRB sample (`FRB 20201124A, N=1,863`), within-session burst timing is strictly time-reversible (especially for bright bursts `SNR >= 15/30`, `χ² = 1.07–1.22`, and under `L-RES`, `mean χ² = 2.00–3.26`), placing repeating FRBs alongside **GOES Solar Flares** (piecewise-Poisson / symmetric rate envelope) rather than **ComCat Earthquakes** (Omori aftershock cascades) in the 2+1D taxonomy.
- **Speculation (labeled as speculation):** Because Totani & Tsuzuki (2023) relied on *symmetric* 2-point correlations `ξ(Δt)` (which cannot distinguish Omori aftershocks from symmetric Q2 rate envelopes, just as ComCat and SPC Tornadoes are 2D Q2 twins in E173), repeating FRBs may exhibit strong 2-point clustering purely from a symmetric magnetospheric activity envelope (like solar flares) without causal aftershock triggering. Testing FAST FRB 20121102A (`1,652` bursts, Li et al. 2021) and FRB 20220912A (`1,076` bursts, Zhang et al. 2023) will test whether reversibility holds across all hyper-active repeaters.

---

### Contradictions & Corrections to Earlier Entries
- **Refinement / Partial Correction to E174 Claim 5 (H45.28 GOES Within-AR arrow):** E174 reported a `χ² = 16.00, z_m = +3.58` Within-AR `>=24h` decay arrow and flagged rotational limb foreshortening as an untested confound. F2 (H45.28b) confirms that **East-to-West rotational visibility asymmetry IS a real partial confound**: West hemisphere `[0°, +60°]` carries `z_m = +2.65` (`>=C1.0`) while East hemisphere `[-60°, 0°]` is flat (`z_m = -0.14`). Inside the symmetric central meridian (`|lon| <= 45°`), a modest positive residual survives (`χ² = 6.60–9.04, z_m = +1.73..+1.98, med_g 3.68h -> 4.40h`), consistent with modest intrinsic AR decay + West-limb visibility loss rather than pure intrinsic decay alone.

---

### Unknowns & Working Assumptions Relied On
- **Unknowns:** (1) What sequence/structural mechanism drives the 3.5-Gyr conserved 20-AA `Δr_ord` hierarchy (H45.26) now that `P_turn`, `|KD|`, volume, TOP-IDP, `Fano30`, and `gap <= 5` dyad excess have all failed to explain it? (2) Does FAST FRB 20121102A (Li et al. 2021, 1,652 bursts) replicate FRB 20201124A's strict within-session reversibility? (3) In Collatz `3n+1`, does the left-dense cluster asymmetry `mean(CoM - 0.5) = -0.0144` persist as `n -> ∞` or decay as `O(1/ln n)`?
- **Working assumptions:** Session splitting at `gap > 30 min` isolates continuous FAST/Arecibo tracks without artificial window-edge gaps (cross-checked against Xu et al.'s own `WaitingTime.txt`, which gave virtually identical `χ² = 4.05` vs `3.98`); GOES heliographic longitudes in columns 28–35 accurately represent flare disk position.

---

### Cross-References
- **E174 (Cycle 136):** Directly resolves all 3 E174 follow-ups: establishes H45.27 (Collatz `3n+1` vs `3n-1` `15σ–16σ` mirror arrow), refines/corrects H45.28 (GOES East–West limb confound catch), and falsifies the proposed H45.26b mechanism.
- **E173 & E172 (Cycles 135 & 134):** Extends the 2+1D `(Δr_marg, Δr_ord, L-RES)` separation of **ComCat Earthquakes** (Q2 + Omori arrow) vs **GOES Solar Flares / SPC Tornadoes** (Q2 + reversible) to **Repeating Fast Radio Bursts (FRB 20201124A)** — placing FRBs in the Solar-Flare reversible class. Also extends the E173 Primes Q4 Eratosthenes control to multiplicative `d(n)` and Mertens `M(n)`.
- **E169 (Cycle 131, `L-SUPER` / `L-RES`):** `L-RES` thinning confirms FRB 20201124A is reversible across all thinning fractions (`p = 1.0..0.1`), ruling out dense-burst hiding of an Omori arrow.

---

### Self-Evaluation (Even-Handed Check)
1. **Claim 1 (F1 — Collatz `3n+1` vs `3n-1` `15σ–16σ` mirror-image number-line arrow & algebraic conjugacy):** **(b) Appropriately supported.** Out-of-sample `[10^6, 10^7]` replication, flat-density block-quantile control, exact `3n-1` sign-reversal across every metric (`z_m, z_t, s_inc`, gap transitions, cluster CoM), multiplicative `d(n)` null control, and exact `n -> -n` conjugacy all agree without gaps.
2. **Claim 2 (F2 — GOES Within-AR `>=24h` arrow is a combination of West-limb visibility loss and modest central-meridian intrinsic decay):** **(b) Appropriately supported.** Splitting `[-60°, 0°]` vs `[0°, +60°]` vs `|lon| <= 45°` cleanly exposed the confound while preserving the modest central-meridian residual (`z_m = +1.73..+1.98`, borderline `p ~ 0.03–0.05`), properly downgrading E174's stronger claim.
3. **Claim 3 (F3 — 20-AA `Δr_ord` two-mechanism hypothesis falsified):** **(b) Appropriately supported.** Both pre-registered thresholds (`R² > 0.65`, `>60%` Cysteine reduction across all 3 proteomes) cleanly failed and are recorded plainly.
4. **Claim 4 (LS-1 — `d(n)` is strictly reversible and Mertens `M(n)==0` Q4 `Δr_ord = -0.0388` is 100% explained by `μ(n)=0` `gap=1` stalls):** **(b) Appropriately supported.** Exact ablation (`-0.0388 -> +0.0030`) matched the 1D random-walk control (`+0.0027`).
5. **Claim 5 (LS-2 — FAST FRB 20201124A is time-reversible like Solar Flares rather than Omori-asymmetric like Earthquakes):** **(d) One important caveat / next test to note:** This tests *one* hyper-active repeater (`FRB 20201124A, N=1,863`; Arecibo `FRB 121102` was small-N `144`), and tests 3-point *time-reversal asymmetry* rather than symmetric 2-point `ξ(Δt)` — so while it strongly challenges an Omori aftershock arrow in FRB 20201124A, generalizing to *all* repeating FRBs requires testing FAST `FRB 20121102A` (1,652 bursts) and `FRB 20220912A` (1,076 bursts).
6. **Cross-investigation connections:**
   - *FRB 20201124A ↔ GOES Solar Flares / SPC Tornadoes vs ComCat Earthquakes (E172–E174):* **Real shared structure** (Q2 clustering + strict `L-RES` time-reversibility separating symmetric rate envelopes from causal Omori triggering).
   - *Collatz `3n+1` left-dense clusters ↔ Omori bursts:* **Shared statistical geometry** (left-dense clusters producing positive `z_m`), but **surface resemblance only** in mechanism (deterministic `2^k`-adic conjugacy vs stochastic stress-transfer triggering).
   - *Mertens `μ(n)=0` `gap=1` stalls ↔ Cysteine `CxxC` dyads:* **Real shared mathematical mechanism** (isolated short-gap runs flanked by long excursions generating negative `Δr_ord`).
- **Adjustment for future reasoning:** None needed beyond continuing the habit of testing the exact confound flagged by the prior cycle's self-evaluation (which immediately caught the GOES East–West limb confound this cycle).
