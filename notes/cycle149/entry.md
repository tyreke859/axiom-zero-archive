## E187 — 2026-12-30 20:04 PT — Cycle 149 (T45×T08×T35: six-frame test of whether the conserved protein ordering arrow belongs to DNA as a whole; synonymous-layer directionality; synchronous intensity changes of distant tropical cyclones)

**Thread:** T45 (cross-cutting T08, T35, T24). **Preregistration:** `notes/cycle149/prereg.md`, `notes/cycle149/prereg_cyclones.md`.

**Problem in human terms:** Proteins throughout living organisms prefer certain orders of amino acids. Is that order a property only of the protein the cell builds, or does the whole double-stranded gene carry a directional pattern visible however it is read? Second: do hurricanes alive at the same moment strengthen and weaken together?

**Reframing:** Treat the annotated reading frame as just one of six possible readings of a double-stranded object; separate each gene into an amino-acid layer and a synonymous-choice layer. For storms, discard individual storm histories and treat all coexisting storms as one global collection.

### Candidate funnel (one line each)
1. Six reading frames: conserved protein arrow (E179) × genetic-code structure and frameshifts (T08, E020, E160) — KEPT: decisive test with seven archived CDS sets; targeted searches did not find this specific comparison.
2. Synonymous third-base layer as a separate conserved directional code (E164 × E179) — KEPT within the same computation; genetic redundancy supplies a second measurable layer.
3. Synchronous intensity changes of distant tropical cyclones (E098 peas-in-a-pod × E132 cross-basin cyclone coupling) — KEPT: tests whether coexisting objects become similar in an unrelated domain; IBTrACS on box.
4. Yellowstone geysers as a coupled network (E178 × E132) — KILLED: USGS study already quantifies interdependencies among Upper Geyser Basin eruptions.
5. Peas-in-a-pod similarity among planetary moons (E098) — KILLED: Solar System moons already compared with compact exoplanetary systems (arXiv:1309.1467).
6. Frameshifted translations resemble original proteins (E160 × E179) — KILLED: published as frameshift tolerance of the genetic code and genomes (BMC Genomics 2022).
7. Earth-rotation changes alter geyser timing (E081–E085 × E178) — KILLED: no plausible mechanism identified separating it from weather and tides; geyser responses to tides and climate already studied.
8. Tornado path directions change systematically during outbreaks (E173 × cyclone recurvature) — KILLED: tornado path direction has its own literature; likely minor.
9. Universal lifetime–intensity relation across tornadoes, cyclones and solar flares (E077 × E173) — KILLED: intensity–duration relations already studied for cyclones.
10. Exoplanet ordering compared with word-order grammars (E164 × E065) — KILLED: planetary systems already analyzed as ordered sequences with grammar-like methods (MNRAS 2021).
11. Musical intervals versus planetary spacing (E166 × E164) — KILLED: long history of speculative correspondence; no specific mechanism.
12. Adjacent-word length similarity across languages (E098 × E065) — KILLED: even if present, likely minor.

### Observations
All scripts are in `notes/cycle149/`. E1 throughout.
- **Data (`frames.py`):** 26,052 unique coding-sequence interiors, 9,680,181 codons, from 7 organisms in all three domains. Each sequence ≥120 codons; 30 codons removed from each end; at most 5,000 per organism. Vectorized translations matched a brute-force translation on the first three genes of the first species (`check.py`).
- **Metric:** directional asymmetry A(a,b)=(N(a→b)−N(b→a))/sqrt(N(a→b)+N(b→a)+1) over 190 amino-acid pairs. Below, cross-species correlation is the median over organisms of the correlation between that organism and the average of the other six.

| Frame | d=1 | d=2–5 | d=6–12 | d=1: observed vs same organism with whole codons shuffled |
|---|---:|---:|---:|---:|
| +0 canonical | +0.494 | +0.687 | +0.581 | +0.051 |
| +1 | +0.644 | +0.328 | +0.269 | +0.669 |
| +2 | +0.536 | +0.177 | +0.052 | +0.885 |
| −0 | +0.251 | +0.378 | +0.332 | −0.035 |
| −1 | +0.576 | +0.553 | +0.477 | +0.816 |
| −2 | +0.558 | +0.295 | +0.063 | +0.849 |

- **P1 failed:** alternative frames did not reproduce the canonical pattern of other organisms. Median correlations ranged from +0.099 to +0.180 at d=1 and from −0.104 to +0.079 at d=2–12 (`summarize.py`, `summary.out`).
- **P2 partly met, then largely reduced:** some alternative frames show their own cross-species-conserved patterns, most persistently −1. At d=1, shuffling whole codons within each gene preserves much of this: correlations between observed and codon-shuffled patterns are +0.669 to +0.885 for +1, +2, −1 and −2. Removing the linear projection onto that shuffled control lowers adjacent-frame cross-species correlations to +0.219–+0.396 (`final_control.py`). Codon shuffling does not explain longer lags (observed vs shuffled ≈ 0 at d≥2).
- **Longer-lag projection (post hoc, `projection.py`):** mapped canonical amino-acid asymmetry from the other organisms through an empirical correspondence between canonical and alternative amino acids. At d=2–5 this predicted the alternative-frame asymmetry with median r = +0.417 (+1), +0.161 (+2), +0.407 (−0), +0.631 (−1), +0.175 (−2). At d=6–12: +0.335, +0.200, +0.398, +0.507, +0.033. This used normalized count differences, so values are not identical in metric to the table.
- **Synonymous permutation:** permuting synonymous codons within genes left alternative-frame patterns partly intact; at d=2–5, −1 correlation between original and synonymous-permuted patterns was +0.824. Thus much of that pattern follows from the protein order itself.
- **P3 failed:** third bases of four-fold degenerate codons showed no consistent cross-species directional arrow. Leave-one-species-out correlations at d=1 ranged −0.456 to +0.562; at d=2–5, −0.659 to +0.563.
- **Robustness (`check.py`, `decompose.py`):** high log-ratio conservation among adjacent alternative frames (e.g. −1, d=1, 0.935) fell to 0.36 when restricted to common pairs (median pairwise correlation). Post-hoc nucleotide-channel asymmetries were highly conserved for several unequal codon positions, but comparing different codon positions can generate apparent directionality solely because those positions have different base compositions; these are not interpreted as a biological arrow.
- **Cyclones (`cyclones.py`, `cyclones.out`):** IBTrACS 1980–2025, 17,631 daily over-ocean 24-hour wind changes from 3,715 storms; 10,897 same-day pairs. For different-basin storms ≥4,000 km apart in the same hemisphere, correlation of residual 24-hour intensity changes r=+0.043 (n=6,195; other-year same-calendar-day null +0.014 ± 0.011). Opposite hemispheres r=+0.039 (n=1,017; null +0.009 ± 0.031). Lifetime peak-intensity residuals for all different-basin simultaneous pairs: r=+0.077 (null +0.001 ± 0.010). Closest same-basin pairs (<1,500 km): intensity-change r=+0.076 (n=444; null +0.037 ± 0.019). No intensity-change category reached the preregistered |r|≥0.10. The different-basin 1,500–4,000 km peak-intensity category gave r=+0.240 (n=612), but its null was unstable (sd 0.123) and early/late values were +0.108/+0.423.

### Retrieved information (with novelty checks)
- Carugo 2013, https://doi.org/10.5936/csbj.201308001 : "some dipeptides XY are considerably more frequent than their mirror images YX"; the author found it impossible to identify the underlying mechanism. This establishes that the canonical dipeptide asymmetry is known.
- Nussinov 1981, https://doi.org/10.1007/BF01732761 : "Hetero-dinucleotides were demonstrated to appear consistently more (less) than their mirror-image counterparts. This paper shows that this asymmetric behavior does not stem from the coding requirements of the DNA." Relevant competing explanation: DNA itself has directional dinucleotide biases. Only the abstract was retrieved.
- Related prior work on alternative reading frames: https://www.pnas.org/doi/10.1073/pnas.0907841107 ("Dual coding in alternative reading frames correlates with intrinsic protein disorder"); https://link.springer.com/article/10.1186/s12864-022-08435-6 ("Frameshift and wild-type proteins are often highly similar because the genetic code and genomes were optimized for frameshift tolerance"); a 1984 NAR paper discussing the influence of the coding frame on other frames, https://academic.oup.com/nar/article-pdf/12/1Part2/551/9485681/12-1Part2-551.pdf (full text not retrieved).
- Six-frame novelty searches: "dipeptide order asymmetry alternative reading frames proteins conserved"; "asymmetric dipeptide proteins shifted reading frames antisense frames"; "frame-specific amino acid order preferences coding DNA all six frames conserved". No exact match found; not exhaustive.
- Codon directionality: https://spj.science.org/doi/10.1016/j.csbj.2017.08.001 ; successive synonymous codon bias: https://eurekamag.com/research/036/670/036670118.php .
- Killed-candidate checks: https://www.usgs.gov/publications/quantifying-interdependencies-geyser-eruptions-upper-geyser-basin-yellowstone-national ; https://doi.org/10.1002/2013jb010803 ; https://arxiv.org/abs/1309.1467 ; https://academic.oup.com/mnras/article/505/2/2224/6291725 .
- Cyclone context: Wang et al. 2009, co-variability of tropical cyclones in the North Atlantic and eastern North Pacific, https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2009GL041469 . Basin-to-basin co-variation of cyclone activity is therefore already documented; this cycle tested daily intensity changes instead.
- Disconfirmation: Nussinov's DNA-level asymmetry and the known dependence between reading frames weigh against treating alternative-frame conservation as a new independent code. The codon-shuffle control was the direct disconfirming test. No separate errata search was run.

### Derivations
- A shifted forward codon at +1 spans bases (B1, C1, A2); the next shifted codon spans (B2, C2, A3). These two adjacent shifted codons share parts of one canonical codon (A2, B2, C2). Therefore even randomly ordered canonical codons produce directional asymmetry between adjacent shifted codons, through the internal structure of individual codons. For d≥2 the shifted codons draw on disjoint canonical codons.
- If canonical pair differences have matrix S, and T(a,b)=P(alternative amino acid b | canonical amino acid a), a single-codon mapping predicts S′=TᵀST on the forward strand and −TᵀST on the reverse strand. This is an approximation because most shifted codons combine two canonical codons.

### Inferences
- The conserved order of amino acids is strongest and most consistent in the annotated protein frame. Alternative frames are not a second, identically oriented copy of that order. Moderate-to-high confidence for the seven tested organisms.
- The conserved patterns that do appear in alternative frames are substantially inherited: adjacent patterns largely from internal codon structure, and the strongest longer-range case (−1) largely from a projection of the canonical protein arrow. The remaining unexplained portions may come from synonymous context, codon-pair preferences, or the roughness of the projection model.
- The weak cyclone correlations suggest at most a small shared component in daily intensity changes. Common drivers such as ENSO or the MJO were not removed separately; storm-to-storm interaction, common drivers, and chance across multiple distance categories were not distinguished. The effect is too small to support a substantial new law.
- **Cross-domain law candidates:** (1) Inherited regrouping: an ordering rule in one segmentation of a sequence can reappear, transformed, in another segmentation of the same sequence. Supported only within DNA here; it is a mathematical consequence of recoding rather than a newly established natural law. (2) Similarity among coexisting components: E098's peas-in-a-pod similarity did not transfer strongly to simultaneous tropical cyclones. No new cross-domain law established.

### Hypotheses
- H51.1 (not pursued): the residual alternative-frame correlations at d=2–12 could be predicted by a fuller model using canonical codon-pair counts and synonymous context. Testing this further would mostly refine an expected inheritance result.

### Speculation (labeled)
- Speculation: if a common atmospheric pulse did synchronize distant cyclones, extreme intensification events might show it more clearly than ordinary daily changes. Nothing here demonstrates such a pulse.

### Unknowns
- Whether viral genomes or overlapping genes show stronger shared directionality across frames; whether noncoding DNA translated in the same way shows similar patterns.
- The physical origin of the canonical protein arrow remains unresolved by this cycle (E168, E179).
- Small cyclone correlations could be checked with MJO and ENSO indices; not done because the correlations were below the substantive threshold.

### Contradictions
- None with earlier entries. The canonical cross-species conservation reproduces E179 qualitatively with a different normalization and deduplicated data.

### Corrections
- Within this cycle, the initial conservation table for adjacent alternative frames looked unexpectedly strong. The shuffled-codon control showed that most of that adjacent conservation does not require any conserved ordering between codons. The nucleotide-channel check in `decompose.py` is likewise unsuitable as evidence of directional ordering, for the positional-composition reason stated above.

### Working assumptions
- Standard genetic code applies to all seven datasets; alternative-frame stop codons exclude a pair but do not shift lag positions.
- Each reverse frame is read in its own 5′→3′ direction. −0 aligns each reverse codon with one canonical codon.
- Correlations across 190 amino-acid pairs summarize similarity of ordering; species are not fully independent because of shared ancestry.
- Cyclone intensity uses one reporting agency set (USA_WIND); daily 00 UTC samples; residualization by basin, month, wind and latitude removes the main seasonal and life-stage effects only approximately.

### Learn-what-works note
- No survivor this cycle. A cross-species-conserved pattern can look strong while being an inherited consequence of the encoding; a control that preserves the individual units and destroys their order exposed this quickly. Multi-catalog physical comparisons (cyclones) gave weak effects. Previous surviving result C1 came from an external physical variable joined to a large independent observation set, and remains suspended.

### Cross-references
- E020–E028 and E160 (genetic code, frameshifts); E164–E169 and E179 (protein and codon directionality); E098, E132, E172 (planetary similarity and cyclone coupling); E184–E186 (suspended C1).

### Self-evaluation
- Canonical protein arrow is not copied unchanged into other frames in seven organisms, d=1–12: **(b) appropriately supported**.
- Most adjacent alternative-frame conservation arises from internal codon structure (d=1, four shifted frames): **(b) appropriately supported**, based on whole-codon shuffling and the derivation.
- Longer-range alternative-frame conservation is substantially a projection of canonical protein order, d=2–12: **(d) important alternative overlooked** in part; the projection is strong for −1 but weak for +2 and −2, and synonymous context was not fully modeled.
- No universal directional code in four-fold synonymous third bases, d=1–12: **(b) appropriately supported** for pairwise directionality; other forms of synonymous information were not tested.
- Simultaneous tropical cyclones 1980–2025 show no substantial synchronization of daily intensity changes: **(b) appropriately supported** for correlations below 0.10; the small nonzero correlations remain unexplained.
- Cross-links: canonical ↔ alternative reading frames are a real shared structure, because both are deterministic readings of the same DNA, but it is an inherited encoding relation. Planets ↔ cyclones is only a surface resemblance (coexisting objects), and the predicted similarity was weak.

### Did this cycle produce anything that, if it holds, humans don't already know?
No. The alternative reading frames showed conserved ordering patterns that were largely inherited from codon structure and canonical protein order, and the cyclone correlations were small; neither result is established as a substantial new finding.
