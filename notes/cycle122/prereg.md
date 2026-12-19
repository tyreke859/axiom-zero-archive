# Cycle 122 (E160) Pre-Registration — 2026-12-19

Four cross-archive long shots, pre-registered prior to running any test script.

## LS-1 (T08 x T13 — H45.1: Frequency-Weighted Genetic Code Error Channel & +/-1 Frameshift Optimality)
- **Question:** Does weighting sense codons by universal proteome amino-acid frequencies (UniProtKB/Swiss-Prot composition) push the Standard Genetic Code (SGC) strictly deeper into the error-minimizing tail relative to uniform codon weighting — and specifically beyond codon-degeneracy correlation? And does SGC beat random block-preserving codes on +/-1 frameshift polar-requirement MSE?
- **Nulls:**
  1. N = 100,000 random block-preserving codes (permuting the 20 AAs across the 20 sense blocks; Haig-Hurst / Freeland-Hurst polar requirement scale).
  2. N = 10,000 permutations of the 20 AA proteome frequencies across the 20 AAs (holding SGC fixed) to isolate AA identity placement from block degeneracy.
- **Predictions:**
  - **P1a:** z_freq - z_unif <= -0.5 (proteome-frequency weighting makes SGC at least 0.5 sigma more extreme than uniform weighting).
  - **P1b (decisive):** Holding SGC fixed, the real proteome frequency vector yields a more negative z_freq than >=95% of 10,000 AA-frequency permutations (p_perm < 0.05).
  - **P1c (+/-1 frameshift):** Under uniform sense-codon transitions, SGC's +/-1 frameshift polar-requirement MSE lies in the bottom 5% (p < 0.05) of 100,000 random block-preserving codes.

## LS-2 (T44 x T11/T09 — H44.2: Solving the 4-15% c_obs/c_th Shortfall Across p-adic Maps)
- **Question:** Why did E159 find c_obs / c_th in [0.847, 0.958] across 5 p-adic maps? Is it Rayleigh bias on |f_hat| (H44.2a) or an exact first-passage / discrete-step cumulant effect (H44.2b)?
- **Tests:**
  1. Re-analyze E159's exact `exp1a.out` and `exp1b.out` using phase-locked real projection R_k(P) = Re[f_hat_P(k) * exp(+i * theta_th(P))] instead of |f_hat_P(k)|.
  2. Simulate an i.i.d. first-passage random walk with the exact same (p, a, q_up) parameters as the 5-adic, 7-adic, 3-adic, and 2-adic maps (zero arithmetic correlation) and measure its decay slope c_iid / c_th.
- **Predictions:**
  - **P2a (H44.2a):** Phase-locked R_k(P) moves at least 3 of 4 measured maps into c_obs / c_th in [0.95, 1.05].
  - **P2b (H44.2b):** The i.i.d. first-passage random walk reproduces c_obs / c_th within +/-0.03 (testing discrete first-passage vs arithmetic p-adic correlation).

## LS-3 (T13 x T15 x T25 x T18 x T09 — H46.1: Time-Reversal Asymmetry Across Physical & Informational Sequences)
- **Question:** Stationary Gaussian processes (used as nulls in T20, T25, T32) are strictly time-reversible. Which physical and informational sequences in the archive break time-reversal symmetry, and do content-word bursts in human novels show Omori-like asymmetric decay (P(tau_{i+1} > tau_i) > 0.5)?
- **Datasets:** HadCET daily temperature 1772-2025 (`notes/cycle62/cet_daily.txt`), Earth LOD 1962-2026 (`notes/cycle43/eopc04.txt`), 40 Gutenberg novels (`notes/cycle119/pg*.txt`), global earthquakes raw & 30d/200km declustered (`notes/cycle100/glob_*.csv`).
- **Statistics:**
  - Continuous series (deseasonalized + linearly detrended): S_inc = P(dx_t > 0) - 0.5 (excluding 0), and robust cross-increment asymmetry tau_rev = mean[sign(dx_t)*dx_{t+1} - dx_t*sign(dx_{t+1})], with moving-block bootstrap (B=2000, block=30 days) for z-scores.
  - Event intervals: A_gap = P(tau_{i+1} > tau_i | tau_{i+1} != tau_i) - 0.5.
- **Predictions:**
  - **P3a (HadCET):** |S_inc| >= 0.01 with block-bootstrap |z| > 4 (strong time-irreversibility, falsifying time-reversible Gaussian null).
  - **P3b (LOD):** Time-reversible (|z| < 2.5 on both S_inc and tau_rev).
  - **P3c (Gutenberg 40 novels, top-30 content words per book):** Mean A_gap > +0.005 across books, one-sample t-test & Wilcoxon p < 0.001 (Omori-like sudden onset -> gradual decay).
  - **P3d (Global earthquakes control):** Raw A_gap > +0.05 (z > 10), collapsing to |A_gap| < 0.01 after 30d/200km declustering.

## LS-4 (T39 x T36 x T05 x T41 — H39.9 & H47.1: Decimal-Heaping & Last-Digit Entropy as Catalog Pipeline Detector)
- **Question:** Does altitude decimal heaping in CNEOS explain H39.9 (heaped-altitude PM concentration) via the late-2017 sensor change or via an intra-era pipeline split? And does last-digit heaping in RGO/NOAA sunspot areas detect the 1976 RGO->NOAA splice (E079) and ~1997 practice change (E136)?
- **Predictions:**
  - **P4a (CNEOS):** Integer-heaped altitude fraction drops by >=15 percentage points in 2018+ vs 2012.56-2017.99 (Fisher p < 0.001), AND within 2012.56-2017.99 alone, heaped vs non-heaped altitudes still separate the PM velocity-solution log-odds coefficient by >0.4.
  - **P4b (Sunspot areas, 1874-2016):** Fraction of whole-spot areas ending in 0 or 5 (f_05) shows a step-change jump |Delta f_05| >= 0.05 (p < 0.001) at 1976 (1977-1996 vs 1956-1975) and/or at 1997 (1997-2016 vs 1977-1996).
