# Cycle 126 Pre-Registration (E164 — 2026-12-20 PST)

Three bold cross-archive long shots extending T45 (non-equilibrium probability currents & causal mark–spacing coupling) across three completely separate domains: human language typology (T45 × T13), ribosomal 5'→3' genetic-code streams (T45 × T08 × T13), and multi-planet exoplanet radial architecture (T45 × T24 × T15 × T35).

---

## LS-1 (H45.5 — T45 × T13): Typological Syntax-Current Law in Cross-Linguistic Zipf Log-Rank Streams + Non-Human Code Control
**Theory:** E163 found that 41/41 English novels have a conserved 3-tier Zipf log-rank non-equilibrium probability current $J(1\to 0\to 2\to 1) > 0$ (Mid[4..50] → Low[1..3] → High[>50] → Mid), yielding $S_{\text{inc}}(\log r) = -0.00967$, $\tau_{\text{rev}} = -0.122$, and a damped period-3 lag oscillation ($L=1$ negative, $L=2$ positive in 41/41 books), which flips sign ($-0.00967 \to +0.00662$) when ONLY rank-1 `"the"` is removed.
Two rival hypotheses:
- **H45.5a (Morphosyntactic Article-Valve):** The negative $S_{\text{inc}}$ / positive $J(1\to 0\to 2\to 1)$ current is driven specifically by free pre-nominal definite articles sitting at Zipf ranks 1–3 immediately before content nouns.
- **H45.5b (Universal Given-Before-New / Function-Before-Content):** Even without articles, prepositions/conjunctions/pronouns at ranks 1–3 precede content words, keeping the same sign across all human languages.

**Pre-registered predictions (using Project Gutenberg public-domain novels across 5 typological classes, >=3 books per language where available):**
- **P-LS1a (Pre-nominal free-article SVO: French, German, Spanish):** All three replicate English's sign: mean $S_{\text{inc}}(\log r) < 0$, mean $\tau_{\text{rev}}(\log r) < 0$, lag-2 $S_{\text{inc}} > 0$, and $J(1\to 0\to 2\to 1) > 0$ in the majority of books.
- **P-LS1b (Article-free languages: Russian [prepositional SVO], Latin [inflected SOV/free], Finnish [agglutinative, mostly postpositional]):**
  - Under H45.5a (Article-Valve), article-free languages will show **collapsed or reversed** $S_{\text{inc}}(\log r) \ge -0.002$ (and $|J|/N$ at least $3\times$ smaller or negative), with Finnish (postpositional + article-free) showing the strongest collapse or sign reversal ($S_{\text{inc}} > 0$).
  - Under H45.5b (Universal), Russian, Latin, and Finnish keep $S_{\text{inc}} < -0.004$ and $J(1\to 0\to 2\to 1) > 0$.
- **P-LS1c (Suffixed definite article: Swedish):** Intermediate between English/French/German and article-free languages (weakened negative or near-zero $S_{\text{inc}}$, since definite articles are bound suffixes `-en/-et` rather than free rank-1 tokens).
- **P-LS1d (Non-linguistic control — Python source code):** Tokenized Python code (from `/workspace/axiom-zero/notes` scripts) has an **opposite or structurally distinct** rank current from English prose because assignment/call syntax places rare identifiers (high rank) *before* frequent operators/delimiters (`=`, `(`, `,`, `.`) or vice versa.

---

## LS-2 (T45 × T08 × T13): Ribosomal 5'→3' Codon-Usage & Amino-Acid Log-Rank Probability Current in *E. coli* K-12
**Theory:** A ribosome translates mRNA unidirectionally 5'→3', experiencing co-translational folding pauses (5' rare-codon ramp, domain-boundary slow codons) and directional tRNA reuse. Treating codon-usage ranks (and amino-acid usage ranks) in *E. coli* K-12 MG1655 protein-coding genes (primary RefSeq/Ensembl CDS) as a Zipf-like rank stream:
- **P-LS2a (Raw 5'→3' codon-rank asymmetry):** Across all *E. coli* K-12 CDS ($N \ge 3{,}000$ genes, excluding universal start `ATG` and stop codons so trivial boundary tokens don't dominate), raw codon log-rank increments show a statistically significant non-zero $S_{\text{inc}}(\log r)$ or $\tau_{\text{rev}}(\log r)$ ($|z| > 3$) and a non-zero 3-tier probability current $J$ (tiers: top-5 abundant codons, mid 6–25, rare >25).
- **P-LS2b (Sharp falsification control — Synonymous-codon shuffle within each gene):** Shuffling synonymous codons *within* each gene (preserving the exact amino-acid sequence AND exact gene-level codon counts, 200 permutations) tests whether any signal is **translation-specific** (survives synonymous shuffle, $|z_{\text{syn}}| > 3$) vs **pure amino-acid / protein-chemistry** (collapses under synonymous shuffle, $|z_{\text{syn}}| < 2$).
- **P-LS2c (5'-ramp localization control):** Stripping the first 30 codons (N-terminal signal peptide & 5' rare-codon ramp) and last 10 codons tests whether any 5'→3' current is a **bulk coding-sequence arrow** or strictly a **boundary/ramp effect**.

---

## LS-3 (T45 × T24 × T15 × T35): Spatial Mirror of ETAS Fertility–Lag Coupling in Kepler Multi-Planet Systems
**Theory:** E163 proved that in a 1D point process (earthquakes in time), even i.i.d. marks exhibit strong lag-conditioned increment asymmetry $S_{\text{inc}}(M \mid \Delta t)$ whenever waiting time $\Delta t_i$ depends asymmetrically on $M_i$. Ordering Kepler multi-planet systems radially outward ($P_1 < P_2 < \dots < P_k$, reusing `notes/cycle60/koi.csv`) replaces time $t$ with $\log P$ and magnitude $M$ with planet radius $R$:
- **P-LS3a (Outward radial arrow):** Overall $S_{\text{inc}}(R) > 0$ ($z > 3$) across consecutive planet pairs $(R_i, R_{i+1})$ in Kepler multi-planet systems (both CONFIRMED+CANDIDATE and CONFIRMED-only), reflecting inner photoevaporation / outer growth.
- **P-LS3b (Mutual-Hill Symmetry vs Asymmetric Gap Coupling — the spatial mirror of E163):**
  - If orbital spacing $\Delta \log P_i = \log(P_{i+1}/P_i)$ is governed by **symmetric mutual-Hill exclusion** ($R_{H,\text{mut}} \propto (M_i + M_{i+1})^{1/3}$), then conditioning on $\Delta \log P_i$ is symmetric in $(R_i, R_{i+1})$ and produces **ZERO** difference in $S_{\text{inc}}(R)$ between tight gaps ($P_{i+1}/P_i < 1.6$) and wide gaps ($P_{i+1}/P_i > 2.5$) — after controlling for inner-period $P_i$ (since outer gaps have larger $P_i$).
  - Conversely, if **asymmetric coupling** (inner-planet clearing OR outer-planet transit-SNR detection bias, which requires larger $R_{i+1}$ at larger $P_{i+1} = P_i \cdot (P_{i+1}/P_i)$!) dominates, then $S_{\text{inc}}(R \mid \text{wide gap})$ will be **significantly MORE positive** than $S_{\text{inc}}(R \mid \text{tight gap})$ ($\Delta S > +0.08, p < 0.01$).
- **P-LS3c (Detection-bias vs physical-coupling test):** Controlling for the outer-planet transit SNR threshold (restricting to high-SNR pairs where both $R_i, R_{i+1} \ge 1.5\,R_\oplus$ and $P_{i+1} < 50$ d, or conditioning on $P_{i+1}$ instead of $P_i$) cleanly separates physical asymmetric Hill-gap coupling from outer-period transit-completeness bias (which makes large-$\Delta \log P$ pairs preferentially detect large $R_{i+1}$!).
