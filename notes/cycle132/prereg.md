# Pre-Registration — Cycle 132 (Entry E170, 2026-12-25 PT)

Pre-registered BEFORE running any Cycle 132 test scripts.
Date: 2026-12-25 (Pacific Time).
Threads: T45 (cross-investigation time-reversal asymmetry, L-SUPER, L-ARRIVAL), T35 (IBTrACS tropical cyclones), T08 (3-domain proteomes), T10 (primes), T13 (prose & music), T38 (ComCat earthquakes).

## Epistemic & Statistical Standards
- All scripts live in `/workspace/axiom-zero/notes/cycle132/` and run under `/workspace/axiom-zero/.venv/bin/python`.
- Fixed seeds for all Monte Carlo / permutation / tie-breaking runs; exact numbers reported with sample sizes, z-scores, and empirical p-values.
- Causal openness: every positive signal is paired with explicit disconfirmation / artifact controls; null results are reported cleanly.
- Working assumptions ledger: track finite-sample bias, quantization/tie-breaking artifacts, agency/reporting inhomogeneities, low-complexity repeat inflation, and spatial-cell boundary effects.

## Program

### 1. Survivor Follow-up 1 — H45.13 (T35 × T45): IBTrACS Tropical Cyclone 3-Gap Arrow
Data: `/workspace/axiom-zero/notes/cycle89/ib80.csv` (IBTrACS v04r01, 1980–2025, main tracks) and `genesis.csv`.
Metric: 3-gap ordinal motif asymmetry `χ²_3 = Σ_{m∈{1..3}} (n_m − n_{rev(m)})² / (n_m + n_{rev(m)})` over the 3 time-reversal pairs `(012 vs 210), (021 vs 120), (102 vs 201)`, plus L2/TV effect size `A_3 = ½ Σ |p_m − p_{rev(m)}|` and `S_inc = P(g_{i+1} > g_i) − P(g_{i+1} < g_i)`, always averaged over M=200 ±3h uniform de-quantization jitter draws (and also checking exact unjittered vs jittered).
- **F1a (Agency & Threshold Diagnosis):** Compare `def=usa` (USA_WIND>=34 kt) vs `def=any` (first main-track fix) vs `def=wmo` (WMO_WIND>=34 kt), stratify by genesis/peak intensity threshold (all tracks, >=25 kt TD, >=34/35 kt TS, >=64 kt Cat-1+) and by reporting agency/basin. Inspect the exact 6-motif frequency vector to see which motif pairs drive `χ²_3` and diagnose why `def=usa` (18.79–19.46) >> `def=any` (5.95).
  - Falsification / artifact criterion: If `χ²_3` is driven by a single agency reporting convention, a specific intensity-threshold entry artifact, or disappears under `def=wmo` / Cat-1+ while showing no consistent motif pattern, downgrade H45.13 to an agency/threshold artifact.
- **F1b (Intraseasonal / MJO Envelope Null):** Fit inhomogeneous Poisson rate `λ(t)` to `def=usa` (global and per-basin) via Gaussian kernel smoothing at bandwidths `σ ∈ {7, 15, 30, 45, 60}` days (both periodic DOY and full 1980–2025 calendar time `t`). Simulate N=1000 inhomogeneous Poisson realizations per σ to obtain empirical p-values for `χ²_3`, and directly measure the skewness/sawtooth asymmetry of `λ(t)` itself (e.g. `P(λ'(t)>0) − P(λ'(t)<0)` and 3-gap `χ²_3` of the simulated envelope).
  - Decision criterion: If `σ = 15–45 d` inhomogeneous Poisson reproduces `χ²_3` (empirical p > 0.05) AND `λ(t)` is sawtooth-asymmetric, the arrow is an intraseasonal/MJO envelope effect; if observed `χ²_3` still exceeds the `σ = 7–30 d` kernel-smoothed null (p < 0.01), storm-to-storm triggering/refractory dynamics remain supported.
- **F1c (L-SUPER Single-Basin Test):** Compute per-basin `χ²_3`, `S_inc`, and `A_3` for WP, NA, EP, SI, SP, NI individually, and compare against global superposition and year-shuffled cross-basin superposition (preserving each basin's exact intra-season timing while shuffling years across basins).
  - Prediction under intra-basin physics + L-SUPER: Single basins have LARGER `A_3` than global superposition, and superposing basins erodes `A_3`. If global `A_3` > single-basin `A_3`, then cross-basin seasonal phasing (e.g. NH+SH combined annual envelope) is creating or amplifying the arrow.

### 2. Survivor Follow-up 2 — H45.14 (T08 × T45): 3-Domain Amino-Acid Inter-Arrival Spacing Law (L-ARRIVAL)
Data: 7 NCBI proteomes across 3 domains (`ecoli_cds.fna`, `bsubtilis_cds.fna`, `btheta_cds.fna`, `mjannaschii_cds.fna`, `hvolcanii_cds.fna`, `scerevisiae_cds.fna`, `hsapiens_ccds.fna`).
Metric: Mean spacing ratio `<r> = <min(g_i, g_{i+1}) / max(g_i, g_{i+1})>` for each amino acid's inter-arrival gaps `g_i`, compared against within-protein random permutation (`Δr = <r>_obs − <r>_perm`, z-score over permutations).
- **F2a (Adjacent-Pair Exclusion Control, g >= 2):** Recompute `Δr` and z-scores restricting to gaps `g >= 2` (both on the subsequence of gaps >= 2 and by merging/excluding g=1 runs), and separately compute the homodipeptide ratio `O/E(g=1)` for all 20 AAs across 7 species.
- **F2b (Repeat-Masking Control):** Mask low-complexity / tandem repeats across all 7 proteomes: (i) homopolymer runs >= 4 identical residues, (ii) short-period tandem repeats (period 1–6 repeated >= 3 times, catching collagen G-X-Y and C2H2 zinc-finger motifs), and (iii) local Shannon-entropy window masking (window=15, H < 2.2 bits). Recompute `Δr` and z-scores on the masked sequences.
- **F2c (Mechanism Separation — Macro-Patch vs Local Periodicity & Charge Asymmetry):** Compare within-protein global permutation against local-block permutation (shuffling inside non-overlapping 25-aa and 30-aa windows).
  - Pre-registered prediction: If K/R/H clustering is macro-patch architecture (IDRs, NLS, nucleic-acid binding), local-block permutation erases K/R/H clustering (`|Δr_block| << |Δr_global|`). If I/L repulsion is local secondary-structure periodicity (α-helix g=3,4 or β-strand g=2), I/L repulsion survives local-block permutation and exhibits excess `O/E(g)` at `g ∈ {2,3,4}`.
  - Full 20-AA charge contrast: Compare basic (K, R, H) vs acidic (D, E) across all 7 species (including halophilic archaeon *H. volcanii* where acidic residues dominate proteome surface charge).

### 3. Bold Long Shot 1 — H45.15 (L-ARRIVAL × L-IRREV): Symbol-Class 3-Gap Directional Arrows Across Prose, Music, and Proteins
- **P-A1 (Prose — Gutenberg 10 novels):** For top function words (`the, of, and, to, in, a`) vs top topic-clustered content nouns/names (Δr < 0), compute inter-arrival `Δr` and 3-gap `χ²_3`, `A_3`, `S_inc`. Pre-registered prediction: topic-clustered content words show a burst-then-decay 3-gap arrow (`χ²_3 >> 3, p < 0.01`) while syntax-repelled function words remain time-reversible (`χ²_3 ≈ 3`).
- **P-A2 (Music — Bach 370 & Josquin 476):** Measure per-pitch-class (mod 12, and transposed relative to piece final/tonic) inter-arrival `Δr` and 3-gap `χ²_3` with random tie-breaking for simultaneous chord onsets (averaged over 50 random tie-break seeds). Test whether tonic/dominant vs chromatic/passing pitch classes split on spacing `Δr` and directional arrow `χ²_3`.
- **P-A3 (Proteins — 7 proteomes):** Test whether clustered basic residues (K/R/H) show an N-to-C directional 3-gap arrow (`χ²_3 >> 3`) while repelled I/L/N stay N-to-C symmetric. Run both full proteins and N-terminal-trimmed (skip first 50 aa) and C-terminal-trimmed (skip last 50 aa) controls to isolate signal/targeting peptides vs bulk sequence asymmetry.

### 4. Bold Long Shot 2 — H45.16 (Inverse L-SUPER): Prime Residue-Class Splitting (mod q) & ComCat Spatial-Scale L-SUPER
- **P-B1 (Primes mod q, T10 × T45):** Generate primes up to `5 × 10^7` (or `10^8`, taking `p >= 10^5` to avoid small-prime transients) in numpy. For `q ∈ {3, 4, 6, 8, 10, 12, 30}`, compute inter-arrival `Δr` (in prime-index gaps) and 3-gap `χ²_3` for each coprime residue class `a mod q`.
  - Test: (i) how `Δr` scales with `φ(q)` (inverse L-SUPER), (ii) whether quadratic residues (QR) vs quadratic non-residues (QNR) mod q explain the 3,7 vs 1,9 mod-10 asymmetry (following Lemke Oliver & Soundararajan 2016), and (iii) whether single residue classes remain time-reversible (`χ²_3 ≈ 3`).
- **P-B2 (ComCat Spatial L-SUPER Scaling, T38 × T45):** Using ComCat M>=4.5 catalogs on box (`glob_2025.csv` and multi-year `glob_*.csv` check), compute static `|Δr|`, directional `χ²_3`, and effect size `A_3` across spatial cell sizes `L ∈ {0.5°, 1°, 2°, 5°, 10°, 30°, global}` (plus fixed-N matched-sample control so `χ²_3` isn't confounded by total event count). Test whether directional `A_3 / χ²_3` erases at a smaller spatial scale than static `|Δr|` as predicted by L-SUPER.
