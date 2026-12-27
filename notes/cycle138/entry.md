## E176 — 2026-12-27 (PT) — Cycle 138: All Three Landmark FAST Repeating FRBs Strictly Time-Reversible in Unmarked & Marked Energy Cascades (H45.30b Established; GOES -11.2σ Obscuration Catch), 20-AA `Δr_ord` Markov-1 Falsified & Cracked by Short-Gap Persistence (H45.31), Magnetospheric `ap` Intra-Storm Arrow Turning On at Earth (H45.32 Survivor), and Financial Market Waiting-Time Reversibility vs VIX Sawtooth Decoupling (H45.33)

**Thread(s):** T45 (active; cross-cutting T36, T38, T08, T37, Econophysics)
**Pre-registration:** `notes/cycle138/prereg.md`
**Scripts & data:** `notes/cycle138/` (`f1_h45_30b_frb_all3.py`, `ls1_h45_31_aa20_markov.py`, `ls2_h45_32_gfz_ap.py`, `ls3_h45_33_markets.py`, `verify_and_checks.py`; primary datasets `li2021_src/ms-nat-current211014.tex`, `frb20220912a_vizier.tsv`, `gfz_kp_ap_1932.txt`, `fred_nasdaqcom.csv`, `fred_vixcls.csv`; reused `notes/cycle137/frb20201124a_fast_bursts.txt`, `notes/cycle100/glob_20*.csv`, `notes/cycle136/goes/`, and prokaryote proteomes from `cycle126/127`).

---

### Observations (E1 — Direct Computation)

#### 1. Survivor Follow-Up (F1) — H45.30b (T45 × T36 × T38): All Three Landmark FAST Repeaters (`N = 4,591` bursts) vs ComCat Earthquakes & GOES Solar Flares (ESTABLISHED)
Using exact primary tables for all three FAST repeating FRBs (`f1_h45_30b_frb_all3.py`, `verify_and_checks.py`; 0 rows dropped):
- **FAST FRB 20121102A** (Li et al. 2021, *Nature* 598, 267–271; `N = 1,652` bursts, 41 sessions):
  - Unmarked 3-point motifs: `min_sep = 0.0 s` (`n3 = 1,536`, `dmarg = -0.1285, dord = -0.0094`, **`χ² = 1.68, z_m = +0.69`**); `0.1 s` (`χ² = 0.52, z_m = +0.45`); `1.0 s` (`dmarg = +0.0059, dord = +0.0089`, **`χ² = 1.73, z_m = +0.97`**).
  - Energy cuts (`ms = 1.0 s`): `E >= Q50` `χ² = 2.99 (z_m = -1.29)`; `E >= Q75` `χ² = 1.73 (z_m = -1.11)`. `L-RES` thinning (50 reps): `p = 0.50` `mean χ² = 3.30 (z_m = -0.18)`; `p = 0.25` `2.87 (-0.02)`.
  - Bimodal timescale splits (`<1 s, >=1 s, <10 s, >=10 s, <30 s, >=30 s`): all reversible (`χ² = 0.60–4.29`, `|z_m| <= 1.62`).
  - Marked energy asymmetry: `M1 (dt_after < dt_before)` around top-20%/top-10% bursts: `z = -0.56 / +0.79` (`ms=0`), `+0.53 / +1.26` (`ms=1s`). `M2 (E_{i+1} < E_i)` at `dt < 10 s`: `+1.98` (`ms=0`, sub-burst envelope) collapsing to `-0.55` (`ms=1s`).
- **FAST FRB 20220912A** (Zhang et al. 2023, *ApJ* 955, 142; VizieR `J/ApJ/955/142/table1`; `N = 1,076` bursts, 17 sessions):
  - Unmarked 3-point motifs: `0.0 s` (`n3 = 1,024`, `dmarg = -0.0855, dord = +0.0178`, **`χ² = 1.26, z_m = +0.37`**); `0.1 s` (`χ² = 0.23, z_m = -0.11`); `1.0 s` (`dmarg = +0.0319, dord = +0.0076`, **`χ² = 0.85, z_m = -0.54`**).
  - Energy cuts: `Q50` `χ² = 2.97`; `Q75` `1.05`. `L-RES`: `p = 0.50` `mean χ² = 2.52`; `p = 0.25` `2.13`. All timescale splits reversible (`χ² = 0.57–4.45`, `|z_m| <= 1.41`).
  - Marked energy asymmetry: `M1` top-20%/top-10% `z = -0.28 / +0.10` (`ms=0`), `-0.14 / +0.57` (`ms=1s`); `M2 (dt < 10 s)` `-0.14` (`ms=0`), `-0.17` (`ms=1s`).
- **FAST FRB 20201124A** (Xu et al. 2022, *Nature* 609, 685; `N = 1,863` bursts, 99 sessions):
  - Unmarked 3-point motifs: `0.0 s` `χ² = 3.98 (z_m = +1.05)`; `1.0 s` `χ² = 6.16 (z_m = +1.64)`; `L-RES` `2.35–2.51`; all timescale splits `χ² = 1.07–3.67`.
  - Marked energy asymmetry: `M1` top-20%/top-10% `z = -0.05 / +0.76` (`ms=0`), `+0.11 / -0.07` (`ms=1s`); `M2 (dt < 10 s)` `-2.25` (`ms=0`), `-1.63` (`ms=1s`).
- **Pooled 3-Repeater Meta-Test (`N = 4,591` bursts):**
  - `ms = 0.0 s` (`n3 = 4,135`): **`χ² = 6.49, z_m = +1.25`** | `M1(top 20%): z = -0.51 (n=867)` | `M1(top 10%): z = +1.00 (n=441)` | `M2(dt<10s): z = +0.06 (n=1,242)`.
  - `ms = 0.1 s` (`n3 = 3,553`): **`χ² = 3.01, z_m = +1.22`** | `M1(top 20%/10%): +0.62 / +1.51` | `M2: -0.39`.
  - `ms = 1.0 s` (`n3 = 3,417`): **`χ² = 3.55, z_m = +1.35`** | `M1(top 20%/10%): +0.31 / +0.99` | `M2: -1.14`.
- **Positive Control — ComCat Global `M >= 4.5` Earthquakes (`N = 181,682`):**
  - Even under global superposition (where `L-SUPER` suppresses unmarked `χ²` to `1.40`, though `E >= Q75` still hits `χ² = 12.69, z_m = +3.21`), **marked mainshock→aftershock asymmetry explodes**: `M1` top-20% **`z = +5.10`** (`n = 46,521`, `med_log10 = -0.023`), top-10% **`z = +7.71`** (`n = 21,007`, `med_log10 = -0.052`); `M2 (dt < 1 h)` **`z = +6.43`** (`n = 92,247`).
- **Comparison Control — GOES XRS Solar Flares (`1996–2016, N = 36,531`) & Obscuration Catch:**
  - Raw full-disk marked `M1` gave a huge *negative* asymmetry: top-20% `z = -9.50`, top-10% `z = -11.16`, `M2 (dt < 6 h) z = -4.51`.
  - **Confound check (`verify_and_checks.py` §1):** Requiring both adjacent gaps `> T_min` collapses the full-disk `M1` signal monotonically: All flares `dt>0h: -9.50 -> dt>1h: -4.59 -> dt>2h: -2.46 -> dt>6h: +0.53`; `>=C1.0`: `-8.77 -> -4.54 -> -2.31 -> +0.37`; `>=C5.0`: `-3.12 -> -1.94 -> -1.76 -> -0.91`. Thus the `-9.5σ / -11.2σ` signal is primarily **GOES soft X-ray decay-tail obscuration** (elevated post-flare background masking small flares for ~1–2 h). Notably, `>= M1.0` retains a mild negative residual (`dt>0h: -3.12, dt>6h: -2.82, n=244`).

#### 2. Bold Long Shot 1 (LS-1) — H45.31 (T08 × T45): 20-AA `Δr_ord` Markov-1 Null Falsified & Cracked by Short-Gap Persistence
On unfiltered *E. coli* (`4,112`), *B. subtilis* (`4,022`), and *M. jannaschii* (`1,766`) proteomes (`ls1_h45_31_aa20_markov.py`, `verify_and_checks.py` §4):
- **H45.31a (Markov-1 dipeptide null) DECISIVELY FALSIFIED:** Synthetic proteomes matching each organism's exact `20 × 20` dipeptide transition matrix and protein-length distribution correlate *negatively* with observed 20-AA `Δr_ord`: *E. coli* **`r = -0.435`**, *B. subtilis* **`r = -0.197`**, *M. jannaschii* **`r = -0.286`** (per-protein i.i.d. shuffle: `r = +0.030, -0.245, +0.234`).
- **Additive gap-pair decomposition of `Δr_ord`** into `SS (g_i<=5, g_{i+1}<=5)`, `SL (mixed)`, and `LL (both >5)`:
  - `SS` variance share: **`+62.5%`** (*E. coli*, `r = +0.921`), **`+71.1%`** (*B. subtilis*, `r = +0.820`), **`+62.4%`** (*M. jannaschii*, `r = +0.784`).
  - `LL` variance share: **`+58.0%`** (`r = +0.914`), **`+54.1%`** (`r = +0.854`), **`+57.7%`** (`r = +0.869`).
  - `SL` variance share: **`-20.4%`**, **`-25.2%`**, **`-20.1%`** (`r = -0.761, -0.699, -0.544`).
- **Single-parameter sequence predictor:** Excess adjacent short-gap persistence `excess_adjacent_SS<=5` (observed minus exact within-protein hypergeometric expectation of consecutive `g <= 5` pairs) alone explains **`R² = 0.788` (*E. coli*, `r = +0.888`), `R² = 0.709` (*B. subtilis*, `r = +0.842`), and `R² = 0.658` (*M. jannaschii*, `r = +0.811`)** — far outperforming E175's failed 2-feature Fano30+dyad model (`R² = 0.32–0.52`). Exact equal-gap excess (`g_i == g_{i+1}`) also correlates strongly (`r = +0.889, +0.634, +0.605`).

#### 3. Bold Long Shot 2 (LS-2) — H45.32 (T45 × T36 × T38): GFZ 3-Hourly Geomagnetic Storms (`ap`, 1932–2026) — SURVIVOR
On 95 years of primary GFZ Niemegk 3-hourly `ap` (`N = 277,552` intervals; `ls2_h45_32_gfz_ap.py`, `verify_and_checks.py` §2):
- **P1 (Raw intra-storm exceedances) PASSED:**
  - `ap >= 48 nT` (`N = 13,458`): **`χ² = 34.79, z_m = +5.03, s_inc = +0.0281`** | `M1 z = +3.36` | `M2(3h decay) z = +3.90`.
  - `ap >= 80 nT` (`N = 4,639`): **`χ² = 12.54, z_m = +2.96`** | `M1 z = +2.76` | `M2(3h decay) z = +3.35`.
  - `ap >= 111 nT` (`N = 2,297`): `χ² = 7.88, z_m = +2.27` | `M1 z = +3.12` | `M2 z = +1.49`.
  - **Split-half out-of-sample replication (`ap >= 48`):** `1932–1978` (`N = 7,783`): **`χ² = 26.27, z_m = +4.56 | M1 +2.15 | M2 +2.77`**; `1979–2026` (`N = 5,675`): **`χ² = 10.62, z_m = +2.44 | M1 +2.67 | M2 +2.75`**.
- **P2 (Declustered distinct storm peaks, sep `>= 24 h` or `>= 72 h`) PASSED:**
  - `ap >= 48` (`>= 24 h / >= 72 h`): **`χ² = 1.57 / 1.05`** (`z_m = -1.08 / +0.82`, `M1 = +1.12 / +0.32`).
  - `ap >= 80` (`>= 24 h / >= 72 h`): `χ² = 5.51 / 2.99` (`z_m = +1.99 / +0.91`, `M1 = -0.46 / -1.11`).
  - `ap >= 111` (`>= 24 h / >= 72 h`): `χ² = 2.02 / 0.41` (`z_m = +0.48 / -0.19`, `M1 = -1.54 / -0.52`).

#### 4. Bold Long Shot 3 (LS-3) — H45.33 (T45 × Econophysics): Financial Market Crashes & Volatility (`NASDAQCOM` 1971–2026, `VIXCLS` 1990–2026)
On primary FRED daily series (`ls3_h45_33_markets.py`):
- **P1 (Unmarked 3-point waiting-time reversibility):** All 14 thresholds across `NASDAQCOM` (`N = 14,090` trading days: `|r|` top 5%/2%/1%, Crash bottom 5%/2%/1%, Rally top 5%/2%) and `VIXCLS` (`N = 9,345` days: `VIX >= 25/30/35/40`, `dVIX >= +3/+5`) are **strictly time-reversible** (**`χ² = 0.46–5.33`**, all `|z_m| <= 1.94`), despite extreme Q2 clustering (`dord = +0.055` to `+0.122` on `NASDAQCOM`).
- **P2 (Marked vs Continuous Amplitude Decoupling):**
  - `NASDAQCOM` daily crashes (`bottom 5%/2%/1%`) show **no** Omori marked arrow (`M1 z = -1.91, -1.13, -1.22`; `M2 z = +0.61, +0.09, +0.50`). *(Post-hoc note: Rally top 2% shows `M1 z = +3.05, N=282`, unverified out-of-sample.)*
  - Conversely, **continuous daily `VIXCLS`** exhibits a strong **fast-spike / slow-decay sawtooth arrow**: `4,949` down-days vs `4,345` up-days (**`z_down = +6.27`**), big jumps `|dVIX| >= 3` are `+297` up vs `-209` down (**`z_up = +3.91`**), and `M2 (VIX_{t+1} < VIX_t | dt <= 5 d)` on `VIX >= 25` is **`z = +3.35`**.

---

### Retrieved Information (E2/E3)
- **FAST FRB 20121102A (Li et al. 2021, *Nature* 598, 267–271; `N = 1,652` bursts):** primary LaTeX burst table extracted from arXiv source `https://arxiv.org/e-print/2107.08205` (`ms-nat-current211014.tex`). (E2)
- **FAST FRB 20220912A (Zhang et al. 2023, *ApJ* 955, 142; `N = 1,076` bursts):** primary table retrieved from VizieR `https://vizier.cfa.harvard.edu/viz-bin/asu-tsv?-source=J/ApJ/955/142/table1&-out.max=unlimited`. (E2)
- **FAST FRB 20201124A (Xu et al. 2022, *Nature* 609, 685–688; `N = 1,863` bursts):** reused primary table `notes/cycle137/frb20201124a_fast_bursts.txt`. (E2)
- **GFZ Niemegk 3-hourly `Kp/ap` index (1932–2026):** primary CC BY 4.0 dataset retrieved from `https://kp.gfz-potsdam.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt` (Matzka et al. 2021). (E2)
- **FRED Daily `NASDAQCOM` (1971–2026) and `VIXCLS` (1990–2026):** retrieved from `https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM` and `https://fred.stlouisfed.org/graph/fredgraph.csv?id=VIXCLS`. (E2)
- **Context (E2/E3):** Totani & Tsuzuki (2023, *MNRAS*) argued from symmetric 2-point correlation functions that repeating FRBs trigger aftershocks resembling earthquakes rather than solar flares; Lillo & Mantegna (2003, *Phys. Rev. E*) argued financial volatility after crashes obeys an Omori power-law decay.

---

### Derivations and Deductions
1. **Why 2-point correlation functions cannot separate Omori triggering from symmetric envelopes:** Any symmetric 2-point function `ξ(Δt)` is invariant under time reversal `t -> -t`. Both an asymmetric causal Omori/ETAS cascade and a time-symmetric rate-modulated Poisson/Cox envelope produce power-law 2-point clustering (`Q2`). Only 3-point waiting-time order motifs (`χ², z_m`) and marked energy-vs-gap asymmetries (`M1, M2`) break `t -> -t` symmetry.
2. **Additive variance-share identity for `Δr_ord`:** Partitioning consecutive gap pairs into `SS (<=5, <=5)`, `SL`, and `LL (>5, >5)` decomposes `Δr_ord = Δ_SS + Δ_SL + Δ_LL` exactly. Positive `Δ_SS` and `Δ_LL` with negative `Δ_SL` is the exact mathematical signature of **local gap-regime persistence** (multi-residue `>= 3` runs of short gaps separated by runs of long gaps), whereas negative `Δ_SS` with positive `Δ_SL` is the signature of **isolated short-gap dyads / consecutive-short-gap repulsion**.

---

### Inferences
1. **Repeating FRBs (H45.30b — high confidence, E1+E2):** Across all three landmark FAST repeaters (`N = 4,591` bursts), both unmarked waiting times and marked fluence cascades are strictly time-reversible. Moreover, merging `< 1 s` sub-bursts shifts `dmarg` from negative to near-zero (`+0.0006` to `+0.0319`), showing that heavy-tailed burstiness resides mainly in `< 1 s` sub-burst structure while inter-burst times are near-Poisson/gently modulated and time-symmetric. This directly challenges earthquake-like Omori aftershock models of repeating FRBs.
2. **Sun→Earth Magnetospheric Arrow Boundary (H45.32 — high confidence, E1+E2):** The time-reversal arrow is absent in full-disk solar flares (E174) and absent in inter-storm CME/CIR arrival peaks (`sep >= 24–72 h`, `χ² = 0.41–2.99`), and **turns ON specifically inside Earth's magnetosphere during intra-storm ring-current dissipation** (`ap >= 48 nT`, `χ² = 34.79, z_m = +5.03`, replicating in both 1932–1978 and 1979–2026).
3. **20-AA `Δr_ord` Mechanism (H45.31 — moderate-to-high confidence, E1):** The 3.5-Gyr conserved 20-AA `Δr_ord` hierarchy is NOT a 1st-order Markov dipeptide effect; 66–79% of its variance across Bacteria and Archaea is explained by a single multi-residue structural statistic — **excess consecutive short-gap persistence (`SS <= 5 aa`)**, separating run-forming residues (`G, A, P, Q`) from consecutive-short-gap-avoiding residues (`C, I, V, L`).
4. **Financial Volatility Decoupling (H45.33 — moderate confidence, E1):** Daily equity return extremes (`NASDAQCOM`) show massive Q2 clustering yet strictly reversible waiting times and no marked crash-aftershock arrow, even while continuous `VIX` shows a strong `6.3σ` fast-spike / slow-decay sawtooth arrow — demonstrating that continuous-amplitude asymmetry does not automatically induce a point-process waiting-time arrow.

---

### Hypotheses
- **H45.30b (ESTABLISHED):** Hyper-active repeating FRBs are time-reversible in both unmarked 3-point waiting-time motifs and marked fluence-gap cascades, incompatible with Omori/Båth crustquake triggering at the detected burst level.
- **H45.31b (ACTIVE):** The remaining 21–34% unexplained variance of the 3.5-Gyr 20-AA `Δr_ord` profile (notably `Q`'s large `LL` term in *M. jannaschii*) comes from multi-domain / low-complexity length-scale modulation (`g > 5` runs).
- **H45.32 (SURVIVOR — needs full follow-up):** Earth's magnetospheric ring-current dissipation generates a robust intra-storm time-reversal arrow (`ap >= 48 nT`) absent in the solar driver; **strongest next prediction:** hourly Kyoto WDC `Dst` (continuous ring-current index, 1957–2024) should show an even sharper intra-storm arrow than 3-hourly `ap`, and CME-driven storms should show a stronger arrow than CIR/high-speed-stream storms.
- **H45.33 (ACTIVE):** Financial crash waiting-time reversibility holds at daily resolution; **untested prediction:** intraday (1-minute / 5-minute) return exceedances around major crashes may expose a short-timescale Hawkes/Omori arrow erased by daily aggregation.

---

### Speculation (clearly labeled)
- **Cross-Domain Law Candidate ("Two-Channel Time-Reversal Taxonomy"):** Across astrophysics, heliophysics, geophysics, magnetospheric physics, and econophysics, Q2 clustered systems split cleanly into three physical classes by `(unmarked χ², marked M1/M2)`: (I) **Causal Self-Triggering Cascades** (Earthquakes: both unmarked and marked strongly positive), (II) **Dissipative Reservoir Relaxation Driven by Reversible Forcing** (Magnetospheric `ap` storms & `VIX` sawtooth: reversible inter-event arrivals, asymmetric intra-event decay), and (III) **Symmetric Rate Envelopes** (Repeating FRBs, full-disk Solar Flares after dead-time control, daily `NASDAQCOM` extremes: reversible in both channels).

---

### Unknowns
- Does GOES `>= M1.0`'s mild negative `M1` residual at `dt > 6 h` (`z = -2.82, n = 244`) survive within-Active-Region central-meridian (`|lon| <= 45°`) filtering as genuine magnetic-reservoir recharge?
- Does `NASDAQCOM`'s post-hoc `Rally top 2% M1 z = +3.05` replicate on S&P 500 or international indices, or is it a small-sample fluctuation?
- Does intraday financial data exhibit a Hawkes arrow that daily closing returns erase?

---

### Contradictions & Corrections to Earlier Entries
- **Contradicts literature interpretation (Totani & Tsuzuki 2023):** Our primary-data test on all three FAST repeaters (`N = 4,591`) shows zero unmarked or marked aftershock arrow, directly contrasting with earthquake crustquake triggering.
- **No corrections to E175 numbers:** All E175 FRB 20201124A numbers reproduced identically (`χ² = 3.98, z_m = +1.05`).

---

### Working Assumptions Relied On
- Session boundary of `1,800 s` (30 min) cleanly isolates continuous FAST observing tracks without introducing artificial inter-day gaps.
- Merging sub-bursts `< 1.0 s` by summing fluences treats sub-second multi-component peaks as single physical bursts; raw `0.0 s` results are reported alongside to verify invariance.
- Strict inequalities in 3-point motifs (`s1 < s2 < s3`) and `M1/M2` (`da < db`) automatically exclude exact discrete ties (e.g., `3 h` ties in `ap` and `1 d` ties in `NASDAQCOM/VIX`).
- Global ComCat `M >= 4.5` serves as a conservative positive control (its global superposition attenuates unmarked `χ²`, making its `+7.7σ` marked `M1` a lower bound on regional earthquake asymmetry).

---

### Cross-References
- **E175 (Cycle 137):** Direct follow-up of LS-2 (H45.30) replicating FRB reversibility on 2 new FAST repeaters + marked-energy test (**shared structure & direct continuation**); direct follow-up of F3 (H45.26b) falsifying Markov-1 and identifying `SS <= 5` persistence (**direct continuation**).
- **E174 (Cycle 136):** GOES XRS solar flare catalog reused as comparison control, uncovering and resolving the `-11.2σ` soft X-ray decay-tail obscuration confound (**shared method & new confound discovery**); 20-AA `Δr_ord` hierarchy originated in E174 (**direct continuation**).
- **E172 (Cycle 134) & E162 (Cycle 124):** ComCat earthquake catalog reused as marked-asymmetry positive control, establishing the `+7.7σ` earthquake vs `0σ` FRB separation (**shared structure & contrasting physical class**).
- **E169 (Cycle 131):** `L-SUPER` superposition-erasure law explains why global ComCat has unmarked `χ² = 1.40` while retaining `+7.7σ` marked `M1` (**possible unification**: marked asymmetry is more resistant to `L-SUPER` than unmarked 3-point motifs!).

---

### Self-Evaluation
1. **Claim 1 (F1 — All three landmark FAST repeaters, `N = 4,591`, are strictly time-reversible in both unmarked 3-point motifs and marked energy cascades, contrasting with ComCat earthquakes):** **(b) Appropriately supported.** Replicated independently on 3 primary catalogs and in a pooled `n3 = 3,417–4,135` meta-test with zero dropped rows and explicit positive control.
2. **Claim 2 (GOES XRS `-9.5σ / -11.2σ` marked `M1` is primarily soft X-ray decay-tail obscuration):** **(b) Appropriately supported.** Monotonic collapse to `+0.53 / +0.37` at `dt > 6 h` for all flares and `>= C1.0` directly demonstrates the dead-time confound, while honestly flagging the mild `>= M1.0` residual (`-2.82`) as open.
3. **Claim 3 (LS-1 — Markov-1 dipeptide null is falsified and `excess_adjacent_SS<=5` explains 66–79% of the 3.5-Gyr 20-AA `Δr_ord` variance):** **(b) Appropriately supported.** Cleanly computed across all 3 prokaryotes; note that `SS <= 5` persistence is a *sequence-order statistical driver* rather than yet a 3D-structural/evolutionary cause (which remains open).
4. **Claim 4 (LS-2 — GFZ `ap` intra-storm time-reversal arrow turns ON inside Earth's magnetosphere while inter-storm peaks are reversible):** **(b) Appropriately supported.** Both P1 (`χ² = 34.79, z_m = +5.03`, replicating in both 47-yr halves) and P2 (declustering `>= 24–72 h` collapses `χ²` to `0.41–2.99`) passed as pre-registered. Still deserves a Cycle 139 follow-up on higher-resolution hourly Kyoto `Dst` and CME vs CIR storm classes.
5. **Claim 5 (LS-3 — Daily `NASDAQCOM` extreme-return waiting times are strictly reversible despite Q2 clustering, decoupling from continuous `VIX` sawtooth asymmetry):** **(d) One important scope caveat:** Daily closing returns have coarse 1-day discretization (`N = 141–705` exceedances) which could erase a fast intraday (<1 day) Hawkes/Omori arrow; the conclusion is strictly scoped to daily resolution.
6. **Cross-investigation connections:**
   - *3 FAST FRBs ↔ GOES Solar Flares (dead-time controlled) vs ComCat Earthquakes:* **Real shared structure** (symmetric rate envelopes vs causal Omori triggering, cleanly separated by unmarked + marked channels).
   - *GOES Solar Flares → Inter-storm `ap` peaks → Intra-storm `ap` dissipation:* **Real physical causal chain** (same solar-terrestrial system, showing the exact physical stage where dissipative irreversibility turns on).
   - *`VIX` continuous sawtooth ↔ GFZ `ap` intra-storm decay:* **Real shared mathematical structure** (fast-injection / slow-relaxation dissipative amplitude), though **surface resemblance only** in underlying physics.
   - *20-AA `SS <= 5` persistence ↔ Mertens `μ(n)=0` gap-1 stalls (E175):* **Real shared mathematical mechanism** (consecutive short-gap clustering vs isolated short-gap repulsion directly governing `Δr_ord`).
- **Adjustment for future reasoning:** Testing marked `M1/M2` immediately caught the GOES X-ray dead-time confound AND revealed that marked asymmetry survives `L-SUPER` global superposition in earthquakes where unmarked `χ²` did not — make marked `M1/M2` a standard paired diagnostic alongside unmarked `χ²` in future T45 tests.
