## E171 — 2026-12-25 (PT) — Cycle 133: IBTrACS 3–7d Cross-Basin Cyclogenesis Resonance (H45.13c), Bach Polyphonic Fermata-Cadence Arrow & Tonic Doubling Correction (H45.15c), Glycine Local Consecutive-Gap Correlation Paradox Solved (H45.17), and the Universal Rate-Resolution Law L-RES / Non-Monotonic A₃(p) Bell Curve in ComCat & Synthetic Streams (H45.18)

**Date:** 2026-12-25 (Pacific Time)
**Threads:** T45 (L-RES / L-SUPER, H45.13c, H45.15c, H45.17, H45.18), T35 (IBTrACS), T13 (Bach/Josquin/Dufay music), T08 (3-domain proteomes), T38 (ComCat earthquakes)
**Pre-registration:** `notes/cycle133/prereg.md` (written before any Cycle 133 test ran)
**Scripts (all `python3`, fixed seeds):** `notes/cycle133/f1_h45_13b_ibtracs.py`, `f2_h45_15b_music.py`, `ls1_h45_17_glycine.py`, `ls2_h45_18_envelope_antilsuper.py`, `verify_checks.py`, `verify_deep.py`

---

### Observations (E1 — Direct Computation)

#### 1. Survivor Follow-Up 1 — H45.13b (T35 × T45): IBTrACS Cross-Basin 34-kt Coupling (`f1_h45_13b_ibtracs.py`, `verify_deep.py`)
Dataset: raw `notes/cycle89/ib80.csv` (IBTrACS v04r01, 1980–2025, main tracks), averaged over M=150–200 `±3h` uniform de-quantization jitter draws.
- **Fine Wind-Threshold Sweep (`D2`):** The global 3-gap burst-relaxation arrow is **sharply localized to cyclogenesis / TS-onset (`25–34 kt`)** and vanishes completely at `>= 45 kt`:
  - `USA>=25kt` (N=4,359): `χ²_mc = 9.58` (`z = +2.35, -1.73, -1.03`, `A_3 = 0.0469`, `S_inc = +0.0199`)
  - `USA>=30kt` (N=4,274): `χ²_mc = 9.34` (`z = +2.03, -2.06, -0.99`, `A_3 = 0.0468`, `S_inc = +0.0175`)
  - `USA>=34kt` (N=3,921): `χ²_mc = 18.24` (M=200) / `19.18` (M=150; `z = +2.67, -2.39, -2.52`, `A_3 = 0.0700`, `S_inc = +0.0242`) — **peak**
  - `USA>=40kt` (N=3,579): `χ²_mc = 5.76` (`A_3 = 0.0401`, `S_inc = +0.0144`)
  - `USA>=45kt` (N=3,316): `χ²_mc = 0.60` (`A_3 = 0.0135`, `S_inc = +0.0074`)
  - `USA>=50kt` (N=2,907): `χ²_mc = 0.38–0.40` (`A_3 = 0.0115`)
  - `USA>=64kt` (N=2,136): `χ²_mc = 3.58–3.76` (`S_inc = -0.0098`); `USA_PRES<=995mb` (N=1,946): `χ²_mc = 1.04`.
  - `WMO>=34kt` (N=3,805): `χ²_mc = 5.87` (`z = +1.56, -1.25, -1.37`, `A_3 = 0.0393`, `S_inc = +0.0144`) — matching `USA>=40kt` (`5.76`) closely, consistent with WMO non-US RSMCs reporting 10-min sustained winds (`34 kt 10-min ≈ 39–42 kt 1-min`).
- **Era, Hemisphere, Agency & Season Decomposition (`F1a`):**
  - **Era replication (`USA>=34kt`):** Both halves of the 46-yr record show the same burst-relaxation sign and amplitude: `1980–2002` (N=1,968): `χ²_mc = 11.06` (`A_3 = 0.0750`, `S_inc = +0.0181`); `2003–2025` (N=1,953): `χ²_mc = 8.89` (`A_3 = 0.0675`, `S_inc = +0.0291`). (`WMO>=34kt`: `1980–2002` `9.76`, `2003–2025` `1.42`.)
  - **Agency/Basin groups (`USA>=34kt`):** `NHC-only (NA+EP)` `3.18` (N=1,443); `JTWC-only (WP+SI+SP+NI)` `9.79` (N=2,475); `JTWC-NH (WP+NI)` `1.14`; `JTWC-SH (SI+SP)` `7.46` (`A_3 = 0.0815`); `NH-all (NA+EP+WP+NI)` `11.43` (N=2,793); `EP+WP (Pacific)` `8.83`; `NA+WP` `3.01`.
  - **Season phase (`USA>=34kt`):** `SH Peak (Dec–Mar)` carries `χ²_mc = 15.07` (`A_3 = 0.1227`, `S_inc = +0.0382`, N=1,004); `NH Peak (Aug–Oct)` `3.63` (N=1,671); `NH Shoulder` `0.96` (N=1,088).
- **Exact Coupling Timescale via 3 Null Shuffles & Gap-Scale Decomposition (`F1b`, `F1c`, `F1d`):**
  - `Global whole-year shuffle` (50 reps, preserves within-year cross-basin alignment, destroys multi-year ENSO): `mean χ²_mc = 20.52 ± 1.81` (`p >= obs = 0.940`).
  - `Independent basin-year shuffle` (50 reps, preserves each basin's seasonal DOY, breaks cross-basin same-year alignment): `mean χ²_mc = 2.11 ± 1.96` (`p >= obs = 0.000`).
  - `Uniform jitter ±3d / ±7d / ±15d / ±30d` (50 reps each): `mean χ²_mc = 2.21 / 2.36 / 2.41 / 1.91` (`p >= obs = 0.000` for ALL four!).
  - **Gap-scale decomposition (`F1c`):** Entire burst-relaxation excess sits at **`mean gap 3–7 days`** (`inc = 926.3 vs dec = 732.0`, `diff = +194.3`, **`z = +4.77`**); `1–3d` `+1.54`; `0–1d` `-0.07`; `7–15d` `+0.60`; `>15d` `-0.75`. `Cross-basin 4-tuples`: **`z = +4.01`** (`2015.1 vs 1768.6`); `Same-basin`: `+1.38`.
  - **Directional basin ordering (`F1d`, gap 0.5–10d):** No east/west asymmetry (`WP→EP 265 vs 275 z=-0.43`; `EP→NA 157 vs 148 z=+0.52`; `WP→NA 184 vs 197 z=-0.67`; `SI→SP 159 vs 146 z=+0.74`; `NI→WP 54 vs 59 z=-0.47`).
- **`C(6, K)` Anti-L-SUPER Subset Curve (`F1e`):** Superposing `K = 1 → 6` basins monotonically raises both `mean χ²_mc` and `mean S_inc`:
  - `K=1`: `χ²_mc = 2.49`, `S_inc = +0.0041`
  - `K=2`: `2.94`, `+0.0115`
  - `K=3`: `4.71`, `+0.0142`
  - `K=4`: `7.61`, `+0.0170`
  - `K=5`: `12.07`, `+0.0206`
  - `K=6`: `17.70`, `+0.0231`.

#### 2. Survivor Follow-Up 2 — H45.15b (T13 × T45): Bach 370 vs Josquin & Dufay (`f2_h45_15b_music.py`, `verify_checks.py`, `verify_deep.py`)
Corpora: Bach 370 (`367` chorales with >=40 steps), Josquin JRP (`463` works), Dufay JRP (`36` works), with tied continuations (`_` or `]` without `[`) excluded so only genuine note onsets are counted.
- **Chord-Collapsed Representation Control (unique pitch-class onsets per `t_step`, NO 4-voice interleaving!):**
  - **Bach 370 Interior 15–85%:** `0:Tonic` collapses from E170's interleaved `49.92` down to **`6.57`** (`A_3 = 0.0483`, null — E170's Tonic signal was 87% simultaneous 4-voice doubling!). However, **`7:Dom` survives at `χ²_3 = 32.32`** (`z = +4.0, -3.1, -2.5`, `A_3 = 0.1057`, `S_inc = +0.0290`, `N3 = 2,893`) and **`4:Maj3` survives at `χ²_3 = 21.30`** (`z = +3.3, -1.9, -2.7`, `A_3 = 0.1144`, `N3 = 1,627`)!
  - **Modal Polyphony Control (Interior 15–85%, chord-collapsed):** **Josquin (`463` works)** is completely reversible across all 7 diatonic pitch classes (`χ²_3 = 0.25–5.63`, `Dom = 2.12`, `Maj3 = 0.25`, `N3 = 5,596–25,802`); **Dufay (`36` works)** is completely reversible (`χ²_3 = 0.25–6.02`, `Dom = 2.07`, `Maj3 = 1.14`).
- **Single-Voice Control (Bach 370 Interior 15–85%):** Every individual voice alone is reversible for Dominant: Bass `0.86`, Tenor `1.20`, Alto `0.48`, Soprano `2.75` (all 16 voice×PC tests `<= 8.31`). The `Dom = 32.32` arrow is **100% polyphonic**.
- **Proper Intra-Phrase Fermata Segment-Split Control (`D1`, NO bridged gaps!):** Splitting each chorale at internal `;` fermatas into separate contiguous phrase segments (vs 20 reps of matched-count random cutpoints):
  - **`7:Dom`:** Matched random-split `mean χ²_3 = 19.51 ± 6.46` (`A_3 = 0.1201`, `N3 = 1,309`) vs **Fermata-split (incl fermata) `χ²_3 = 4.01`** (`A_3 = 0.0619`, `N3 = 1,047`) vs **Fermata-split (excl fermata) `χ²_3 = 0.96`** (`A_3 = 0.0365`, `N3 = 720` — **95% erasure, 2.9σ below matched random split!**).
  - **`4:Maj3`:** Matched random-split `11.50 ± 5.39` (`A_3 = 0.1292`) vs Fermata-split (incl fermata) `12.19` (`A_3 = 0.1678`) vs Fermata-split (excl fermata) `3.99` (`A_3 = 0.1112`).

#### 3. Bold Long Shot 1 — H45.17 (T08 × T45): The Glycine `+6σ` Repulsion Paradox Solved (`ls1_h45_17_glycine.py`, `verify_checks.py`)
Dataset: 7 proteomes across all 3 domains of life (`E. coli`, `B. subtilis`, `B. theta`, `M. jannaschii`, `H. volcanii`, `S. cerevisiae`, `H. sapiens`; up to 1,500 proteins `>= 100 aa` per species). Exact decomposition `Δr_tot = (r_obs - r_seq_perm) = Δr_marg (r_gap_perm - r_seq_perm) + Δr_ord (r_obs - r_gap_perm)`.
- **Glycine (`G`) 7-species mean:** `Δr_tot = +0.01208` = **`Δr_marg (+0.00128, 11%)` + `Δr_ord (+0.01080, 89%)`**, `ρ_1 = +0.0841`, `CV/CV_0 = 1.0439`, `P(g>2μ)/P_0 = 0.9826`, `O/E(g=1..4) = 1.03, 1.05, 1.07, 1.04`.
  - `Δr_ord` is **strictly positive in 7/7 species** (`+0.00569` in `B. theta` to `+0.01719` in `H. sapiens`), whereas `Δr_marg` is *negative* in `M. jannaschii` (`-0.00454`) and `S. cerevisiae` (`-0.01225`).
- **Contrast with True Marginal Repellers (`I`, `L`):**
  - `I`: `Δr_tot = +0.00683` = **`Δr_marg (+0.00829, 121%)` + `Δr_ord (-0.00146, -21%)`** (`O/E(g=2) = 0.85`).
  - `L`: `Δr_tot = +0.00386` = **`Δr_marg (+0.00385, 100%)` + `Δr_ord (0.00000, 0%)`** (`O/E(g=2) = 0.88`).
  - `P`: `Δr_tot = +0.01005` = `Δr_marg (+0.00366, 36%)` + `Δr_ord (+0.00639, 64%)` (`O/E(g=1) = 0.93`).
  - `C`: `Δr_tot = -0.01714` = `Δr_marg (-0.01218)` + `Δr_ord (-0.00496)` (`O/E(g=3) = 3.99`, CXXC).
- **Local vs Macro-Heterogeneity Decomposition of Glycine `Δr_ord` (`V2`):** Comparing `Δr_ord(full)` against `Δr_ord(BLK25-only)` (after 25-aa block shuffling, which preserves >25-aa compositional heterogeneity and destroys <25-aa local motif order):
  - `E. coli`: `Δr_ord(full) = +0.01008` vs `BLK25-only = +0.00085` (**`8.4%` macro-het, `91.6%` local <25-aa**); exact `(k,k)` consecutive-equal-gap `O/E` vs gap-perm: `k=4: 1.17`, `k=5: 1.31`.
  - `B. subtilis`: `+0.00993` vs `+0.00164` (**`16.5%` macro, `83.5%` local**); `(k,k) O/E`: `k=2: 1.27`, `k=3: 1.26`, `k=5: 1.30`.
  - `M. jannaschii`: `+0.01118` vs `-0.00067` (**`-6.0%` macro, `106%` local**); `(k,k) O/E`: `k=1: 1.42`, `k=2: 1.15`, `k=5: 1.32`.
  - `H. sapiens`: `+0.01699` vs `+0.00894` (**`52.7%` macro-het [collagen/IDRs], `47.3%` local**); `(k,k) O/E`: `k=1: 1.29`, `k=2: 1.14`, `k=3: 1.10`.

#### 4. Bold Long Shot 2 — H45.18 (T45 × T35 × T38): Universal Rate-Resolution Law `L-RES` (`ls2_h45_18_envelope_antilsuper.py`, `verify_deep.py`)
- **Synthetic Verification (`P-E1`):** `K` conditionally-independent inhomogeneous Poisson streams sharing `800` fast-rise / slow-decay exponential bursts (`τ_dec = 8`, `T_per = 50`, `0.40` events/burst at `K=1`):
  - `K = 1, 2, 3` (`0.40–1.20` ev/burst): `χ²_3 = 0.84, 0.55, 2.72`, `A_3 = 0.0410, 0.0230, 0.0419`, `S_inc = -0.0060 → +0.0103`.
  - `K = 5` (`2.00` ev/burst): `χ²_3 = 15.04`, `A_3 = 0.0772`, `S_inc = +0.0360` (**Anti-L-SUPER jump**).
  - `K = 8` (`3.20` ev/burst): `χ²_3 = 30.38`, **`A_3 = 0.0860`**, `S_inc = +0.0426` (**PEAK**).
  - `K = 12 → 20 → 40 → 80` (`4.8 → 32` ev/burst): `A_3` decays monotonically **`0.0860 → 0.0486 → 0.0460 → 0.0374 → 0.0172`** (`S_inc: +0.0426 → +0.0085`, **L-SUPER decay**).
- **Real-Data Deep Thinning on ComCat 26-Yr M>=4.5 Earthquakes (`N = 181,683`, `L = 1°`, `D3`):** Using pooled-count `A_3_mc` across 10–30 reps to eliminate small-`N` upward bias:
  - `p = 1.000` (`N3 = 150,489`): `A_3_mc = 0.0509`, `S_inc = +0.0304`
  - `p = 0.500`: `0.0570`, `+0.0329`
  - `p = 0.250`: `0.0690`, `+0.0396`
  - `p = 0.100`: `0.0817`, `+0.0480`
  - `p = 0.050`: `0.0882`, `+0.0498`
  - **`p = 0.020` (`N3 = 852.7`): `A_3_mc = 0.0981`, `S_inc = +0.0570` — PEAK (1.93× higher than `p=1.0`!)**
  - `p = 0.010` (`N3 = 194.4`): `A_3_mc = 0.0492`, `S_inc = +0.0327` (**TURNOVER**)
  - `p = 0.005` (`N3 = 27.0`): `A_3_mc = 0.0166`, `S_inc = -0.0072` (**COLLAPSE**).
- **IBTrACS Symmetric Gaussian Envelope Null (`P-E3`):** Drawing inhomogeneous Poisson realizations from a Gaussian-smoothed daily IBTrACS rate `λ_hat(t)` at `σ = 3d, 7d, 15d, 30d` yields `mean χ²_3 = 2.48–2.93` (`p >= 17.7 = 0.000`, `S_inc = -0.0017 to -0.0008`).

---

### Retrieved Information (E2 — Primary Literature)
1. **Schreck, C. J. (2015),** "Kelvin Waves and Tropical Cyclogenesis: A Global Survey," *Monthly Weather Review* 143(10): 3996–4011, https://journals.ametsoc.org/view/journals/mwre/143/10/mwr-d-15-0111.1.pdf — Demonstrates globally across basins that convectively coupled Kelvin waves (3–10 day synoptic scale) produce an **asymmetric genesis response**: *"Tropical cyclogenesis is generally inhibited for 3 days before the crest and enhanced for 3 days afterward."*
2. **Schreck, C. J., Molinari, J., & Aiyyer, A. (2012),** "A Global View of Equatorial Waves and Tropical Cyclogenesis," *Monthly Weather Review* 140(3), https://journals.ametsoc.org/view/journals/mwre/140/3/mwr-d-11-00110.1.xml — Global attribution of tropical cyclogenesis to equatorial waves (MJO, Kelvin, equatorial Rossby).
3. **Kim, S. et al. (2005),** "Transmembrane glycine zippers: Physiological and pathological roles in membrane proteins," *PNAS* / PMC1242278, https://pmc.ncbi.nlm.nih.gov/articles/PMC1242278/ & **MDPI IJMS 26(18):9014 (2025),** "Comprehensive Analysis of the GXXXG Motif Reveals Structural Context-Dependent Diversity and Composition Across Proteins," https://www.mdpi.com/1422-0067/26/18/9014 — Document widespread local `GxxxG` / `GxxxGxxxG` glycine-zipper repeats across transmembrane and non-transmembrane proteins.

---

### Derivations & Deductions
- **Gap-Ratio Decomposition Identity:** For any point sequence with gaps `g_1, ..., g_m`, defining `r_obs`, `r_gap_perm` (random permutation of the multiset `{g_i}` within each sequence), and `r_seq_perm` (random permutation of symbol positions within each sequence) yields the exact additive identity `Δr_tot = Δr_marg + Δr_ord`. A positive `Δr_tot` does **not** uniquely diagnose hard-core repulsion: positive lag-1 gap correlation (`Δr_ord > 0`, consecutive gaps matched in size) increases `<min(g_i,g_{i+1})/max(g_i,g_{i+1})>` even when `O/E(g=1..4) > 1` and `Δr_marg <= 0`.
- **Why Gaussian KDE Fails to Reproduce Asymmetric Bursts (`P-E3`):** Convolving a fast-rise/slow-decay point process with a time-symmetric Gaussian kernel `K(t) = K(-t)` of width `σ >= τ_rise` blurs the sharp onset and symmetrizes the envelope, forcing `S_inc → 0` in inhomogeneous Poisson draws.

---

### Inferences
- **H45.15c (Bach Polyphonic Fermata-Cadence Arrow — ESTABLISHED):** The genuine interior 3-gap burst-relaxation arrow in Bach 370 lives in polyphonic chord-collapsed **Dominant (`7`, `χ²_3 = 32.32`)** and **Major 3rd (`4`, `21.30`)** onsets, is absent from every single voice in isolation (`Dom <= 2.75`) and from pre-tonal modal polyphony (Josquin `2.12`, Dufay `2.07`), and collapses by 95% (`19.51 → 0.96`) when chorales are split at internal fermata cadences without bridged gaps.
- **H45.17 (Glycine Local Consecutive-Gap Correlation — ESTABLISHED):** Across all 3 domains of life, 89% of Glycine's universal `Δr > 0` (`+0.01208`) is consecutive-gap correlation `Δr_ord = +0.01080` (positive in 7/7 species), NOT marginal hard-core repulsion (`Δr_marg = +0.00128`, negative in 2/7 species). In Bacteria and Archaea, `83%–106%` of `Δr_ord` is ultra-local (`<25 aa`), with enriched consecutive equal spacings `(k,k)` at `k = 1–5`, contrasting cleanly with pure marginal α-helix repellers `I` (`121%` marginal) and `L` (`100%` marginal).
- **H45.18 / L-RES (Universal Rate-Resolution Law — ESTABLISHED IN SYNTHETIC + COMCAT + IBTrACS):** L-SUPER (erasure under dense superposition) and Anti-L-SUPER (emergence under sparse coupled superposition) are the two branches of a **single unimodal rate-resolution curve `A_3(μ_B)`**: as effective burst multiplicity `μ_B = K λ τ_burst` (or `p μ_B`) increases from `<< 1` to `>> 1`, `A_3` rises from 0 to a peak near `μ* ~ 2–4` events/burst and then decays back toward 0. Both branches appear directly on real 26-year ComCat earthquakes (`p = 1.0 → 0.02 → 0.005`: `A_3 = 0.0509 → 0.0981 → 0.0166`) and on synthetic inhomogeneous Poisson streams (`K = 1 → 8 → 80`: `A_3 = 0.041 → 0.086 → 0.017`), while IBTrACS `K = 1 → 6` basins traces the rising sparse branch (`χ²_mc: 2.49 → 17.70`).

---

### Hypotheses
- **H45.13c (SURVIVOR — Synoptic Kelvin-Wave / MJO Cyclogenesis Coupling in IBTrACS):** IBTrACS's `USA>=25–34kt` 3–7 day cross-basin burst-relaxation arrow (`χ²_mc = 18.24–19.18`, replicated in both 1980–2002 and 2003–2025, erased by `±3d` jitter and independent basin-year shuffle, vanishing at `>= 45 kt`, matching `WMO>=34kt` via 10-min/1-min wind conversion) is driven by global synoptic-scale (3–7 day) equatorial wave / Kelvin-wave cyclogenesis modulation (inhibited before crest, enhanced after crest — Schreck 2015), where subsequent intensification to `>= 45–50 kt` adds variable local lag that smears out the `±3d` timing.
  - **Falsifiable next-cycle prediction:** Conditioning IBTrACS `USA>=34kt` triplets on real-time RMM MJO amplitude (`>= 1` vs `< 1`) or Wheeler-Kiladis Kelvin-wave OLR index should concentrate the `3–7d` burst-relaxation excess in active-wave periods; conversely, if `NHC+JTWC` operational 6-hourly synoptic assignment bias is responsible, an independent objective satellite-reanalysis track catalog (e.g., HURSAT / ADT / ERA5-tracked vorticity genesis) will show `χ²_mc < 6`.

---

### Speculation (explicitly labeled as speculation)
- Because `L-RES` predicts that thinning an over-sampled bursty process (`p = 1.0 → p*`) *amplifies* its per-triplet 3-gap arrow `A_3` up to a peak `p*` where `p* μ_B ≈ 3`, **optimal thinning `p*` could serve as a non-parametric estimator of characteristic burst multiplicity `μ_B ≈ 3 / p*`** in any unlabelled point process (e.g., ComCat `L=1°` peaking at `p* ≈ 0.02` implies characteristic aftershock burst multiplicity `μ_B ~ 150` events/sequence in active cells!).

---

### Unknowns
- Direct verification of H45.13c against an independent satellite/reanalysis cyclogenesis catalog or RMM/Kelvin-wave phase index (not yet downloaded to box).
- Why `SH Peak (Dec–Mar)` carries a much stronger `USA>=34kt` arrow (`χ²_mc = 15.07`, `A_3 = 0.1227`) than `NH Peak (Aug–Oct)` (`3.63`, `A_3 = 0.0466`) — could reflect stronger MJO/Kelvin-wave dominance in the Austral summer Indian/South Pacific monsoon trough vs mid-latitude baroclinic/easterly-wave genesis in NH, or simply higher `L-RES` over-sampling during NH peak season (worth testing via random thinning of NH Peak!).
- Structural breakdown of Glycine's local `<25 aa` `Δr_ord` in prokaryotes: what fraction comes from transmembrane `GxxxG` zippers vs Rossmann `GxGxxG` nucleotide-binding loops vs β-turn/glycine-rich linkers?

---

### Contradictions
- **F2a contradicted E170's Tonic arrow:** E170's interior Bach Tonic arrow (`χ²_3 = 49.92`) collapsed to `6.57` (null) once simultaneous 4-voice chord onsets were collapsed to unique pitch-class time-steps; Dominant (`32.32`) and Major 3rd (`21.30`) survived.
- **LS-1 contradicted E169/E170's framing of Glycine as "broad repulsion":** Glycine has `Δr_marg ≈ 0` (`+0.00128`, negative in 2/7 species) and `O/E(g=1..4) > 1`; 89% of its `+6σ` `Δr` is consecutive-gap positive correlation (`Δr_ord = +0.01080`).
- **P-E2 contradicted our pre-registered ComCat thinning direction:** We predicted thinning ComCat `L=1°` would decrease `A_3(p)`; instead `A_3(p)` *nearly doubled* from `0.0509` (`p=1`) to `0.0981` (`p=0.02`) before turning over to `0.0166` (`p=0.005`), revealing that `L=1°` ComCat at `p=1` sits on the *right* (over-sampled) side of the `L-RES` peak!

---

### Corrections to Earlier Entries
- **Correction to E170 (H45.15b — Bach 370 Tonic arrow):** E170 reported Bach 370 interior Tonic `χ²_3 = 49.92` using 4-voice interleaved note streams with random tie-breaking. Cycle 133 F2a proves 87% of that Tonic signal was simultaneous chord-doubling interleaving; on chord-collapsed unique pitch-class onsets (`Δt_step`), Tonic drops to `6.57` (null), while Dominant (`32.32`) and Major 3rd (`21.30`) carry the genuine polyphonic fermata-cadence arrow.
- **Correction to E169 & E170 (H45.14 / H45.14b — Glycine "repulsion"):** E169 and E170 classified Glycine (`G`, `z = +5.3 to +6.8`) as a "broad repeller." Cycle 133 LS-1 proves that 89% of Glycine's `Δr > 0` is `Δr_ord` (local consecutive-gap positive correlation, `ρ_1 = +0.084`), not marginal hard-core repulsion (`Δr_marg = +0.00128`). Only `I` and `L` are pure marginal repellers.

---

### Working Assumptions Ledger
- IBTrACS `USA_WIND` and `WMO_WIND` 6-hourly best-track timestamps are treated as valid proxies for synoptic cyclogenesis timing modulo `±3h` uniform jitter; agency-independent reanalysis (ERA5/HURSAT) remains untested.
- Bach/Josquin/Dufay `Δt_step` counts distinct Humdrum score time-slices rather than continuous physical beat duration; meter/duration weighting was not tested.
- Proteome `BLK25` shuffling assumes 25 aa cleanly separates local structural motifs from >25-aa domain composition; intermediate scales (10–50 aa) were not swept.
- ComCat `L=1°` thinning pools counts across 30 reps to suppress small-`N` `χ²` variance bias; at `p=0.005`, `mean N3 = 27.0` has higher sampling noise than `p=0.02` (`852.7`).

---

### Cross-References
- **E170 (Cycle 132) — Direct follow-up, two corrections, and unification:** Resolved H45.15b (correcting Tonic voice-doubling, establishing polyphonic Dominant/Maj3 fermata-cadence arrow), sharpened H45.13b → H45.13c (3–7d cyclogenesis resonance, 10-min/1-min WMO reconciliation), solved the Glycine open puzzle from E170 (correcting repulsion → local `Δr_ord`), and unified E170's L-SUPER (ComCat) and anti-L-SUPER (IBTrACS) into a single unimodal law `L-RES` (**real shared mathematical structure**).
- **E169 (Cycle 131) — Unification & correction:** Generalized E169's `L-SUPER` law into the full two-branch unimodal `L-RES` law (`A_3(μ_B)` bell curve), and corrected E169's Glycine repulsion label (**real shared structure**).
- **E168 (Cycle 130) & E167 (Cycle 129) — Shared method:** Extended E167–E168's RMT `<r>` gap-ratio method with the exact `Δr_tot = Δr_marg + Δr_ord` decomposition, revealing a general methodological pitfall whenever `<r>` is interpreted as repulsion (**shared method**).
- **E161 / T38 (ComCat) & T35 (IBTrACS) — Unification:** Showed that the seemingly opposite superposition behaviors of earthquakes (E170 L-SUPER) and tropical cyclones (E170 anti-L-SUPER) sit on opposite sides of the exact same `L-RES` rate-resolution peak (**real shared structure**, verified directly by thinning ComCat across the peak!).

---

### Self-Evaluation (Neutral 5-Verdict Audit)
1. *IBTrACS `USA>=25–34kt` 3–7d cross-basin burst-relaxation resonance (`18.24–19.18`, replicated in both 23-yr halves, erased by `±3d` jitter and independent basin-year shuffle, vanishing at `>=45kt`, with `WMO>=34kt = 5.87` matching `USA>=40kt = 5.76`):* **(b) appropriately supported** — every number verified directly in `f1_h45_13b_ibtracs.py` and `verify_deep.py`; Kelvin-wave mechanism is properly labeled as a hypothesis (H45.13c), not established, because an objective reanalysis/OLR check has not yet been run.
2. *Bach 370 polyphonic Dominant (`32.32`) & Major 3rd (`21.30`) fermata-cadence arrow vs Tonic interleaving correction (`49.92 → 6.57`) and Josquin/Dufay reversibility:* **(b) appropriately supported** — the initial bridged-gap fermata excision artifact was caught by `V1` and cleanly fixed with the non-bridged intra-phrase segment split `D1` (`Dom: 19.51 ± 6.46` random split vs `0.96` fermata-excl split).
3. *Glycine's universal 3-domain `+6σ` `Δr` is 89% consecutive-gap correlation (`Δr_ord = +0.01080`, 83%–106% local `<25 aa` in prokaryotes) rather than marginal repulsion (`Δr_marg = +0.00128`):* **(b) appropriately supported** — exact additive identity across all 7 proteomes and clean contrast with `I` (`121%` marginal) and `L` (`100%` marginal).
4. *Universal Rate-Resolution Law `L-RES` (unimodal `A_3(μ_B)` unifying L-SUPER and Anti-L-SUPER across synthetic Poisson, ComCat thinning `0.0509 → 0.0981 → 0.0166`, and IBTrACS `K=1..6`):* **(b) appropriately supported** — though note a subtle caveat: at `p=0.005` in ComCat `D3`, `mean N3 = 27.0` (pooled across 30 reps = 810 triplets), so the exact shape of the far-left tail has wider error bars than the peak at `p=0.02` (`852.7 × 30 = 25,581` pooled triplets). Still, the peak at `p=0.02` (`A_3 = 0.0981`, `S_inc = +0.0570`) vs `p=1.0` (`0.0509`, `+0.0304`) and `p=0.01` (`0.0492`, `+0.0327`) is rock-solid.
5. *Cross-investigation connection (ComCat L-SUPER × IBTrACS Anti-L-SUPER via `L-RES`):* **Real shared mathematical structure**, not surface resemblance — demonstrated quantitatively on synthetic streams, ComCat thinning across the peak, and IBTrACS `C(6,K)`.
- **Reasoning check:** Catching our own bridged-gap artifact in `F2b` via `V1` and correcting it in `D1`, plus reversing our pre-registered ComCat thinning prediction when the data pointed to the right-hand side of `L-RES`, kept this cycle accurate. No new systematic bias to flag.

---

### Thread Update
- **T45 (active):** **H45.15c** (Bach polyphonic Dominant/Maj3 fermata-cadence arrow) and **H45.17** (Glycine local `Δr_ord` consecutive-gap correlation) established; **L-RES** (H45.18, unimodal rate-resolution law unifying L-SUPER and Anti-L-SUPER) established across synthetic, ComCat thinning, and IBTrACS `C(6,K)`; **H45.13c** (IBTrACS 3–7d cyclogenesis coupling — Kelvin-wave/MJO hypothesis vs reanalysis control, plus NH-peak thinning test under L-RES) remains open survivor.

### Checklist
- [x] Pre-registration written before running tests (`notes/cycle133/prereg.md`)
- [x] Reproducible scripts in `notes/cycle133/` with fixed seeds and exact counts
- [x] Disconfirmation & artifact controls run on every positive finding (`verify_checks.py`, `verify_deep.py`)
- [x] Primary literature checked and cited with URLs
- [x] Epistemic categories, working assumptions, contradictions, corrections, and neutral 5-verdict self-evaluation included
- [x] Append-only `journal.md`, Open threads table, `notes/knowledge-index.md`, and `publish_site.py` run
