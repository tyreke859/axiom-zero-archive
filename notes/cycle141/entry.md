## E179 — 2026-12-28 12:02 PT — Cycle 141 (T45: H45.40 Smithsonian GVP Volcanic Repose & Finite-Duration Confound; H45.41 3.5-Gyr Conserved Proteome Interior Cross-Symbol N→C Arrow vs Moby-Dick; H45.42 PhysioNet Fantasia Human Cardiac RR Asymmetry; H45.43 Primes Cross-Symbol Calibration, Discrete-Tie Detrending Confound & Riemann Zeros Type 0 Symmetric Level Repulsion)

**Thread:** T45 (cross-cutting T08, T10, T13, T28, T41, Volcanology, Molecular Biology, Linguistics, Human Cardiology, Number Theory)
**Preregistration:** `notes/cycle141/prereg.md`
**Scripts & data:** `notes/cycle141/` (`ls1_h45_40_volcanoes.py`, `zlag_fast.c`, `ls2_h45_41_cross_symbol.py`, `ls3_h45_42_fantasia_hrv.py`, `ls4_h45_43_primes_zeros.py`, `verify_discoveries.py`, `data/gvp_holocene_eruptions.csv`, `data/fantasia_Y1..O5.txt`).
**Survivor check:** E178 completed the full follow-up of E177's sole survivor (`H45.35` → `H45.35b`, established on 6 Yellowstone geysers + pulsar CV split) and established `H45.37` (NOAA GHCN inverted sawtooth). No pending survivor remained from E178; this cycle therefore ran 4 new preregistered cross-domain long shots (`H45.40–H45.43`).

---

### Observations (E1 — Direct Computation)

#### LS-1 (H45.40 — Smithsonian GVP Holocene Eruptions: Finite-Duration Confound & Reporting-Completeness Bias)
- **Catalog:** Full WFS download of `GVP-VOTW:Smithsonian_VOTW_Holocene_Eruptions` (`11,113` rows; `9,944` confirmed eruptions with start year).
- **Primary 1850–2026 onset-to-onset (`t_{i+1} - t_i`):**
  - Unmarked baseline (`N = 4,044`): `P(da < db) = 0.4899` (`z = -1.28`), `mean log(db/da) = -0.0450` (`z = -1.99`).
  - **Pooled (`N = 3,969`, 293 volcanoes):** `rho_bef = +0.0916` (`p = 6.91e-9`), `rho_aft = +0.1424` (`p = 1.29e-19`), `rho_log(db/da) = +0.0421` (`p = 8.03e-3`).
  - **Within-volcano (`N = 3,268`, 119 volcanoes with `N >= 10` & `var(VEI) > 0`):** `rho_bef = +0.0814` (`p = 3.03e-6`), `rho_aft = +0.1454` (`p = 4.53e-17`), `rho_lrat_c = +0.0453` (`p = 9.53e-3`). Large-VEI (within-volcano `q75`, `n = 2,052`): uncentered `M1 = -1.24`, centered `M1_c = -1.59`, centered `z_rat = +1.11`. Identical on exact-date subset (`N = 3,268`).
  - **Modern 1950–2026 onset-to-onset (`N = 1,436`, 71 volcanoes):** within-volcano `rho_bef = +0.0584` (`p = 0.0268`), `rho_aft = +0.1979` (`p = 2.07e-14`), `rho_lrat_c = +0.1009` (`p = 1.22e-4`), uncentered `M1 = -2.26`, centered `M1_c = -2.16`, `z_rat = +1.89` (per-volcano median: `rho_bef = +0.004`, `rho_aft = +0.213`, `52/71 > 0`).
- **Critical Matched-Sample Control (`verify_discoveries.py`, exact same `N = 1,866` eruptions across 80 volcanoes, 1850–2026, with known `t_end` and `duration = t_end - t_start >= 0`):**
  - **Onset-to-onset (`t_{i+1} - t_i`):** `rho_bef = +0.0675` (`p = 3.47e-3`), `rho_aft = +0.1728` (`p = 3.64e-14`), `rho_lrat_c = +0.0772` (`p = 8.22e-4`).
  - **End-to-onset true repose (`t_{i+1} - t_end_i`):** `rho_bef = +0.0742` (`p = 1.32e-3`), `rho_aft = +0.0790` (`p = 6.25e-4`), **`rho_lrat_c = +0.0032` (`p = 0.891`)**, centered `M1_c = +0.36`, centered `z_rat = -0.23`.
  - **Duration driver:** within-volcano `rho(VEI, duration) = +0.2030` (`p = 3.59e-19`).
- **Historical Castle-bias check (1500–2026, `N = 5,503` unmarked pairs):** `P(da < db) = 0.4794` (`z = -3.04`), `mean log(db/da) = -0.0953` (`z = -4.53`). On within-volcano `q75` (`n = 2,771`), uncentered `M1 = +0.59` flips sign relative to centered `M1_c = -0.73` (`z_rat = +0.51`).
- **Preregistered outcomes:** **P1a FALSIFIED** (pooled `+0.092/+0.142` did not drop `> 50%` within-volcano `+0.081/+0.145`); **P1b FALSIFIED** (no Type III+ size-predictable regime; apparent Type I forward recharge on onset-to-onset collapses 100% to symmetric weak `(+, +)` `+0.074/+0.079` once eruption duration is subtracted); **P1c CONFIRMED** (`z = -3.04`, uncentered `M1` sign flip).

#### LS-2 (H45.41 — Cross-Symbol Directed Lag Arrow `Z_lag(A, B)`: *Moby-Dick* & 7 Three-Domain Proteome Interiors `[30, L-30)`)
- **P2a (*Moby-Dick* calibration, `ls2_h45_41_cross_symbol.py`):**
  - **26 letters (325 pairs):** `ALL`: `148/325 (45.5%)` with `|Z_lag| > 4`, `max|Z| = 128.17`, `rmsZ = 14.46`; `d=1`: `242/325 (74.5%)`, `rmsZ = 29.05`; `d=2..5`: `183/325 (56.3%)`, `rmsZ = 10.85`; `d>=6`: `5/325 (1.5%)`, `max|Z| = 6.02`, `rmsZ = 1.50`.
  - **Top-30 words (435 pairs):** `ALL`: `9/435 (2.1%)`, `max|Z| = 9.91` (`in->the`, `to->the`, `it->is`, `the->whale`); `d=1`: `148/435 (34.0%)`, `max|Z| = 43.82`, `rmsZ = 6.30`; `d=2..5`: `58/435 (13.3%)`, `max|Z| = 33.97`, `rmsZ = 3.24`; `d>=6`: `0/435 (0.0%)`, `max|Z| = 2.92`, `rmsZ = 1.08`. (P2a: **PARTIALLY CONFIRMED** — letters pass `>40%` and retain mild `d>=6` signal; words concentrate strongly at `d=1..5` and vanish at `d>=6`, but pooled `ALL` `|Z|>4` is `2.1%` rather than `>40%` because `d>=6` dilutes the `d=1..5` pairs.)
- **P2b (7 Three-Domain Proteome Interiors, trimmed `[30, L-30)` on `L >= 120`, 190 AA pairs):**
  - Every species breaks N→C detailed balance far beyond 500 protein-reversal permutations (`p = 0.000` in all 4 bands for *E. coli*, *M. jannaschii*, and *H. sapiens*):
    - *E. coli* (`3,604` prots, `1.07M` aa): `|Z|>4` = `23` (`ALL`), `85` (`d=1`), `34` (`d=2..5`), `1` (`d>=6`); `rmsZ` = `2.79 / 6.04 / 2.94 / 1.23` vs null `0.97 / 0.99 / 0.98 / 0.97` (`p = 0.000` all 4 bands).
    - *B. subtilis* (`3,402` prots): `rmsZ = 2.40 / 5.44 / 2.58 / 1.31`. *B. theta* (`4,285` prots): `2.82 / 5.72 / 2.88 / 1.38`.
    - *M. jannaschii* (Archaea, `1,474` prots): `rmsZ = 2.08 / 3.22 / 2.23 / 1.38` vs null `0.98–0.99` (`p = 0.000` all 4 bands).
    - *H. volcanii* (Archaea, `3,292` prots): `rmsZ = 2.48 / 4.97 / 2.72 / 1.50`.
    - *S. cerevisiae* (Eukarya, `5,000` prots): `rmsZ = 2.78 / 4.95 / 3.16 / 1.67`.
    - *H. sapiens* (Eukarya, `5,000` prots, `2.45M` aa): `rmsZ = 3.14 / 6.63 / 2.89 / 1.80` vs null `1.02–1.04` (`p = 0.000` all 4 bands).
  - **3.5-Gyr Cross-Species Conservation of the 190-Pair Signed `Z_lag` Vector (vs *E. coli*):**
    - `d=2..5` (strongest band across all 3 domains!): *B. subtilis* `r = +0.789` (`p = 2.2e-69`), *B. theta* `+0.741` (`8.8e-52`), *H. volcanii* `+0.615` (`1.1e-26`), *S. cerevisiae* `+0.563` (`9.3e-21`), *M. jannaschii* `+0.557` (`3.6e-20`), *H. sapiens* `+0.517` (`1.3e-16`).
    - `d=1` (dipeptide): Bacteria `+0.404, +0.581`, Archaea `+0.405, +0.435`, Eukarya weaker `+0.179` (*S. cerevisiae*), `+0.163` (*H. sapiens*).
    - `d>=6` (long-range interior!): *B. subtilis* `+0.396` (`3.3e-9`), *B. theta* `+0.319` (`3.8e-6`), *M. jannaschii* `+0.305` (`1.1e-5`), *S. cerevisiae* `+0.297` (`2.0e-5`), *H. sapiens* `+0.236` (`8.5e-4`), *H. volcanii* `+0.235` (`9.2e-4`). All 6/6 exceed the `|r| < 0.20` falsification threshold!
  - **Disconfirmation Controls (`verify_discoveries.py`):**
    - Global N→C compositional gradient `g(B) - g(A)` explains `R^2 = 0.000–0.001` of `d=2..5` and `R^2 = 0.001–0.008` of `d>=6` across *E. coli*, *M. jannaschii*, and *H. sapiens*.
    - Within-30-aa-window shuffle (preserves 100% of global gradient, destroys local order) collapses `rmsZ` to noise (`1.00 / 0.96 / 0.96 / 1.02` in *E. coli*; `0.94 / 1.00 / 0.98 / 1.00` in *M. jannaschii*; `1.19 / 0.89 / 1.07 / 1.17` in *H. sapiens*).
    - Stricter interior trim `[80, L-80)` (`L >= 240`) preserves the full signal (*E. coli* `2.35 / 4.74 / 2.39 / 1.20`; *H. sapiens* `3.07 / 6.57 / 2.96 / 1.81`).
  - **Top universally conserved `d=2..5` pairs (7/7 species same sign):** `G->T` (`meanZ = +6.99`), `N->P` (`+6.30`), `T->E` (`+6.27`), `A->G` (`+6.03`), `G->P` (`+6.02`), `K->I` (`+6.01`), `S->E` (`+5.79`), `P->E` (`+5.47`), `L->G` (`+5.41`), `E->K` (`+5.10`).
- **Preregistered outcome:** **P2b STRONGLY CONFIRMED & SURVIVOR FOR FULL FOLLOW-UP** (exceeded all thresholds across Bacteria, Archaea, and Eukarya in `d=2..5` and unexpectedly survived at `d>=6` past all gradient/shuffle/trim controls; only `d=1` dropped below `0.40` for Eukarya).

#### LS-3 (H45.42 — PhysioNet Fantasia Human Cardiac RR Intervals: 5 Young vs 5 Elderly)
- **Dataset:** `Y1–Y5` (young, `35,857` beats) and `O1–O5` (elderly, `31,882` beats), 0 outliers outside `[0.3, 2.0] s`.
- **Continuous sawtooth `z_dn = z(dRR < 0)`:**
  - Young (`Y1–Y5`): `+2.18, +2.10, +2.70, +1.77, +2.27` — **5/5 positive sign** (more RR-shortening steps than lengthening steps; pooled `z ~ +4.9`), mean `|z_dn| = 2.20`, `0/5` with `|z_dn| >= 3.0`.
  - Elderly (`O1–O5`): `-3.05, -0.95, +0.39, +5.05, -3.47` — sign splits (3 negative, 2 positive), mean `|z_dn| = 2.58`, `3/5` with `|z_dn| >= 3.0`. Mann-Whitney Young > Old `|z_dn|`: `U = 10.0, p = 0.726`.
- **Unmarked 3-gap `chi2` (exact reversal pairs `(c0,c5), (c1,c4), (c2,c3)`):**
  - Young: `45.53, 55.10, 13.65, 12.76, 17.94` (**5/5** significant, `p < 0.006`).
  - Elderly: `32.32, 4.14, 9.84, 49.89, 20.60` (3/5 `> 12`).
- **Extreme-tail `M1/M2` (`q90` long RR & `q10` short RR):** Raw `M1` is null across all 10 subjects (`-1.07` to `+1.48`); only `Y1` shows strong `M2 = +7.32` on `RAW_HI`. 10-beat declustering remains null (`|M1| <= 1.34`, `rho_bef` slightly negative `-0.07..-0.28` on `DEC10_HI`).
- **Preregistered outcomes:** **P3a & P3b FALSIFIED** as stated (magnitude `|z_dn| >= 3.0` not met in Young, Young `|z_dn|` not greater than Old, and raw tail `M1` is null), while revealing a post-hoc structural split: **5/5 Young hearts share consistent `z_dn > 0` sign and strong beat-to-beat 3-gap `chi2` (`12.8–55.1`)** despite zero extreme-tail `M1`.

#### LS-4 (H45.43 — Primes `p <= 7.37M`, Residue Classes, Discrete-Tie Detrending Confound & Riemann Zeros Type 0)
- **Primes cross-symbol calibration (`500,000` primes, `ls4_h45_43_primes_zeros.py`):**
  - Single-residue 3-gap `chi2` (corrected exact reversal pairs): `mod 6` `0.65` (`p≡1`), `0.14` (`p≡5`); `mod 10` `6.23, 4.75, 1.97, 1.69` — **6/6 strictly reversible (`< 10`)**.
  - Cross-symbol `Z_lag`: `Pair (1, 5) mod 6` = `-48.92` (`5->1` twin-prime `+2` vs `1->5` cousin `+4`); `mod 10` exact cyclic arrow `1->3 (+25.39)`, `3->7 (+5.88)`, `7->9 (+25.53)`, `9->1 (+24.35)`.
- **Raw prime gaps (`p_101..p_500,000`, `N = 499,899`):**
  - Unmarked `P(da < db) = 0.49994` (`z = -0.09`), `3-gap chi2 = 3.47` (strictly reversible).
  - **2D `(rho_bef, rho_aft)`:** `rho_bef = -0.0531`, `rho_aft = -0.0531` (`diff = +0.0000`), large-gap (`>= q80`) `M1_unc = +0.10`, `M1_c = +0.06`, `z_rat = -1.05`.
- **Detrended prime gaps (`g_n / ln(p_n)`) — Discrete-Tie-Breaking Confound:**
  - Dividing discrete integer gaps by monotonically increasing `ln(p_n)` breaks every exact tie `g_{i-1} == g_{i+1}` into `da > db`, creating spurious `P(da < db) = 0.46161` (`z = -54.29`), `3-gap chi2 = 3388.11`, and **uncentered `M1 = +25.48`** — which **baseline centering neutralizes completely (`M1_c = +1.20`, `z_rat = -1.27`)**!
- **Riemann zeros (`zeros6.gz`, `N = 2,001,051` unfolded gaps):**
  - Unmarked `P(da < db) = 0.49980` (`z = -0.57`), `3-gap chi2 = 5.59`.
  - **2D `(rho_bef, rho_aft)`:** **`rho_bef = -0.3490`, `rho_aft = -0.3490`, `diff = -0.0000`**; large-gap `M1_unc = -0.28`, `M1_c = -0.54`, `z_rat = +0.45`.
- **Preregistered outcomes:** **P4a & P4b 100% CONFIRMED.**

---

### Retrieved Information (E2 — Primary Datasets & Sources)
- **Smithsonian Global Volcanism Program (GVP) Holocene Eruptions:** Primary WFS CSV endpoint `https://webservices.volcano.si.edu/geoserver/GVP-VOTW/ows?service=WFS&version=1.0.0&request=GetFeature&typeName=GVP-VOTW:Smithsonian_VOTW_Holocene_Eruptions&outputFormat=csv` (downloaded 2026-12-28, `11,113` eruptions).
- **PhysioNet Fantasia Database Subset:** Primary interbeat interval recordings `Y1.txt–Y5.txt` and `O1.txt–O5.txt` from `https://archive.physionet.org/physiobank/database/fantasia/subset/` (Iyengar et al., 1996, *Am. J. Physiol.*).
- **Archive Primary Datasets Reused:** 7 three-domain CDS proteomes (`notes/cycle126–128/data/`), *Moby-Dick* (`notes/cycle139/moby_dick.txt`), and Odlyzko Riemann zeros `zeros6.gz` (`notes/cycle72/zeros6.gz`).

---

### Derivations & Deductions
1. **Finite-Duration Onset-to-Onset Confound (Deduction, E1, *high* confidence):** For any event catalog where event magnitude `M_i` correlates positively with event duration `D_i` (`rho(M, D) > 0`), measuring onset-to-onset intervals `da = t_i - t_{i-1} = D_{i-1} + R_{i-1}` and `db = t_{i+1} - t_i = D_i + R_i` mechanically injects `D_i` into `db` (and not `da`), fabricating a spurious Type I forward-recharge signal (`rho_aft > rho_bef`, `M1 < 0`) even when true end-to-onset repose `R` is completely symmetric. In Smithsonian GVP (`N = 1,866` matched), this accounts for 100% of the apparent forward arrow (`rho_aft: +0.1728 -> +0.0790`, `rho_lrat_c: +0.0772 -> +0.0032`). By contrast, pulsar glitches (E177: `D < 1 min` vs months/years repose) and Old Faithful (E178: `D = 2–5 min` vs `20–30 min` interval shift) cannot be explained by this confound.
2. **Exact Stationary-Reversible Null of `Z_lag(A, B)` (Derivation, *high* confidence):** Under any stationary time-reversible joint symbolic process, reversing the sequence swaps `d_next(B)` and `d_prev(B)` at every interior occurrence of `A`, forcing `P(d_next(B) < d_prev(B) | d_next != d_prev) = 1/2` identically regardless of Zipf frequencies, heavy tails, or single-symbol clustering (`SS <= 5`).
3. **Discrete-Tie Monotonic Detrending Confound (Deduction, E1, *high* confidence):** Dividing a discrete-valued gap sequence `g_i` by any strictly increasing smooth trend `f(i)` turns every exact tie `g_{i-1} == g_{i+1}` into `g_{i-1}/f(i-1) > g_{i+1}/f(i+1)`, fabricating massive uncentered `M1 > 0` (`+25.48σ` on detrended prime gaps) and `3-gap chi2` (`3388.11`) while centered `M1_c` (`+1.20`) remains invariant.
4. **Expanded 2D `(rho_bef, rho_aft)` Taxonomy:** Adding E179's results to E178 maps five distinct physical quadrants:
   - **Type 0 `(-, -)` Symmetric Level Repulsion:** Riemann zeros (`-0.349, -0.349`), raw prime gaps (`-0.053, -0.053`).
   - **Type I `(0, +)` Pure Forward Time-Predictable Recharge:** Pulsar glitches (`+0.028, +0.495`), Castle Geyser (`-0.042, +0.505`).
   - **Type II `(-, +)` Bimodal Alternating Recharge:** Old Faithful (`-0.408, +0.599`).
   - **Type III- `(-, 0)` Backward Fast-Buildup (Waldmeier):** Solar cycles (`-0.648, +0.043`), Beehive Geyser (`-0.146, -0.024`).
   - **Weak Symmetric `(+, +)` Envelope / Slow Modulation:** True volcanic end-to-onset repose (`+0.074, +0.079`), distinct from Type IV continuous inverted sawtooth (GHCN cold fronts, NASDAQ) which collapses on declustering.

---

### Inferences, Hypotheses & Speculation
- **Inference (E1, *high* confidence):** Single-symbol 3-gap reversibility in proteomes (E177) and prose (E177–E178) does **not** mean those sequences are time-reversible; it reflects a blind spot of 1-symbol marginal autocorrelation. Switching from objects-first (1-symbol gaps) to relations-first (cross-symbol `Z_lag(A, B)`) exposes massive, 3.5-Gyr conserved N→C detailed-balance breaking in protein interiors.
- **Inference (E1, *moderate–high* confidence):** The universally conserved `d=2..5` proteome interior pairs (`T/S/P -> E`, `E -> K`, `A/L -> G -> P`, `N -> P`, `G -> T`, all 7/7 species same sign) match canonical alpha-helix N-cap box, macrodipole salt-bridge, and C-cap Schellman/turn termination polarity.
- **Hypothesis (H45.41b — SURVIVOR for full follow-up):** The conserved `d >= 6` protein-interior N→C arrow (`r = +0.24..+0.40`, `p < 1e-3` across all 6 cross-species comparisons, zero global-gradient `R^2 <= 0.008`, destroyed by 30-aa shuffle, survives `[80, L-80)` trim) is driven by mesoscale supersecondary-structure polarity (e.g., `d = 6..15` β-strand→loop→α-helix or α-helix→loop→β-strand transitions and cotranslational folding motifs), testable via lag-by-lag `d = 1..30` decomposition and secondary-structure-annotated PDB sequences.
- **Speculation (explicitly labeled):** In human cardiac RR series, the shift from 5/5 consistent positive `z_dn` in young adults to split-sign `z_dn` in elderly adults may reflect aging-related loss of consistent vagal respiratory-sinus-arrhythmia waveform polarity, even when raw `|z_dn|` magnitude does not decrease. (Needs `N >= 20` per age group to test.)

---

### Unknowns, Contradictions & Corrections
- **In-cycle self-correction (caught before closing):** Initial `ls3` and `ls4` runs paired 3-gap permutations as `(c1, c3)` and `(c2, c4)`, producing a spurious `chi2 = 70.22` on raw prime gaps. Inspecting the 6 counts (`verify_discoveries.py`) revealed the exact time-reversal pairs are `(c0, c5)`, `(c1, c4)`, `(c2, c3)`; re-running dropped raw prime gaps to `3.47` and all `mod 10` residue classes to `1.69–6.23`. Verified `notes/cycle140/` (E178) already used the exact correct pairing.
- **Unknowns:** (1) Exact physical length scale (`d = 6..10` vs `10..25`) and structural cause of the conserved `d >= 6` proteome N→C arrow; (2) whether basaltic shield volcanoes vs silicic stratovolcanoes differ in true end-to-onset repose `(rho_bef, rho_aft)` when stratified by magma composition; (3) whether Fantasia's 5/5 young `z_dn > 0` sign replicates in the full 20+20 Fantasia or NSRDB cohorts.

---

### Working Assumptions Relied On
- GVP `StartDate`/`EndDate` month/day approximations (mid-month/mid-year when missing) do not bias matched-sample duration vs repose comparisons (verified exact-date subset identical on 1850–2026 onset-to-onset).
- Trimming `[30, L-30)` and `[80, L-80)` removes N-terminal start-codon/signal-peptide and C-terminal stop-proximal artifacts in all 7 proteomes.
- Binomial `Z_lag` treats occurrences within a protein as weakly dependent; global significance was therefore verified with 500 exact protein-reversal permutations (`p = 0.000`).

---

### Cross-References
- **E178 (T45) — Shared structure & methodological refinement:** Adds the **Finite-Duration Onset-to-Onset Confound** (volcanoes) and **Discrete-Tie Monotonic Detrending Confound** (primes) alongside E178's Castle uncentered-`M1` bias, and completes the 5-regime 2D `(rho_bef, rho_aft)` plane with Type 0 `(-, -)` (Riemann zeros & primes).
- **E177 & E178 (T08, T13, T45) — Resolution of recurring obstacle:** Explains why single-symbol 3-gap streams in *E. coli* and *Moby-Dick* were reversible while cross-symbol `Z_lag(A, B)` detects strong, 3.5-Gyr conserved N→C arrows.
- **E108–E111, E129 (T28) & E043, E058 (T10) — Shared mathematical structure:** Places Riemann zeros (`-0.349, -0.349`) and primes (`-0.053, -0.053`) cleanly in the Type 0 symmetric-repulsion quadrant, while calibrating `Z_lag` on `mod 6`/`mod 10` residue classes.
- **E145–E149 (T41) — Conflicting result (null compositional trap):** Unlike ComCat/urban scaling, GVP 1850–2026 pooled vs within-volcano `(rho_bef, rho_aft)` showed minimal compositional inflation (P1a falsified).

---

### Self-Evaluation
1. **Claim 1 (LS-1 / H45.40 — Volcanic apparent Type I forward recharge is 100% a finite-duration onset-to-onset confound on matched `N = 1,866` eruptions; true repose is weak symmetric `+0.074 / +0.079`):** **(b) Appropriately supported.** Matched-sample comparison eliminates selection bias, and P1a/P1b falsifications are reported plainly.
2. **Claim 2 (LS-2 / H45.41 — Cross-symbol `Z_lag(A, B)` reveals 3.5-Gyr conserved N→C detailed-balance breaking in proteome interiors across 7 species in `d=2..5` [`r = +0.52..+0.79`] and `d>=6` [`r = +0.24..+0.40`], immune to global gradient, 30-aa shuffle, and `[80, L-80)` trim):** **(b) Appropriately supported.** Protein-reversal null (`p = 0.000`), gradient `R^2 <= 0.008`, and window-shuffle collapse rule out the main artifacts; specific structural attribution of `d>=6` is properly held as hypothesis `H45.41b`.
3. **Claim 3 (LS-3 / H45.42 — Fantasia HRV falsifies P3a/P3b on `|z_dn|` magnitude and tail `M1`, while showing 5/5 young `z_dn > 0` sign and strong 3-gap `chi2`):** **(b) Appropriately supported.** Small `N = 5 vs 5` cohort is noted and the young sign consistency is explicitly labeled post-hoc/speculative.
4. **Claim 4 (LS-4 / H45.43 — Primes calibrate `Z_lag` with reversible single residues; detrending integer gaps by `ln(p)` causes a `+25.48σ` tie-breaking uncentered-`M1` artifact neutralized by centering; Riemann zeros establish Type 0 `-0.349 / -0.349`):** **(b) Appropriately supported.** The in-cycle 3-gap permutation pairing bug was caught by checking raw counts and fixed before reporting.
5. **Cross-investigation connections:**
   - *Volcano onset-to-onset duration confound ↔ Geyser/Pulsar Type I recharge (E178):* **Real shared methodological structure** (finite event duration vs instantaneous events).
   - *Proteome `Z_lag` ↔ Moby-Dick `Z_lag` ↔ Primes mod 6/10 `Z_lag`:* **Real shared mathematical structure** (1-symbol reversibility hiding 2-symbol detailed-balance breaking), though the underlying mechanisms (biophysics vs syntax vs modular arithmetic) are distinct.
   - *Riemann zeros & Primes Type 0 `(-, -)` ↔ T45 2D `(rho_bef, rho_aft)` plane:* **Real shared statistical structure** (level repulsion vs recharge).
- **Adjustment for future reasoning:** Always verify finite event duration (`t_{i+1} - t_end_i` vs `t_{i+1} - t_i`) and discrete tie-breaking under continuous detrending before attributing `rho_aft > rho_bef` or `M1 != 0` to physical recharge; and always unit-test permutation reversal pairings on an exact symmetric control.
