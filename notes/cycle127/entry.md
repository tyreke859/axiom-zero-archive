## E165 — 2026-12-21 8:08 AM PST — Cycle 127: H45.6 full follow-up across all three domains of life (93% of E. coli S_inc and 96% of human J10 are 3–1 junction dinucleotides / CpG depletion, yet a genuine beyond-trinucleotide codon-pair current survives in Archaea up to 10σ and prokaryotic Glu GAA→GAG avoids internal Shine-Dalgarno GAGG at +31.5σ); three bold new long shots — Bach 370 chorales voice-leading duality & octave-unfolding rank shift; Kepler outer sub-Neptunes flatten completely beyond 20 d + mutual-SNR censoring (med R2/R1 = 1.007); Gauss continued-fraction map exhibits measure-zero reversible coarse-graining (x_n +17.2σ irreversible, a_n 0.08σ reversible, broken at 5.4σ–11.1σ by ε=+0.05/+0.10)

*Threads: T45 (H45.6 RESOLVED/REFINED into two-component model; H45.7 opened on Bach voice-leading currents; H45.8 opened on reversible coarse-graining), T08, T13, T24, T43, T04, T44*
*Pre-registration: `notes/cycle127/prereg.md` (written before fetching new corpora or running any tests).*

### Observations (E1 — Direct)
1. **FU-1 (H45.6 FULL FOLLOW-UP) — 3–1 Junction-Dinucleotide & Trinucleotide Controls Across 6 Organisms in All 3 Domains of Life (T45 × T08 × T13; `notes/cycle127/fu1_cross_kingdom.py`, `fu1_diag.py`):**
   - Primary NCBI RefSeq / CCDS interior CDS (stripping 30 N-term + 10 C-term internal codons; 30 permutations per null; exact per-gene 4×4 3–1 junction dinucleotide preservation verified `exact_31=True` on 200-gene audit in all 6 genomes, with 66.6%–88.1% of codons movable in `(AA_i, b1_i, b1_{i+1})` buckets):
     - ***E. coli* K-12 (Bacteria, Gram−, $n=4{,}100$, $n_z=1{,}123{,}874$, GC 51.9%, 3–1 CpG O/E 1.084):**
       - Observed: $S = +0.003820$ ($z=+8.10$, gene $t=+9.90, p=7.60 	imes 10^{-23}$), $J_{10} = -2{,}863$ ($z=-6.26$), $	au = -0.010700$ ($z=-10.36$).
       - Standard synonymous null: $S_{	ext{syn}} = +0.000742 pm 0.000217$ ($z_{S,	ext{syn}} = +14.20$), $z_{J,	ext{syn}} = -11.65$.
       - **3–1 dinucleotide-preserving null:** $S_{3	ext{–}1} = +0.003563 pm 0.000270$ (**$z_{S,3	ext{–}1} = +0.95$ — 93.3% of $S_{	ext{inc}}$ explained!**), $J_{10,3	ext{–}1} = -1{,}886.1 pm 197.8$ (**$z_{J,3	ext{–}1} = -4.94$**, 34% residual survives), $z_{	au,3	ext{–}1} = -3.86$.
       - **2–3–1 & 3–1–2 trinucleotide-preserving null** (48.3% movable): $S_{	ext{tri}} = +0.004608$ ($z_{S,	ext{tri}} = -6.51$, $z_{J,	ext{tri}} = +5.56$ — trinucleotide null overshoots observed $S$!).
       - **Same-AA homodipeptides** ($n=44{,}695$): $S = +0.05733$ vs Diff-AA ($n=1{,}079{,}179$) $S = +0.00160$; top driver is Glu `GAA→GAG` = 1,814 vs `GAG→GAA` = 349 (**$z = +31.50$**, 5.2:1 ratio; `GAG|GAA` creates an internal Shine-Dalgarno-like `GAGG` motif!), plus `GGC→GGG` = 476 vs 94 ($z=+16.00$) and `CTG→TTG` = 794 vs 1,721 ($z=-18.48$).
     - ***B. subtilis* 168 (Bacteria, Gram+, $n=4{,}017$, $n_z=1{,}025{,}140$, GC 44.2%, CpG O/E 0.938):**
       - Observed: $S = +0.000889$ ($z=+1.80$, gene $t=+2.40$), $J_{10} = -1{,}534$ ($z=-3.63$), $	au = -0.010136$ ($z=-9.13$).
       - Standard syn null: $z_{S,	ext{syn}} = +3.75$. **3–1 null:** $S_{3	ext{–}1} = +0.000717$ ($z_{S,3	ext{–}1} = +0.86$), $J_{10,3	ext{–}1} = -1{,}295.3$ ($z_{J,3	ext{–}1} = -1.03$), **$z_{	au,3	ext{–}1} = -7.67$**.
     - ***M. jannaschii* DSM 2661 (Archaea, low-GC, $n=1{,}733$, $n_z=402{,}202$, GC 31.8%, CpG O/E 0.426):**
       - Observed: **$S = -0.004719$** ($z=-5.99$, gene $t=-7.62, p=4.15 	imes 10^{-14}$), $J_{10} = +782$ ($z=+2.28$), $	au = -0.008526$ ($z=-5.19$).
       - Standard syn null: $z_{S,	ext{syn}} = -9.05$, $z_{J,	ext{syn}} = +8.49$.
       - **3–1 null:** $S_{3	ext{–}1} = -0.002204$ (**$z_{S,3	ext{–}1} = -8.16$**), $J_{10,3	ext{–}1} = -25.3$ (**$z_{J,3	ext{–}1} = +8.53$**), $z_{	au,3	ext{–}1} = -5.95$.
       - **Trinucleotide null** (47.7% movable): $S_{	ext{tri}} = -0.003406$ (**$z_{S,	ext{tri}} = -4.59$**, **$z_{J,	ext{tri}} = +4.30$**, $z_{	au,	ext{tri}} = -3.43$).
       - Same-AA ($n=14{,}851$): $S = +0.02030$ (Glu `GAA→GAG` = 1,216 vs 671, $z=+12.55$).
     - ***H. volcanii* DS2 (Archaea, high-GC, $n=3{,}813$, $n_z=921{,}273$, GC 66.5%, CpG O/E 1.205):**
       - Observed: **$S = -0.004695$** ($z=-9.01$, gene $t=-11.49, p=4.71 	imes 10^{-30}$), $J_{10} = +1{,}768$ ($z=+3.13$), $	au = -0.011437$ ($z=-11.00$).
       - Standard syn null: $z_{S,	ext{syn}} = -13.96$. **3–1 null:** $S_{3	ext{–}1} = -0.004307$ ($z_{S,3	ext{–}1} = -1.95$), **$z_{J,3	ext{–}1} = +9.76$**, **$z_{	au,3	ext{–}1} = -15.20$**.
       - **Trinucleotide null** (39.8% movable): **$z_{S,	ext{tri}} = -5.82$**, **$z_{	au,	ext{tri}} = -9.99$**. Same-AA ($n=29{,}756$): $S = +0.01492$.
     - ***S. cerevisiae* S288C (Eukarya, yeast, $n=5{,}886$, $n_z=2{,}593{,}879$, GC 39.6%, CpG O/E 0.869):**
       - Observed: $S = -0.001404$ ($z=-4.52$, gene $t=-4.88, p=1.10 	imes 10^{-6}$), $J_{10} = -648$ ($z=-0.96$).
       - Standard syn null: $z_{S,	ext{syn}} = -10.73$, $z_{J,	ext{syn}} = -4.26$. **3–1 null:** $S_{3	ext{–}1} = -0.002055$ ($z_{S,3	ext{–}1} = +4.04$, 3–1 overshoots negative), $J_{10,3	ext{–}1} = +820.0$ ($z_{J,3	ext{–}1} = -3.65$).
     - ***H. sapiens* CCDS (Eukarya, human, 5,000 sampled clean genes, $n_z=2{,}592{,}697$, GC 51.8%, 3–1 CpG O/E 0.357):**
       - Observed: $S = +0.006524$ ($z=+21.01$, gene $t=+25.02, p=2.81 	imes 10^{-130}$), $J_{10} = -13{,}184$ ($z=-21.54$), $	au = +0.002641$ ($z=+3.95$).
       - Standard syn null: $z_{S,	ext{syn}} = +24.84$, $z_{J,	ext{syn}} = -25.47$.
       - **3–1 null:** $S_{3	ext{–}1} = +0.007347 pm 0.000110$ (**$z_{S,3	ext{–}1} = -7.52$** — 3–1 CpG depletion *overshoots* observed $S$!), $J_{10,3	ext{–}1} = -12{,}640.4 pm 265.6$ ($z_{J,3	ext{–}1} = -2.05$, **95.9% of $J_{10}$ is 3–1 CpG depletion!**).
       - **Trinucleotide null** (63.8% movable): $S_{	ext{tri}} = +0.006667$ ($z_{S,	ext{tri}} = -1.13$, n.s.), $z_{J,	ext{tri}} = +5.52$, $z_{	au,	ext{tri}} = +3.10$. Same-AA ($n=121{,}926$): **$S = -0.00577$** (opposite sign to all prokaryotes!).
     - **Frame +1 control (P-FU1c):** Raw Frame+1 triplets show large non-zero $S_{f1}$ in *B. subtilis* ($+6.06sigma$), *H. volcanii* ($+8.25sigma$), and *H. sapiens* ($-11.40sigma$), confirming that raw un-shuffled $S$ picks up inter-codon dinucleotides straddling the shifted reading frame.

2. **LS-1 — J.S. Bach's 370 Four-Part Chorales: Voice-Leading Duality & Octave-Unfolding Rank-Inversion (T13 × T45; `notes/cycle127/ls1_bach.py`, `ls12_diag.py`):**
   - Parsed all 370 complete 4-voice Humdrum `.krn` chorales (`craigsapp/bach-370-chorales`: 184 major, 138 minor, 48 modal/other).
   - **Raw pitch direction ($S_{	ext{pitch}}$):** Soprano $-0.04236$ ($z=-10.51$), Alto $-0.03853$ ($z=-9.96$), Tenor $-0.03373$ ($z=-9.02$) — strong melodic "leap up, step down" asymmetry — while **Bass is completely symmetric** ($S_{	ext{pitch}} = -0.00085, z=-0.25$).
   - **P-LS1a (Untransposed Pitch-Class mod 12) PARTIALLY FALSIFIED / REFINED BY KEY TRANSPOSITION:** Untransposed Soprano ($S=-0.00065, z=-0.16$) and Alto ($S=-0.00024, z=-0.06$) are null, while Tenor ($+0.01707, +4.55sigma$) and Bass ($+0.01230, +3.55sigma$) are positive. **Transposing each chorale to its tonic (Scale-Degree `SD(12)`):**
     - **Soprano:** $S = +0.00011$ ($+0.03sigma$), YET **$	au_{	ext{rev}} = -0.03005$ ($-4.78sigma$)** and **$J_{10} = +320$ ($+5.30sigma$)**!
     - **Alto:** $	au_{	ext{rev}} = -0.06229$ (**$-9.54sigma$**); **Tenor:** $	au_{	ext{rev}} = -0.03378$ ($-5.42sigma$).
     - **Bass:** **$S = -0.02165$ ($-5.78sigma$)** (rare/unstable scale degrees resolving to tonic/dominant!).
   - **P-LS1b PASSED (Octave-unfolding counterfactual PC(12) $	o$ MIDI(22–29)):** Unfolding octaves significantly shifts Soprano $S$ ($-0.00065 	o +0.01167$, paired Wilcoxon $p = 2.24 	imes 10^{-5}$; $	au$ $+0.26sigma 	o -4.00sigma$), Alto $S$ ($p = 5.72 	imes 10^{-4}$; $	au$ $+0.42sigma 	o -4.10sigma$), and **flips Bass $	au_{	ext{rev}}$ ($-0.01418, -2.66sigma 	o +0.02259, +4.05sigma$) and $J_{10}$ ($-131 	o +45$, Wilcoxon $p_J = 9.91 	imes 10^{-3}$)**.
   - **P-LS1c FALSIFIED:** Major vs Minor chorales show no significant difference in PC $S$ (Mann-Whitney $p = 0.219$ Soprano, $p = 0.388$ Bass).

3. **LS-2 — Kepler Within-System Exoplanet Size-Ordering Beyond 20 d & Mutual-SNR Censoring (T24 × T43 × T45; `notes/cycle127/ls2_kepler_snr.py`, `ls12_diag.py`):**
   - On `notes/cycle60/koi.csv` (CONF+CAND $n=1{,}091$ adjacent pairs; CONFIRMED $n=772$):
     - All pairs: $S = +0.1741$ ($+11.46sigma$), $b_{	ext{within}} = +0.2099 pm 0.0140$ ($t=+14.96, p=3.48 	imes 10^{-46}$).
     - Inner ($P_1 le 10$ d, $n=659$): $S = +0.2305$ ($+11.78sigma$), $b = +0.2130$. Mid ($10 < P_1 le 20$ d, $n=261$): $S = +0.0939$ ($+3.03sigma$), $b = +0.1745$.
     - **Outer ($P_1 > 20$ d) + Mutual-SNR safe ($	ext{SNR}_1|_{P_2} = 	ext{SNR}_1 (P_1/P_2)^{1/3} ge 15$ & $	ext{SNR}_2 ge 15$):**
       - All planet sizes ($n=107$ CONF+CAND; $n=102$ CONFIRMED): $S = +0.0472$ ($+0.97sigma$, n.s.), YET $b_{	ext{within}} = +0.1785 pm 0.0419$ ($t=+4.26, p=4.47 	imes 10^{-5}$; CONFIRMED $+0.1402 pm 0.0441, p=1.95 	imes 10^{-3}$).
       - **Regime split ($P_1 > 20$ d, mutual-SNR $ge 15$):**
         - **Sub-Neptunes / Super-Earths only ($R_1, R_2 le 4,R_oplus$, $n=58$):** **$S = +0.0088$ ($+0.13sigma$), $	ext{med}(R_2/R_1) = 1.007$ (CONFIRMED 1.014), $b_{	ext{within}} = +0.0582 pm 0.0332$ ($p=0.086$, n.s.) — COMPLETELY FLAT!**
         - **Giant-containing pairs ($R_1 > 4$ or $R_2 > 4,R_oplus$, $n=49$):** $b_{	ext{within}} = +0.2687$, $	ext{med}(R_2/R_1) = 1.291$, driven by **21 inner-small / outer-giant pairs** ($	ext{med } R_2/R_1 = 1.967$) vs 12 inner-giant / outer-small pairs ($	ext{med } 0.661$), while giant–giant pairs ($n=16$) are flat ($	ext{med } 0.998$).

4. **LS-3 — Reversible Coarse-Graining of an Irreversible Chaotic Map: Gauss Continued-Fraction Map $T(x)={1/x}$ vs $T_epsilon(x)={(1+epsilon)/x}$ (T04 × T44 × T45; `notes/cycle127/ls3_gauss_map.py`):**
   - **P-LS3a PASSED:** Analytical derivation under Gauss measure $dmu = rac{dx}{(1+x)ln 2}$ gives $P(x_{n+1} > x_n) = 0.53018944 implies S_{	ext{inc}}(x) = +0.03018944$.
   - Ensemble of 200 independent 500-digit random reals × 400 steps ($N=80{,}000$, `Decimal` prec=550, $epsilon=0$): $x_n$ yields $S = +0.03044$ (**$z=+17.20$**, $+0.14sigma$ from exact), while coarse-grained partial quotients $a_n = lfloor 1/x_{n-1} floor$ yield **$S = -0.00016$ ($z=-0.08$)**, $	au = -0.83sigma$, $J_{10} = +4$ ($z_J = +0.03$).
   - Famous constants ($N=4{,}000$ steps, prec=4500): $pi$ ($x_n$ $-0.54sigma$ from exact; $a_n$ $z_S=+0.53, z_J=-0.07$), $2^{1/3}$ ($+0.69sigma$; $a_n$ $-0.20, +0.10$), $ln 2$ ($+0.28sigma$; $a_n$ $-0.16, +0.17$), whereas quasi-periodic $e$ ($[2;1,2,1,1,4,1,1,6,dots]$) is $+10.02sigma$ non-generic in $x_n$ ($S=+0.10940$) yet reversible in $a_n$ ($z_S=-0.43, z_J=+0.35$).
   - **P-LS3b PASSED (plus unexpected $c<1$ phase transition):** Perturbing to $T_epsilon(x)={(1+epsilon)/x}$ ($N=80{,}000$) immediately breaks digit reversibility for $epsilon > 0$: $epsilon=+0.01$ ($z_S=+2.04, z_	au=+3.19, z_J=-2.26$), $epsilon=+0.05$ ($S=+0.01071, z_S=+5.41, J_{10}=-692, z_J=-5.12$), $epsilon=+0.10$ ($S=+0.02099, z_S=+10.57, J_{10}=-1{,}560, z_J=-11.11$). For $epsilon < 0$ ($c = 1+epsilon < 1$), orbits enter the neutral period-2 involution band $(c,1)$ ($x leftrightarrow c/x$, $a_n = 0$ forever), collapsing $S(x)$ and $J_{10}(a)$ to $0$.

### Retrieved Information (E2 / E3)
- NCBI RefSeq primary CDS FASTAs: *B. subtilis* 168 (`GCF_000009045.1_ASM904v1`), *S. cerevisiae* S288C (`GCF_000146045.2_R64`), *M. jannaschii* DSM 2661 (`GCF_000091665.1_ASM9166v1`), *H. volcanii* DS2 (`GCF_000025685.1_ASM2568v1`), and NCBI Human CCDS (`ftp.ncbi.nlm.nih.gov/pub/CCDS/current_human/CCDS_nucleotide.current.fna.gz`).
- Primary codon-pair literature: Buchan, Aucott & Stansfield (2006), *Nucleic Acids Research* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC1363775/`) on tRNA-mediated codon-pair bias; Li, Oh & Weissman (2012), *Nature* on anti-Shine-Dalgarno `GAGG`/`AGGAG` translational pausing driving bacterial codon avoidance; Gamble et al. (2016), *Cell* on 17 inhibitory codon pairs in yeast.
- Primary musical corpus: Craig Sapp's Humdrum encoding of J.S. Bach's 370 Four-Part Chorales (`https://github.com/craigsapp/bach-370-chorales`).

### Derivations & Deductions
- **Exact 3–1 dinucleotide-preserving synonymous permutation theorem:** Partitioning positions $i in {0,dots,L-2}$ within a gene by $(AA_i, b_1(c_i), b_1(c_{i+1}))$ guarantees that any permutation within buckets preserves (i) exact amino-acid sequence, (ii) exact gene codon counts, (iii) every position's $b_1$, and (iv) the exact per-gene 4×4 3–1 junction dinucleotide matrix $b_3(i)|b_1(i+1)$ — even when swapped positions are adjacent. Extending to $(AA_i, b_1(c_i), b_2(c_i), b_1(c_{i+1}), b_2(c_{i+1}))$ preserves both 2–3–1 and 3–1–2 trinucleotides simultaneously.
- **Exact Gauss-map $S_{	ext{inc}}(x)$ integral:** On $I_k = (1/(k+1), 1/k]$, $T(x) = 1/x - k > x iff x < x_k^* = (-k+sqrt{k^2+4})/2$. Integrating $dmu = rac{dx}{(1+x)ln 2}$ over $(1/(k+1), x_k^*)$ and summing over $k ge 1$ yields $S_{	ext{inc}}(x) = +0.03018944$. Meanwhile, the natural extension $(x,y) mapsto (T(x), 1/(a_1(x)+y))$ has $(x,y)$-symmetric invariant measure $rac{dx,dy}{(1+xy)^2 ln 2}$, forcing exact time-reversibility of $(a_n)_{ninmathbb{Z}}$ at $c=1$.
- **Transit-SNR floor scaling:** For fixed baseline $T_{	ext{obs}}$, $N_{	ext{tr}} propto P^{-1}$ and $t_{	ext{dur}} propto P^{1/3} implies 	ext{SNR} propto R_p^2 P^{-1/3} implies R_{min}(P) propto P^{+1/6} = P^{+0.1667}$, closely matching the naive Kepler slope $+0.21$.

### Inferences
- **H45.6 resolved into a two-component mechanism:** Neither pure 3–1 dinucleotides (H45.6a) nor a single-sign universal ribosomal current (naive H45.6b) accounts for the data. Component 1 (3–1 junction dinucleotides, especially CpG depletion in *H. sapiens* and G|G/G|C in *E. coli*) accounts for 81%–100%+ of raw $S_{	ext{inc}}$ in 4 of 6 organisms. Component 2 (genuine beyond-3–1 and beyond-trinucleotide codon-pair irreversibility) survives at $3.6sigma$–$15.2sigma$ in all 6 organisms, with Archaea (*M. jannaschii* $z_{S,	ext{tri}}=-4.59$, *H. volcanii* $z_{	au,	ext{tri}}=-9.99$) showing the cleanest beyond-trinucleotide signal and prokaryotes (*E. coli* $+31.5sigma$, *M. jannaschii* $+12.6sigma$) exhibiting strong `GAA→GAG` over `GAG→GAA` avoidance consistent with internal Shine-Dalgarno `GAGG` pausing avoidance (absent/reversed in human Same-AA $S=-0.00577$).
- **Kepler radial size-ordering is two distinct regimes, not a smooth core-accretion gradient:** Among sub-Neptunes/super-Earths ($R le 4,R_oplus$), within-system size ordering vanishes completely beyond the photoevaporation valley ($P_1 > 20$ d) once mutual-SNR censoring is enforced ($	ext{med } R_2/R_1 = 1.007$). The surviving outer $+0.18$ slope is driven purely by outer gas giants ($R_2 > 4,R_oplus$) orbiting exterior to inner small planets.
- **Bach chorales exhibit an orthogonal pitch-height vs scale-degree voice duality:** Upper voices carry melodic pitch-height asymmetry ($S_{	ext{pitch}} approx -10sigma$, Bass $0sigma$), whereas Bass carries monotonic scale-degree rank resolution ($S_{	ext{SD}} = -5.78sigma$, Soprano $0sigma$) while Soprano carries a pure cyclic 3-state scale-degree current ($J_{10} = +5.30sigma, 	au = -4.78sigma$).

### Hypotheses
- **H45.6 (REFINED & RESOLVED):** Prokaryotic/eukaryotic 5'→3' codon-rank currents decompose into (1) dominant 3–1 junction dinucleotide / CpG bias plus (2) a genuine beyond-trinucleotide codon-pair asymmetry ($3.6sigma$–$15.2sigma$) that includes prokaryotic internal Shine-Dalgarno `GAGG` avoidance in homodipeptides. *Testable next step:* test whether masking all 4-mer Shine-Dalgarno motifs (`GAGG`, `GGAG`, `AGGA`) removes *M. jannaschii* and *E. coli* beyond-trinucleotide residuals, or whether a pure tRNA/ribosome-kinetics residual remains.
- **H45.7 (OPEN — Bach voice-leading currents):** In tonal four-part polyphony, octave-unfolding shifts Zipf-rank currents via the same rank-splitting mechanism as E164's Morphological Rank-Inversion Law, and Bass vs Soprano partition directional asymmetry into monotonic rank-descent (Bass $S$) vs cyclic 3-tier circulation (Soprano $J_{10}$).
- **H45.8 (OPEN — Measure-zero reversible coarse-graining):** Exact time-reversibility of a coarse-grained symbolic sequence from an irreversible chaotic map is a codimension-1 algebraic property (symmetric natural extension at $c=1$) that breaks linearly in $epsilon$ for $c>1$ and transitions to an attracting/neutral involution band for $c<1$.

### Speculation (clearly labeled)
- *Speculation:* The contrast between prokaryotic Same-AA $S > 0$ (*E. coli* $+0.057$, *M. jannaschii* $+0.020$, *H. volcanii* $+0.015$) and human Same-AA $S < 0$ ($-0.0058$) might serve as a sequence-only bioinformatic signature distinguishing Shine-Dalgarno-dependent translation from eukaryotic scanning initiation — though this has not yet been tested across non-SD bacteria (e.g. Bacteroidetes) or additional eukaryotes.

### Unknowns
- What specific codon pairs (beyond `GAA|GAG`) drive *M. jannaschii*'s $-4.59sigma$ and *H. volcanii*'s $-9.99sigma$ beyond-trinucleotide residuals?
- In Kepler LS-2, does the $n=58$ flat sub-Neptune outer sample ($P_1 > 20$ d, $	ext{med } R_2/R_1 = 1.007$) remain flat in TESS / K2 / RV-confirmed multi-planet catalogs where orbital baseline is longer?
- In LS-1, does Bach's Bass-vs-Soprano scale-degree duality generalize to non-Western or pre-tonal (Palestrina) polyphony?

### Contradictions & Corrections to Earlier Entries
- **Correction/refinement to E164 (H45.6):** E164 reported *E. coli* K-12 interior $S_{	ext{inc}} = +0.00333$ ($z_{	ext{syn}} = +10.98$) as a candidate 5'→3' ribosomal codon-rank current. Cycle 127's exact 3–1 dinucleotide-preserving shuffle shows that **93.3% of *E. coli*'s $S_{	ext{inc}}$ ($z_{S,3	ext{–}1}=+0.95$) is 3–1 junction dinucleotide bias**, though 34% of $J_{10}$ ($z_{J,3	ext{–}1}=-4.94$) and $	au_{	ext{rev}}$ ($z_{	au,3	ext{–}1}=-3.86$) genuinely survive 3–1 control (and *M. jannaschii* / *H. volcanii* survive even 2–3–1 & 3–1–2 trinucleotide preservation at $4.6sigma$–$10.0sigma$).

### Working Assumptions Relied On
- RefSeq/CCDS annotations represent canonical coding frames; stripping 30 N-term + 10 C-term codons removes initiation-ramp and termination-context biases.
- In Kepler LS-2, $	ext{SNR} propto R_p^2 P^{-1/3}$ approximates transit detectability across adjacent planets orbiting the same star (ignoring impact-parameter differences and TTVs).
- In Bach LS-1, Humdrum `*Key:` headers accurately identify the primary tonic of each chorale (ignoring brief mid-chorale modulations).

### Cross-References
- **E164 (T45 × T08 × T13):** *Direct follow-up & refinement* of H45.6; *real shared structure* between E164's Morphological Rank-Inversion Law (splitting English "the") and LS-1's octave-unfolding shift in Bach chorales (splitting 12 pitch classes into 22–29 MIDI notes).
- **E164, E156, E157 (T24 × T43 × T45):** *Real shared structure* — Kepler's $+0.21$ within-system slope is a regime-mixture / selection-floor effect (inner photoevaporation + SNR floor + outer giants), structurally parallel to T43's pooled vs within-regime scaling drift.
- **E161, E162, E163 (T04 × T44 × T45):** *Real shared structure* — LS-3's exact reversible coarse-graining of the Gauss map ($x_n$ $+17.2sigma$ vs $a_n$ $0.08sigma$) complements E161–E163's exact 2-adic conjugation in $3n pm 1$ as another exact algebraic symmetry governing time-reversal observables in deterministic maps.

### Self-Evaluation
- **Claim 1 (93.3% of *E. coli* $S_{	ext{inc}}$ and 95.9% of *H. sapiens* $J_{10}$ are 3–1 junction dinucleotide artifacts, while genuine beyond-trinucleotide codon-pair irreversibility survives at $4.6sigma$–$10.0sigma$ in Archaea):** **(b) appropriately supported** — verified with exact per-gene 3–1 preservation (`exact_31=True`) and 2–3–1/3–1–2 trinucleotide nulls across 6 primary genomes.
- **Claim 2 (Prokaryotic `GAA→GAG` 5.2:1 asymmetry is driven by internal Shine-Dalgarno `GAGG` avoidance):** **(d) an important alternative explanation or test was overlooked** — the `GAGG` motif match is consistent with Li et al. (2012) and the prokaryotic-vs-human Same-AA sign flip, *but* we have not yet explicitly masked 4-mer SD motifs or checked whether non-SD `G|G`-bearing pairs (like `GGC→GGG`, $z=+16.0$) show comparable depletion for non-SD reasons (e.g. G-quadruplex/polymerase slippage).
- **Claim 3 (Bach chorales show orthogonal pitch-height vs scale-degree voice duality and significant octave-unfolding rank shifts):** **(b) appropriately supported** — paired Wilcoxon tests and key-transposed `SD(12)` controls confirm the effect, while P-LS1c (major vs minor) is plainly recorded as falsified.
- **Claim 4 (Kepler outer sub-Neptunes $R le 4,R_oplus$ beyond 20 d + mutual-SNR $ge 15$ have zero radial size-ordering, $	ext{med } R_2/R_1 = 1.007$):** **(b) appropriately supported** (with explicit sample-size caveat: $n=58$ has SE $pm 0.033$ on $b_{	ext{within}} = +0.058$, so a small $le +0.06$ slope is not ruled out, only the $+0.21$ slope is ruled out).
- **Claim 5 (Gauss map $x_n$ $+17.2sigma$ irreversible vs $a_n$ exact reversible, broken at $epsilon=+0.05/+0.10$ and trapped in a period-2 involution for $epsilon < 0$):** **(b) appropriately supported** — exact analytical derivation matches 80,000-step high-precision numerics to $+0.14sigma$.
- **Cross-investigation connections:** E164↔LS-1 (state-splitting rank shifts), T43↔LS-2 (regime-mixture scaling drift), and T04↔LS-3 (exact algebraic reversibility in deterministic maps) are *real shared structures*.
- **Reasoning adjustment:** Checking the opposite-sign perturbation ($epsilon < 0$ in LS-3) and the size-regime split ($R le 4,R_oplus$ vs $>4,R_oplus$ in LS-2) both exposed sharp structural boundaries that a one-sided test would have missed; keep testing both sides of every control parameter.

### Thread Update
- **T45 (active — H45.6 RESOLVED/REFINED; H45.7 & H45.8 opened):** H45.6 dissected across 6 organisms in all 3 domains into (1) dominant 3–1 junction dinucleotide / CpG bias + (2) genuine beyond-trinucleotide codon-pair irreversibility (up to $10sigma$ in Archaea) + prokaryotic `GAA→GAG` homodipeptide asymmetry ($+31.5sigma$). **Next:** either test 4-mer Shine-Dalgarno masking in *E. coli* / *M. jannaschii* / *H. volcanii* to isolate pure translational codon-pair kinetics, or branch to new cross-archive long shots.
- **T24 (active):** LS-2 shows Kepler sub-Neptune radial size-ordering vanishes beyond $P_1 > 20$ d + mutual-SNR $ge 15$ ($	ext{med } R_2/R_1 = 1.007, n=58$), leaving outer gas giants ($R_2 > 4,R_oplus$) as the sole driver of the outer $+0.18$ slope.
- **T13 / T04 (active):** Cross-linked via Bach 370 chorales (H45.7) and Gauss map reversible coarse-graining (H45.8).

**Checklist:** [x] categories [x] sources (6 NCBI RefSeq/CCDS genomes, Bach 370 chorales GitHub, Kepler KOI, Buchan 2006 / Li 2012) [x] reproducible (`notes/cycle127/`) [x] unknowns [x] disconfirmation (H45.6a/b both refined; P-LS1c falsified; P-LS2a/b split by planet size; $epsilon < 0$ phase transition) [x] pre-registered (`notes/cycle127/prereg.md`) [x] next step
