# Cycle 127 (E165) Pre-Registration
Written: 2026-12-21 PT (before fetching new corpora or running any tests)

## FU-1 (SURVIVOR FOLLOW-UP — H45.6, T45 × T08 × T13): 3–1 Junction-Dinucleotide Control & Cross-Kingdom Test of 5'→3' Synonymous Codon-Rank Probability Current
- **Background:** E164 found E. coli K-12 interior CDS (stripping 30 N-term + 10 C-term codons, 3,951 genes) have S_inc = +0.003331 (z=+7.05) and conserved 3-tier current J10 = -2,866 (z=-6.28), surviving within-gene synonymous shuffle at z_syn = +10.98 (J10 z_syn = -12.73), 4.4x stronger in top-20% optimal-codon genes.
- **Competing Hypotheses:**
  - **H45.6a (Pure 3–1 junction dinucleotide artifact):** The entire codon-rank current is a byproduct of 3–1 boundary dinucleotide frequencies b3(i)|b1(i+1) combined with codon rank ordering.
  - **H45.6b (True 5'→3' ribosomal / translational codon-pair current):** A significant synonymous codon-rank current persists after preserving exact 3–1 junction dinucleotide counts within each gene, and replicates across all three domains of life with expression enhancement.
- **Datasets:** E. coli K-12 (on disk) + NCBI RefSeq primary CDS for B. subtilis 168 (Gram+ bacterium), S. cerevisiae S288C (eukaryote, no CpG methylation), M. jannaschii DSM 2661 (low-GC archaeon), H. volcanii DS2 (high-GC archaeon), and H. sapiens CCDS (vertebrate eukaryote with CpG methylation).
- **Pre-registered Predictions:**
  - **P-FU1a (E. coli 3–1 dinucleotide-preserving synonymous MCMC shuffle):** Preserving exact AA sequence, exact gene codon counts, AND exact per-gene 4x4 3–1 junction dinucleotide counts b3(i)|b1(i+1). Under H45.6a: |z_syn+dinuc| < 2.5 for S_inc and J10. Under H45.6b: |z_syn+dinuc| > 3.0 in same direction (S_inc > 0, J10 < 0), stronger in top-20% optimal-codon genes.
  - **P-FU1b (Cross-kingdom replication):** Under H45.6b, >=4/5 new organisms show |z_syn| > 3.0 on interior CDS, and >=3/5 retain |z_syn+dinuc| > 3.0. Under H45.6a, raw current varies with GC/CpG dinucleotide bias and collapses under 3–1 dinucleotide preservation.
  - **P-FU1c (Frame +1 control):** Out-of-frame (+1) triplets do not reproduce the in-frame synonymous current.

## LS-1 (T13 × T45): Directional Pitch-Rank Probability Currents & Octave-Folding Rank-Inversion in J.S. Bach's 370 Four-Part Chorales
- **Dataset:** craigsapp/bach-370-chorales (370 Humdrum .krn four-part chorales; Soprano, Alto, Tenor, Bass).
- **Predictions:**
  - **P-LS1a:** Octave-folded pitch-class (mod 12) rank sequences (consecutive non-repeated note events per voice) show strong directional current (|z_S| > 5, |z_J| > 5) in Soprano and Bass, with distinct magnitude or sign between Bass (root motion) and Soprano (stepwise melody).
  - **P-LS1b (Octave-unfolding counterfactual = musical Morphological Rank-Inversion):** Unfolding pitch classes (12 states) into absolute MIDI pitches (~25–35 states) significantly shifts or inverts S_inc and J10 across the 370 chorales (paired Wilcoxon p < 1e-4).
  - **P-LS1c:** Minor-key chorales differ significantly in current magnitude from Major-key chorales (Mann-Whitney p < 0.01).

## LS-2 (T24 × T43 × T45): Beyond the Photoevaporation Valley — Within-System Exoplanet Size-Ordering (b_within) for Outer Pairs (P1 > 20 d) & Mutual-Detectability SNR Censoring
- **Dataset:** Kepler KOI cumulative table already on box (notes/cycle126 or NASA Exoplanet Archive).
- **Predictions:**
  - **P-LS2a:** If photoevaporation drives within-system radial size ordering (b_within = +0.211 in E164), b_within and S_inc(R) collapse near 0 for outer pairs (P1 > 20 d, beyond the Fulton radius valley).
  - **P-LS2b (Mutual-detectability SNR floor control):** Because transit SNR ~ R_p^2 P^(-1/3) implies R_min ~ P^(+1/6) = P^(+0.167), requiring that the inner planet would still exceed SNR_cut (>=15) if placed at the outer planet's period P2 (SNR1 * (P1/P2)^(1/3) >= SNR_cut) cuts b_within by >50% (or eliminates it for P1 > 20 d). Survival of b_within > +0.10 (p < 1e-3) under BOTH P1 > 20 d and mutual-SNR censoring would point to a primordial core-accretion/migration radial gradient.

## LS-3 (T04 × T44 × T45): Reversible Coarse-Graining of an Irreversible Chaotic Map — Gauss Continued-Fraction Map x_{n+1} = {1/x_n} vs Partial Quotients a_n and Perturbed Map {(1+eps)/x_n}
- **Predictions:**
  - **P-LS3a:** Analytical S_inc(x) under the Gauss measure dx/((1+x)ln 2) is strongly non-zero and matches numerical orbits of pi, 2^(1/3), gamma, and random reals within 2 sigma, whereas their partial quotients a_n = floor(1/x_{n-1}) have S_inc(a), tau_rev(a), J10(a) all consistent with 0 (|z| < 2.5) due to the symmetric natural extension measure dx dy / ((1+xy)^2 ln 2).
  - **P-LS3b (Fragility to perturbation):** Perturbing the map to T_eps(x) = {(1+eps)/x} at eps = 0.05 immediately breaks the time-reversibility of the integer digits a_n (|z_S(a)| > 5 or |z_J(a)| > 5).
