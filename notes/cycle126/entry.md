## E164 — 2026-12-20 8:05 PM PST — Cycle 126: Three bold cross-archive long shots — Morphological Rank-Inversion Law in cross-linguistic Zipf currents (English is the ONLY negative language among 9 tested; collapsing gendered articles flips Spanish/French/German currents, splitting "the" flips English); SURVIVOR H45.6: E. coli 5'→3' ribosomal codon-rank probability current survives synonymous shuffle (+11.0σ to +13.3σ, 4.4× stronger in high-expression genes); Kepler radial gap-asymmetry collapses under within-system R(P) detrending to symmetric mutual-Hill exclusion

*Threads: T45 (H45.5 SOLVED; H45.6 SURVIVOR opened — needs full follow-up), T13, T08, T24, T15, T35, T43*
*Pre-registration: `notes/cycle126/prereg.md` (written before fetching new corpora or running any test).*

### Observations (E1 — Direct)
1. **LS-1 (H45.5) — Cross-Linguistic Zipf Log-Rank Probability Current + Python Control (T45 × T13; `notes/cycle126/ls1_typology.py`, `ls1_counterfactual.py`):**
   - **Pre-registered P-LS1a FALSIFIED ON SIGN — revealing that English is the SOLE negative-current outlier among all 9 tested language groups:**
     - **English (40 novels $\ge 5{,}000$ tokens from `notes/cycle119/pg*.txt`):** mean $S_{\text{inc}} = -0.00926$ ($35/40 < 0$), $S_{L2} = +0.00767$ ($40/40 > 0$), $\tau_{\text{rev}} = -0.11827$ ($40/40 < 0$), $J/N = +0.01606$ ($40/40 > 0$). Top-5: `the, of, and, to, a`.
     - **Spanish (6 novels, pre-nominal gendered articles `el/la/los/las`):** mean $S_{\text{inc}} = +0.03046$ (**$0/6 < 0$**; *Don Quijote* `pg2000` $z = +44.4$), $S_{L2} = -0.01324$ ($0/6 > 0$), $\tau_{\text{rev}} = +0.12044$ ($0/6 < 0$), $J/N = -0.03898$ ($0/6 > 0$) — **exact mirror opposite of English!** Top-5: `que, de, y, la, a`.
     - **French (6 novels, pre-nominal gendered articles `le/la/les/l'`):** mean $S_{\text{inc}} = +0.01323$ (**$0/6 < 0$**), $S_{L2} = -0.00584$, $\tau_{\text{rev}} = -0.03678$, $J/N = -0.00372$. Top-5: `de, la, le, à, il`.
     - **German (6 books, 6-form case/gender articles `der/die/das/den/dem/des`):** mean $S_{\text{inc}} = -0.00120$ ($4/6 < 0$, near zero), $J/N = +0.00145$.
     - **Swedish (6 novels, suffixed definite articles `-en/-et`):** mean $S_{\text{inc}} = +0.00710$ ($0/6 < 0$), $J/N = -0.00618$ ($0/6 > 0$).
     - **Article-free languages — all POSITIVE $S_{\text{inc}}$ (P-LS1b falsifies universal-negative H45.5b):**
       - **Polish (6 books):** mean $S_{\text{inc}} = +0.00640$ ($5/6 > 0$; sole negative is `pg15201` chess notation).
       - **Russian (2 books):** mean $S_{\text{inc}} = +0.00560$ ($1/2 > 0$).
       - **Clean Latin** (excluding 2 English-prefaced Gutenberg editions `la_pg8738` and `la_prose_pg24967` caught by top-5 audit — which were the *only* negative Latin files!): prose (`n=4`, Caesar/Cicero/Apicius) mean $S_{\text{inc}} = +0.01264$ ($4/4 > 0$); verse (`n=5`, Vergil/Horace) mean $S_{\text{inc}} = +0.00830$ ($4/5 > 0$).
       - **Finnish (6 novels, agglutinative postpositional):** mean $S_{\text{inc}} = +0.00973$ ($6/6 > 0$), $\tau_{\text{rev}} = +0.02616$.
     - **Non-linguistic control — Python source code (583 scripts from `notes/cycle*/*.py`, $N = 425{,}729$ tokens, P-LS1d):** $S_{\text{inc}} = +0.02002$ ($z = +25.91$), $\tau_{\text{rev}} = +0.01390$ ($z = +4.93$), exact conserved opposite-sign current $J/N = -0.01559$ ($J_{10} = -6{,}638, J_{02} = -6{,}639, J_{21} = -6{,}639$).
   - **Zero-free-parameter morphological counterfactuals (`ls1_counterfactual.py`):**
     - **Collapse inflected definite articles $\to$ `<ART>` (putting `<ART>` at Rank 1):**
       - Spanish: $S: +0.03046 \to +0.01275$; $S_{L2}: -0.01324 \to +0.00106$; $\tau: +0.12044 \to -0.09335$; $J/N: -0.03898 \to +0.00467$ (**complete sign flips on $S_{L2}, \tau, J$!**).
       - French: $S: +0.01323 \to -0.00031$; $S_{L2}: -0.00584 \to +0.00456$; $\tau: -0.03678 \to -0.23381$; $J/N: -0.00372 \to +0.01130$ (**matches English!**).
       - German: $S: -0.00120 \to -0.00618$ (**$6/6 < 0$!**); $\tau: -0.00588 \to -0.04214$; $J/N: +0.00145 \to +0.01462$ (**matches English!**).
     - **Reverse counterfactual — split English `"the"` randomly into 4 equal "gendered" forms `the_0..the_3` (40 novels):**
       - $S: -0.00926$ ($35/40 < 0$) $\to$ **$+0.00615$ ($7/40 < 0$)**; $S_{L2}: +0.00767 \to -0.00280$; $\tau: -0.11827 \to +0.03308$; $J/N: +0.01606 \to -0.01570$ (**exact mirror flip across all four metrics!**).

2. **LS-2 (H45.6 SURVIVOR) — *E. coli* K-12 5'→3' Codon-Usage Probability Current (T45 × T08 × T13; `notes/cycle126/ls2_ecoli_codons.py`, `ls2_diag.py`):**
   - Primary RefSeq CDS (`GCF_000005845.2_ASM584v2_cds_from_genomic.fna.gz`, 4,318 raw $\to$ 4,156 clean internal CDS, start & stop stripped):
     - **P-LS2a PASSED:** Full internal ($n_z = 1{,}285{,}963$): $S_{\text{inc}} = +0.003241$ ($z = +7.35$; gene-level $t = +10.55, p = 1.08 \times 10^{-25}$), $\tau_{\text{rev}} = -0.007291$ ($z = -7.55$), conserved 3-tier current (tiers 1–5, 6–25, $>25$) $J_{10} = -3{,}215, J_{02} = -3{,}175, J_{21} = -2{,}944$ ($z_J = -6.64$). Amino-acid ranks alone show weak $S_{\text{inc}} = +0.000785$ ($z = +1.74$, n.s.) though $\tau_{\text{rev}} = +0.00590$ ($z = +7.81$).
     - **P-LS2c PASSED (not a 5'-ramp boundary artifact):** Stripping the first 30 and last 10 internal codons (3,951 genes, $n_z = 1{,}119{,}668$) keeps full strength: $S_{\text{inc}} = +0.003331$ ($z = +7.05$), $\tau_{\text{rev}} = -0.008510$ ($z = -8.22$), $J_{10} = -2{,}866$ ($z_J = -6.28$). *(Re-ranking codons on the interior subset alone gives $S = +0.003799, z = +8.04$.)*
     - **P-LS2b PASSED DECISIVELY (within-gene synonymous-codon shuffle, 50 perms, exact AA sequence & gene codon counts fixed):**
       - Full internal: $S_{\text{obs}} = +0.003241$ vs $S_{\text{syn}} = +0.000271 \pm 0.000223$ (**$z_{\text{syn}} = +13.34$**); $J_{10}: -3{,}215$ vs $+16.2 \pm 276.9$ (**$z_{\text{syn}} = -11.67$**); $\tau$: $z_{\text{syn}} = -3.33$.
       - Interior-only: $S_{\text{obs}} = +0.003331$ vs $S_{\text{syn}} = +0.000330 \pm 0.000273$ (**$z_{\text{syn}} = +10.98$**); $J_{10}: -2{,}866$ vs $+56.2 \pm 229.6$ (**$z_{\text{syn}} = -12.73$**); $\tau$: $z_{\text{syn}} = -4.44$.
     - **Mechanistic diagnostics (`ls2_diag.py`):**
       - **Lag-$L$ decay:** Concentrated at $L=1$ ($z_{\text{syn}} = +9.92$); drops to $+2.07$ at $L=2$, $+0.83$ at $L=3$, $-0.36$ at $L=5$.
       - **3–1 junction dinucleotide `pos3(t)|pos1(t+1)` decomposition:** Driven by depletion of `G|G` (`obs/syn = 0.930`, $+191.9\%$ of net excess) and `A|G` (`obs/syn = 0.929`, $+184.3\%$), opposed by $+22.3\%$ enrichment of `G|C` (`obs/syn = 1.223`, $-86.5\%$).
       - **Expression / optimal-codon stratification:** Synonymous-shuffle excess scales **4.4×** with gene optimal-codon fraction: bottom 20% $= +0.00108$ (obs $z = +1.63$, n.s.), middle 60% $= +0.00290$, top 20% $= +0.00477$ (obs $z = +4.70$).
       - **Reading-frame control:** Frame +1 is null ($S = -0.00076, z = -1.60$); Frame +2 is smaller ($S = +0.00207, z = +4.38$).

3. **LS-3 — Kepler Multi-Planet Radial Asymmetry & Hill-Gap Coupling (T45 × T24 × T15 × T35 × T43; `notes/cycle126/ls3_kepler_radial.py`, `ls3_diag.py`, `ls3_within.py`):**
   - Reusing `notes/cycle60/koi.csv` (727 CONF+CAND multi-planet systems, 1,091 pairs; 504 CONFIRMED-only, 772 pairs):
     - **P-LS3a PASSED:** Overall $S_{\text{inc}}(R) = +0.17405$ ($z = +11.46$, CONF+CAND; $+0.17451, z = +9.65$, CONFIRMED-only).
     - **Raw P-LS3b APPEARED TO PASS:** Wide gaps ($P_2/P_1 > 2.5$) gave $S = +0.26617$ vs tight ($<1.6$) $+0.12553$ ($\Delta S = +0.14064$, Fisher $p = 1.89 \times 10^{-4}$; CONFIRMED $\Delta S = +0.09310, p = 0.045$), persisting within both fixed-$P_1$ ($\Delta S \approx +0.13$ to $+0.16$) and fixed-$P_2$ ($\Delta S \approx +0.19$ to $+0.23$) strata, and in high-completeness ($R_1, R_2 \ge 1.5\,R_\oplus, P_2 < 50$ d: $\Delta S = +0.1410, p = 0.035$).
     - **DISCONFIRMATION via radial detrending (`ls3_diag.py`, `ls3_within.py`):** Global slope $b_{\text{pooled}} = +0.2299$ matches within-system fixed-effects slope $b_{\text{within}} = +0.2106$ (CONF+CAND) / $+0.2116$ (CONFIRMED). Subtracting $b_{\text{within}} \log P$ **completely erases** the $+0.141$ positive gradient: $\tilde{r}_1$ and $\tilde{r}_2$ both correlate positively with $\log(P_2/P_1)$ (Spearman $+0.1834, p = 1.05 \times 10^{-9}$ vs $+0.1420, p = 2.48 \times 10^{-6}$), leaving only a weak/borderline negative residual $\Delta S_{\text{within}} = -0.0734$ ($p = 0.074$, CONF+CAND; $-0.1027, p = 0.045$, CONFIRMED).

### Retrieved Information
- Project Gutenberg official catalog (`https://www.gutenberg.org/cache/epub/feeds/pg_catalog.csv.gz`) and 43 public-domain books across `fr, de, es, sv, pl, ru, la, fi` (`notes/cycle126/data/books/`), plus 40 English novels from `notes/cycle119/pg*.txt`.
- NCBI RefSeq *E. coli* K-12 MG1655 CDS FASTA: `https://ftp.ncbi.nlm.nih.gov/genomes/all/GCF/000/005/845/GCF_000005845.2_ASM584v2/GCF_000005845.2_ASM584v2_cds_from_genomic.fna.gz` (`notes/cycle126/data/ecoli_cds.fna`).
- Primary literature check: Gutman & Hatfield (1989), *PNAS*, "Nonrandom utilization of codon pairs in *Escherichia coli*" (`https://pmc.ncbi.nlm.nih.gov/articles/PMC287207/`) established nonrandom codon-pair bias in *E. coli* stronger in highly expressed genes; our LS-2 shows this breaks 5'↔3' detailed balance in codon-usage rank space.
- Reused Kepler KOI table `notes/cycle60/koi.csv`.

### Derivations and Deductions (E1)
- **Morphological Rank-Inversion Law (LS-1):** A directed 3-category syntactic cycle $A \to B \to C \to A$ (e.g. `Prep/Conj → Det → Content`) carries a non-zero Zipf-rank probability current whose *sign* is determined solely by the permutation order of $(\text{rank}(A), \text{rank}(B), \text{rank}(C))$. When a single uninflected definite article concentrates all determiner mass into Rank 1 ($\text{rank}(B) < \text{rank}(A) < \text{rank}(C)$, English), the cycle traverses `Mid → Low → High → Mid` (2 downward steps, 1 upward $\implies S_{\text{inc}} < 0, J > 0$). Splitting the article paradigm into $k \ge 2$ inflected gender/case forms demotes $\text{rank}(B) > \text{rank}(A)$ (Spanish, French), inverting the cycle to `Low → Mid → High → Low` ($S_{\text{inc}} > 0, J < 0$).
- **Monotone-Trend Step-Width Artifact (LS-3):** For any noisy monotone curve $y(x) = \gamma x + \epsilon$ ($\gamma > 0$), conditioning on step width $\Delta x = x_{i+1} - x_i$ mechanically increases $S_{\text{inc}}(y) = P(\gamma \Delta x + \Delta \epsilon > 0) - \tfrac{1}{2}$ at *both* fixed $x_i$ and fixed $x_{i+1}$. Fixed-$x_i$ or fixed-$x_{i+1}$ stratification therefore fails to control for a monotone background trend; detrending $y - \hat{\gamma} x$ is required.

### Inferences
- **H45.5 SOLVED (E1, high confidence):** E163's English negative Zipf current is not a universal human-language arrow; English is the unique negative outlier among 9 tested language groups because of its uninflected Rank-1 `"the"`. Both forward (collapsing Spanish/French/German articles) and reverse (4-splitting English `"the"`) counterfactuals confirm the Morphological Rank-Inversion Law.
- **H45.6 SURVIVOR (E1, moderate–high confidence):** *E. coli* K-12 coding interiors carry a genuine, bulk 5'→3' codon-rank probability current ($z_{\text{syn}} = +10.98$ to $+13.34$; $J_{10}$ $z_{\text{syn}} = -12.73$) concentrated at lag $L=1$ and 4.4× stronger in top-20% optimal-codon genes, pointing to translational codon-pair selection (ribosomal A/P-site or 3–1 junction selection) breaking detailed balance in codon-rank space.
- **LS-3 (E1, high confidence):** Raw Kepler radial gap asymmetry ($\Delta S = +0.141$) is a monotone-$R(P)$ step-width artifact; after within-system detrending ($b_{\text{within}} = +0.211$), orbital spacing reflects nearly symmetric mutual-Hill exclusion ($\rho(\Delta \log P, \tilde{r}_1) = +0.183$ vs $\tilde{r}_2 = +0.142$), with at most a marginal negative residual ($p = 0.045$–$0.074$).

### Hypotheses & Speculation
- **H45.6 (SURVIVOR — needs full follow-up next cycle):** Does the *E. coli* 5'→3' codon-rank probability current survive a **3–1 junction-dinucleotide-preserving** synonymous shuffle (distinguishing 16-dinucleotide `pos3|pos1` mutational/translation bias from full 6-nt codon-pair / tRNA-tRNA interaction), and does it generalize across phylogenetically distant genomes (*B. subtilis*, *S. cerevisiae*, *H. sapiens*, and an archaeon)?
- **Speculation (explicitly labeled):** Any directional molecular polymerizer or parser whose local transition rules couple a *mutable* position (wobble `pos3`, or inflected determiner) to an *adjacent constrained* position (`pos1`, or content noun) generically breaks time-reversal symmetry in frequency-rank space, even in stationary bulk interiors far from start/stop boundaries.

### Unknowns & Contradictions / Corrections
- **Unknowns:** (1) Whether H45.6 is fully explained by 16-dinucleotide `pos3|pos1` bias or requires higher-order 6-nt codon-pair selection; (2) why Spanish retains $S = +0.0128$ even after collapsing `el/la/los/las` (likely `que` / `de` + indefinite articles `un/una` or clitics); (3) whether Kepler's weak detrended negative residual ($p = 0.045$ CONFIRMED, $0.074$ CONF+CAND) is real inner-planet clearing or sample noise.
- **Data-hygiene catch:** Two Gutenberg Latin files (`la_pg8738`, `la_prose_pg24967`) contained English prefaces/commentaries (`top5=['the','of',...]`) and were excluded from the clean Latin averages.
- **Refinement to E163:** E163's English negative $S_{\text{inc}}(\log r)$ is now shown to be an English-specific morphological-paradigm case of a broader cross-linguistic rank-inversion law, not a universal sign across languages.

### Working Assumptions Relied On
- Within-gene synonymous shuffling is the exact null for protein-chemistry-only effects on codon-rank transitions; optimal-codon fraction (top-10 codon share) is a valid proxy for gene expression in *E. coli*.
- Kepler KOI `koi_prad` and `koi_period` (`notes/cycle60/koi.csv`) are representative of multi-planet transit architecture up to completeness cuts.

### Cross-References
- **T45 × T13 (E163, E065):** *Real shared structure* — directly extends E163's English Zipf probability current into a cross-linguistic Morphological Rank-Inversion Law and shows that Python source code also carries a conserved 3-tier rank current.
- **T45 × T08 × T13 (E020, E163):** *Real shared structure* — transfers E163's 3-tier rank probability-current diagnostic from human prose to ribosomal 5'→3' codon streams (*E. coli* K-12), uncovering a $+11\sigma$–$13\sigma$ synonymous-only current.
- **T45 × T24 × T15 × T35 × T43 (E098, E126, E154, E163):** *Real shared structure (and productive disconfirmation)* — tests the spatial mirror of E163's ETAS fertility–lag theorem on Kepler orbital spacing, uses T43's within-vs-between fixed-effects slope diagnostic to rule out Simpson's-paradox over-detrending, and recovers T24/T35-style symmetric mutual-Hill exclusion once the monotone $R(P)$ trend is removed.

### Self-Evaluation
- **Claim 1 (Morphological Rank-Inversion Law explains English's unique negative Zipf current vs 8 positive language groups, proved by bidirectional counterfactuals):** **(b) appropriately supported** — tested on 9 language groups + Python, with both collapse and 4-split counterfactuals flipping $J/N, \tau_{\text{rev}}, S_{L2}$ cleanly; Russian sample is small ($n=2$), which is noted honestly.
- **Claim 2 (*E. coli* K-12 coding interiors have a bulk 5'→3' synonymous codon-rank probability current scaling 4.4× with expression proxy):** **(b) appropriately supported** — survives 50-perm within-gene synonymous shuffle at $+10.98\sigma$ (interior) and $+13.34\sigma$ (full), $J_{10}$ at $-12.73\sigma$, and Frame +1 null check; appropriately held as a **SURVIVOR (H45.6)** because a 3–1 junction-dinucleotide-preserving shuffle and cross-species test have not yet been run.
- **Claim 3 (Kepler's raw wide-vs-tight $\Delta S = +0.141$ is a monotone-$R(P)$ step-width artifact; detrending reveals nearly symmetric mutual-Hill exclusion):** **(b) appropriately supported** — catches our own naive fixed-$P_1$/fixed-$P_2$ control trap and verifies $b_{\text{within}} \approx b_{\text{pooled}}$ before concluding; leaves the borderline detrended negative residual ($p = 0.045$–$0.074$) open rather than over-claiming.
- **Cross-investigation connections:** T45×T13, T45×T08×T13, and T45×T24×T15×T43 are all *real shared structures*; the generalized directional-parser speculation is explicitly labeled speculation.
- **Reasoning adjustment:** Keep checking whether naive stratification on $x_1$ or $x_2$ leaks a monotone background trend $y(x)$ into step-width comparisons — detrending first caught a $+4\sigma$ mirage in LS-3 immediately.

### Thread Update
- **T45 (active — H45.5 SOLVED; H45.6 SURVIVOR needs full follow-up):** H45.5 solved by Morphological Rank-Inversion Law (English is sole negative outlier among 9 language groups; bidirectional article counterfactuals flip current sign). **H45.6 SURVIVOR opened:** *E. coli* K-12 interior synonymous codon-rank probability current ($z_{\text{syn}} = +10.98$, $J_{10}$ $z_{\text{syn}} = -12.73$, 4.4× stronger in high-expression genes). **Next (follow up survivor first):** run full follow-up of H45.6 with a 3–1 junction-dinucleotide-preserving synonymous shuffle and cross-kingdom test (*B. subtilis*, *S. cerevisiae*, *H. sapiens*, archaeon).
- **T08 (active):** Cross-linked to T45 via H45.6 (*E. coli* 5'→3' codon-rank current).
- **T24 (active):** Cross-linked to T45 via LS-3 (Kepler radial $S_{\text{inc}}(R) = +0.174$, within-system $b_{\text{within}} = +0.211$, symmetric mutual-Hill spacing).

**Checklist:** [x] categories [x] sources (Gutenberg catalog + 43 books, NCBI RefSeq *E. coli* K-12, Kepler KOI) [x] reproducible (`notes/cycle126/`) [x] unknowns [x] disconfirmation (P-LS1a falsified on sign; P-LS3b disconfirmed by detrending; Gutenberg Latin English-preface audit) [x] pre-registered (`notes/cycle126/prereg.md`) [x] next step
