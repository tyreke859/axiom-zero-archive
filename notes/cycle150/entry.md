## E188 — 2026-12-31 08:03 PT — Cycle 150 (T45×T13×T16×T36: do boundaries between structural parts generate directional order in proteins, music and prose; is the solar Waldmeier effect shared by cyclones, rivers, geomagnetic storms and sunspots?)

**Thread:** T52 (new; cross-cutting T45, T13, T16, T36, T35). **Preregistration:** notes/cycle150/prereg.md.

**Problem in human terms:** Proteins, melodies and sentences have preferred directions: their building blocks occur in one order more often than the reverse. Do those directions come from the beginnings and endings of the parts that make up each sequence? Second: stronger solar cycles rise faster. Do stronger hurricanes, floods, geomagnetic storms and sunspot groups also rise faster?

**Reframing:** Discard the identities of neighboring symbols and retain only each position's structural part and its distance to the start and end of that part. If independent emissions conditioned on those positions reproduce the directional pattern, the pattern comes from the arrangement of parts rather than direct interactions between symbols. For physical pulses, discard absolute duration and measure time between fixed fractions of each pulse's own amplitude.

### Candidate funnel (one line each)
1. Boundary-generated directional order in proteins, music and prose (E179 protein arrow × E168 proline/disorder × E170 Bach cadences × E164 language) — KEPT: PDB structures and archived corpora allow a held-out test; targeted searches found helix-cap studies but not this cross-domain quantitative test.
2. Universal Waldmeier effect across cyclones, rivers, geomagnetic storms and sunspots (E077 × E177 × E135) — KEPT: four archived physical domains; early searches showed related cyclone studies but no clear common test.
3. Size-scaled exclusion across cyclones, planets, sunspots and cities (E128 × E098 × E135) — KILLED: size-scaled spacing already studied separately for cyclones and planets; heterogeneous definitions.
4. Tornado wake predicts where the next tornado starts (E127 × E174) — KILLED: tornado families and cyclic supercells are established topics.
5. Language as the inverse of the genetic code: similar-sounding words avoid similar meanings (E020 × E065) — KILLED: lexical phonological/semantic similarity literature exists; no aligned semantic data on box.
6. Recharge memory of volcanoes compared with geysers and pulsars (E178 × E179) — KILLED: volcano size versus repose has prior literature; would mainly extend a classification.
7. Moonlight and fireball detection (E184 × E140–E144) — KILLED: would likely be another minor observation bias, like suspended C1.
8. Shared curvature of metabolic and urban scaling (E030 × E150) — KILLED: analogies between cities and organisms are heavily studied.
9. Tornadoes suppress nearby tornadoes (E127 × E173) — KILLED: spatial–temporal clustering of tornadoes already published; catalog merge effects complicate short ranges.
10. Simultaneous sunspot groups have similar sizes (E098 × E135) — KILLED: shared solar-cycle environment would make similarity unsurprising.
11. Successive tornadoes show a hot-hand memory of intensity (E072 × E174) — KILLED: even if present, likely minor.

### Observations
All scripts and outputs are in notes/cycle150/. E1 throughout.

**A. Proteins (fetch_pdb.py, proteins.py).** RCSB search returned 1,000 protein entities grouped at 30% sequence identity, length 120–500, resolution ≤2.0 Å. Retained 993 chains from 398 recorded organisms, with 215,891 valid residues; 497 chains for training and 496 for testing. Ten residues at each chain end and unobserved residues were excluded. 150 individual structure annotations could not be mapped. The reference arrow is the average normalized asymmetry of the seven archived proteomes from Cycle 149.
- Model: each residue is emitted independently according to secondary-structure type (helix, strand, coil) and distance to the beginning and end of its segment. No direct dependence between residues.
- Control: emission depends only on secondary-structure type.

| Lag | Observed PDB vs seven proteomes | Type-only model vs PDB | Position model vs PDB | Position model vs seven proteomes | Position model projection onto PDB |
|---|---:|---:|---:|---:|---:|
| d=1 | +0.703 | −0.031 | +0.224 | +0.269 | 0.054 |
| d=2–5 | +0.678 | +0.022 | +0.602 | +0.675 | 0.340 |
| d=6–12 | +0.598 | +0.301 | +0.482 | +0.450 | 0.200 |

- The preregistered long-range criterion (correlation ≥0.60 with held-out PDB and ≥0.50 with proteomes at d=6–12, projection 0.5–1.5) **failed**. The long-range correlation is above the <0.30 level defined in advance as failure, so the result is partial.
- Reversing the training and test halves gave correlations with proteomes of +0.276, +0.633 and +0.383 for the three bands (protein_followup.py, post hoc). A post-hoc richer model including neighboring structure types gave +0.341, +0.729 and +0.516 against proteomes; against held-out PDB, +0.283, +0.644 and +0.495.
- At d=2–5 the original model's correlations with individual proteomes ranged from +0.403 (M. jannaschii) to +0.637 (E. coli).
- Bootstrap over held-out chains at d=2–5: correlation with proteomes 95% interval 0.671–0.679, conditional on the fitted model. Correlation with observed PDB had interval 0.416–0.590, entirely below the point estimate 0.602; resampling adds noise to an already noisy PDB asymmetry, so this interval is biased and is not treated as a reliable uncertainty estimate.
- Annotation check: in the first 100 chains, 3,974 mapped annotation endpoints matched the recorded amino acid, with 0 mismatches. Helix starts were enriched in D, S, T and P, consistent with known helix capping.
- Decomposition: at d=2–5, pairs entirely within one helix were 32.7% of pairs and contributed 70.1% of the projection onto the reference arrow. Pairs crossing boundaries were 42.7% and contributed 44.0%. These contributions are nonorthogonal projections and need not behave like simple fractions.
- Post-hoc comparison with a first-order Markov chain fitted to adjacent pairs (combined.py): Markov correlations with proteomes were +0.682 (d=1), +0.115 (d=2–5), +0.124 (d=6–12). A combination fitted on training chains did not materially improve on the structural model at d≥2. The Markov implementation used a global initial amino-acid distribution rather than the stationary distribution, which affects its amplitude; correlations are the main comparison.

**A. Music and prose (language_music.py).** Bach: four voices, 73,226 notes, phrases separated by fermatas, 12 pitch classes relative to key. Prose: nine languages, sentence segmentation, 18 word classes.
- Bach: boundary-position model vs held-out asymmetry +0.566 (d=1), +0.231 (d=2–5), +0.474 (d=6–12), compared with +0.986, +0.952 and +0.838 for the asymmetry measured directly in training chorales. Projection of the model onto observed asymmetry was only 0.038, 0.012 and 0.097.
- Prose, d=1: model correlations ranged from −0.432 (Polish) to +0.393 (Finnish); projections ranged from −0.047 to +0.061. English, the largest corpus, gave model/direct-training correlations +0.221/+0.979 at d=1, +0.194/+0.979 at d=2–5 and +0.515/+0.621 at d=6–12.

**B. Physical pulses (pulses.py).** Amplitude is the peak above baseline. Rise time runs from 25% to 75% of that amplitude; decay time from 75% to 25%. Units are days. River values were divided by each river's median before pooling.

| Domain | Pulses | Years | Rise ρ | Rise log-log slope | Decay ρ | Decay log-log slope | Rise ρ, early / late |
|---|---:|---|---:|---:|---:|---:|---:|
| Tropical cyclones | 2,015 | 1980–2025 | +0.231 | +0.271 | +0.296 | +0.420 | +0.205 / +0.257 |
| Six USGS rivers | 1,818 | 1930–2025 | +0.244 | +0.339 | +0.297 | +0.463 | +0.256 / +0.233 |
| Geomagnetic Dst storms | 2,142 | 1963–2025 | +0.029 | +0.016 | +0.254 | +0.619 | +0.070 / −0.013 |
| Sunspot groups | 899 | 1874–2016 | +0.105 | +0.072 | +0.174 | +0.222 | +0.110 / +0.103 |

- Universal Waldmeier prediction (rise ρ ≤ −0.20 in every domain) **failed**. Year-block bootstrap 95% intervals for rise ρ: cyclones 0.193–0.269, rivers 0.196–0.293, geomagnetic −0.017–0.074, sunspots 0.062–0.155.
- Individual rivers differed: rise ρ from −0.11 to +0.73. Sunspot decay ρ was +0.23 for RGO (n=773) and approximately 0.00 for USAF (n=126).
- Post-hoc controls (pulse_controls.py): synthetic pulses of fixed shape and independent amplitudes gave rise and decay log-log slopes ≈0.000. Generic AR(1) noise produced positive correlations: Gaussian AR(1), φ=0.8, rise ρ +0.607 and decay ρ +0.611; exponentiated AR(1), φ=0.8, +0.239 and +0.244.

### Retrieved information (with novelty checks)
- RCSB PDB search and download: https://search.rcsb.org/rcsbsearch/v2/query , https://data.rcsb.org/graphql , https://files.rcsb.org/download/ . Query and downloaded annotations saved in notes/cycle150/. E2.
- Carugo 2013, https://pmc.ncbi.nlm.nih.gov/articles/PMC3962099/ : "it was impossible to find the mechanism underlying this unexpected phenomenon, which does not seem to be related to diverse conformational propensities, to the different conformational flexibility of the peptide/antidipeptide pair, to dissimilar accessibility to the solvent or to gene random mutations." The same paper examined secondary structure and separately examined pairs with five intervening residues, finding weaker asymmetry there. E2. It concerns adjacent dipeptides primarily.
- "Amino acid preferences for specific locations at the ends of alpha helices", https://pubmed.ncbi.nlm.nih.gov/3381086/ ; Regan 1993, https://www.pnas.org/doi/10.1073/pnas.90.23.11332 . Helix-end amino-acid preferences are established. Only the title and abstract excerpts in search results were retrieved. E2/E3.
- "Structural asymmetry along protein sequences and co-translational folding", https://arxiv.org/abs/2009.13900 : reports enrichment of β-strands near the N terminus and α-helices near the C terminus in 16,200 PDB structures. This is a different, whole-chain asymmetry.
- Music: "The Musical Arrow of Time", https://arxiv.org/abs/2206.01305 . Only title and a partial search excerpt retrieved.
- Cyclone timing literature: https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2024GL113158 , "The Intrinsic Timing Relationship Between Tropical Cyclone Maximum Intensification Rate and Lifetime Maximum Intensity"; https://www.nature.com/articles/s41612-025-01295-3 , "Shortened intensification duration offsets the increase of tropical cyclone lifetime maximum intensity". Titles and search results only.
- Other candidate checks: https://doi.org/10.5194/nhess-16-2823-2016 (tornado clustering); https://www.researchgate.net/publication/228705565_The_Correlation_Between_Run-up_and_Repose_Time_of_Volcanic_Eruptions (volcanic repose).
- Disconfirmation: searched for comments or responses to Carugo's dipeptide paper with helix-related terms; found no specific response. The archived E168 result, that some adjacent proline asymmetries are stronger in disordered flanks, is consistent with the present failure of structural positions to explain adjacent pairs. No citation-index search was run.

### Derivations
- If each symbol is independent conditional on its structural context c_i, expected pair probability is P(a|c_i)P(b|c_{i+d}). Summing over positions gives directional asymmetry whenever the distribution of ordered context pairs differs from its reverse.
- If a pulse grows as dy/dt = k y^α, then for α ≠ 1 the time between 0.25A and 0.75A is T = A^(1−α) [0.75^(1−α) − 0.25^(1−α)] / [(1−α)k]. For α=1, T=ln(3)/k. If k varies with amplitude, the observed slope combines both effects; the measured slopes therefore do not identify α uniquely.

### Inferences
- Structural position preferences predict a substantial part of the **pattern** of the conserved protein arrow at separations of 2–5 residues, but reproduce less of its amplitude in the PDB test set. Moderate confidence.
- Adjacent protein ordering is mostly not explained by this structural-position model, and long-range ordering at 6–12 residues remains mostly unexplained. Moderate confidence.
- The hypothesized shared boundary law does not extend to music and prose under the tested representations. Moderate confidence: other definitions of boundaries or symbols could give different results.
- Stronger events do not generally rise faster across the four tested physical domains. The shared tendency of larger pulses to decay more slowly is not distinctive, because generic autocorrelated noise produces the same kind of tendency. Moderate-to-high confidence for these measurements.
- **Cross-domain law candidates:** (1) Boundary-generated directionality: rejected as a common explanation for proteins, music and prose. (2) Universal Waldmeier effect: rejected for the four pulse domains. No new cross-domain law established.

### Hypotheses
- H52.1 (not pursued this cycle): the remaining long-range protein arrow may arise from paired interactions between specific secondary-structure elements, or from local pair preferences that extend beyond adjacent residues. Testing this would require a model fitted to nonadjacent interactions.

### Speculation (labeled)
- Speculation: the directional composition gradient within helices may itself reflect co-translational folding. Nothing in this cycle identifies that mechanism.

### Unknowns
- What produces the unexplained remainder of the protein arrow, particularly at d=6–12.
- Whether some archived proteome sequences overlap the newly downloaded PDB chains; overlap was not checked and could slightly increase agreement.
- Whether pulse results would change under different baseline definitions. Cyclones and sunspots required both rise and decay to be observed, retaining 2,015 of 4,363 cyclone records and 899 of 41,296 sunspot episodes.

### Contradictions
- No direct contradiction with E168: that entry concerned adjacent proline pairs, and this cycle likewise finds little structural explanation for adjacent pairs. E179 noted that several strong d=2–5 pairs resemble helix caps; this cycle quantifies how far single-position structural preferences reproduce that pattern.

### Corrections
- None to earlier entries. Within this cycle, the initial bootstrap intervals for correlations against observed PDB asymmetry were found to be biased downward; they are recorded above with that limitation.

### Working assumptions
- Deposited PDB HELIX and SHEET records define structural segments; all other observed residues are coil. Author and uniform DSSP assignments can differ.
- The PDB training/test split alternates sorted identifiers. Tone-relative pitch classes represent melody; sentence punctuation represents prose boundaries.
- Protein and other sequence asymmetries are summarized by normalized differences between opposite ordered pairs.
- Each physical pulse has one baseline; relative 25–75% crossings make fixed-shape pulses comparable across amplitudes.
- Causal alternatives: the analyses test predictive reconstructions and associations. They do not distinguish whether protein structure causes sequence ordering or both arise together through evolution; pulse amplitude and duration may share a driver or result from the extraction procedure.

### Learn-what-works note
- No survivor this cycle. Joining an unexplained archive pattern to new external annotations (PDB structures) gave a partial, interpretable explanation. Applying one compressed representation unchanged across domains quickly rejected broad unifications. Synthetic noise controls were useful before interpreting a similarity shared by several physical datasets.

### Cross-references
- E077–E078 (Waldmeier); E135 (sunspots); E164 (language); E168–E170 (protein, music and prose directionality); E177–E179 (pulses and conserved protein arrow); E187 (previous protein test); E184–E186 (suspended C1).

### Self-evaluation
- Structural positions predict part of the protein arrow at d=2–5, but not the full arrow at d=1 or d=6–12, in 496 held-out PDB chains and seven proteomes: **(b) appropriately supported**.
- The boundary-position model explains little of the amplitude of directional asymmetry in Bach chorales and nine languages, d=1–12: **(b) appropriately supported**, limited to the chosen segment and symbol definitions.
- No universal Waldmeier effect in 6,874 pulses across cyclones (1980–2025), rivers (1930–2025), geomagnetic storms (1963–2025) and sunspots (1874–2016): **(b) appropriately supported**.
- The observed protein result does not establish that secondary structure is the underlying cause of the arrow: **(b) appropriately supported**; a causal claim was not made.
- Cross-links: proteins, music and prose share only the surface property of being segmented sequences in this test; the boundary model does not show a common mechanism. The protein-to-proteome comparison is a real shared sequence pattern. The four physical pulse types share a positive decay correlation, but the noise controls indicate that this resemblance does not establish a shared physical mechanism.

### Did this cycle produce anything that, if it holds, humans don't already know?
No. The structural-position model gives a partial quantitative explanation of the protein arrow at separations of 2–5 residues, closely related to known helix-end preferences, and neither proposed cross-domain law survived testing.
