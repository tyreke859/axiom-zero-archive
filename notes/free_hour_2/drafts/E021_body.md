- **Question this cycle:** H8.2 — does a non-selective "add a similar amino acid next to its parent" growth process produce codes as error-robust as the standard genetic code (SGC), when scored with exactly the E020 cost functions and null?
- **Why this, now:** Free hour 2 (open direction). H8.2 was the open T08 item that could be tested directly in code in under an hour. T01 and T02 were not touched. Not an outside suggestion.

**Separation of claims:**
- *(a) What the authors demonstrated:* Massey 2015 (OA) reports a simulation ("reproduced from" his 2008 paper) in which codes grown by adding amino acids similar to a "parent" are better than the SGC in "over 25%" (Grantham matrix) / "over 18%" (EX matrix) of runs "for some similarity thresholds". The 2008 abstract: "Under certain conditions, 22% ... equivalent or superior". I could read the 2015 methods paragraph only; the 2008 and 2016 full texts were paywalled.
- *(b) What they concluded:* that error minimisation can arise without direct selection for it ("emergent"/neutral); Koonin 2017 summarises such simulations as "readily yield[ing] codes with error minimization levels exceeding that of the SGC".
- *(c) What I infer:* see Inferences — in my block-preserving version, growth by similarity gives a real but small gain over random codes unless the growth is column-wise; even then a few % at most reach SGC-level on PR, and only if "similarity" is hydrophobicity-like. E022 decomposes where Massey-size numbers come from.

**Direct observations** (all E1; scripts and outputs in `notes/free_hour_2/`):
- Model space = E020's: the SGC's 20 synonymous blocks, stops fixed; a "grown" code is a permutation of the 20 amino acids over the blocks, so it is scored against the same random-permutation null (`gc_ms.pair_matrix`, Haig–Hurst MS; FH98 weights).
- Growth rule: pick a uniformly random edge from an assigned block P to an unassigned neighbour block Q; Q gets a still-free amino acid with probability ∝ exp(−|z(a) − z(parent)|/T), z = z-scored "similarity property". T=0 = always the most similar (ties random); T=∞ = uniform. No step looks at the score.
- Similarity properties: PR (same as score), Kyte–Doolittle (KD), Hopp–Woods (HW), molecular mass (MW, Biopython `protein_weights`).
- Sanity control (both variants): T=∞ reproduces the null — median null-percentile 0.50, fraction in null top 1e-3 = 0.001.
- **Variant A** (`gc_grow.py`, n = 6,000 codes per row, 1M-code null; one random founder, growth across any single-base adjacency):
  - PR-similarity, T=0: mean unweighted MS 7.97 (null mean 9.41; SGC 5.19), median null-percentile 0.16; fraction as good as or better than SGC: **0.0047 unweighted, 0.0000 FH-weighted** (0/6000); fraction in weighted null top 1e-3: 0.013.
  - KD / HW similarity: median percentile 0.22–0.38; FH-weighted fraction ≥ SGC 0–0.0002.
  - MW similarity: no gain (median percentile 0.53–0.55).
- **Variant B** (`gc_grow2.py`, n = 20,000; "2-1-3-like": one random founder in a random block of each second-position column, then growth only across first- or third-position changes so children keep the parent's second base):
  - PR-similarity T=0: unweighted fraction ≥ SGC **0.0335**, FH-weighted **0.0163**; median weighted null-percentile 0.030; fraction in weighted top 1e-3: 0.19. T=0.3: 0.0158 / 0.0057.
  - KD-similarity T=0: 0.0156 / 0.0050. HW T=0: 0.0076 / 0.0022. MW T=0: 0.0001 / 0.0000.
  - Best single grown code (FH-weighted PR MS): 1.78 (PR-sim T=0) vs SGC 2.63 — i.e. some grown codes beat the SGC by a lot.
- Binomial check: 0.0163 × 20,000 = 326 codes, SE ≈ 0.0009; 0.0047 × 6,000 = 28 codes, SE ≈ 0.0009. The A-vs-B difference is far outside noise.

**Retrieved information:**
- Massey 2015, Life 5:1301, PMC4500140 (OA; saved as `massey2015.txt`) [E2 text]: setup "consistent with the '213' mechanism ... initial assignment of V, A, D and G to the 2nd codon position nucleotide T, C, A and G, respectively, which reflects the SGC. Then the 1st codon position nucleotide acquires meaning, followed by the 3rd"; "If no amino acid was available according to the similarity criteria, then a random amino acid was added. 10,000 codes were generated for each similarity threshold"; "for some similarity thresholds over 25% of codes were better than the SGC" (Grantham), "over 18%" (EX). Against random codes the SGC is "better than 99.7%" (Grantham) and "better than 98.6%" (EX).
- Massey 2008, J Mol Evol 67:510 (doi 10.1007/s00239-008-9167-4), abstract only [E2 abstract]: "Under certain conditions, 22% ... equivalent or superior". Full text paywalled.
- Massey 2016, J Theor Biol 408:237 (doi 10.1016/j.jtbi.2016.08.022): abstract only (via search); ScienceDirect blocked curl and WebFetch timed out. [E3]
- Koonin 2017 (PMC5492144; `koonin2017.txt`) [E2 text]: "The evolutionary simulations with both the 2-1-3 model and the ambiguity reduction model readily yield codes with error minimization levels exceeding that of the SGC. In contrast, the coevolution model ... was substantially inferior".
- Di Giulio 2023, Biosystems 104838 (doi 10.1016/j.biosystems.2023.104838), abstract via Europe PMC (PMID 36657560) [E2 abstract]: "I criticize Massey's simulations (2008) ... which, containing elements of natural selection, would render his conclusions at least partly tautological"; "the level of optimization achieved by the genetic code is so high that it would imply, per se, an intervention of natural selection". Full text not retrieved, so I do not know which "elements" he means.

**Mathematical derivations:**
- None new; same quadratic-form MS as E020. Percentiles computed by `np.searchsorted` in sorted null samples (1M codes for A/B; 500k for E022 scripts).

**Logical deductions:**
- Because grown codes live in exactly the null's space and T=∞ reproduces the null, any shift in the grown-code distribution is caused by the similarity rule and the growth topology, not by a change of space or scoring.
- Massey's 99.7% / 98.6% baselines mean the SGC is in the top 0.3% / 1.4% of random codes under his metrics. Under FH-weighted PR it is in the top ~3e-6 (E020). "X% of grown codes beat the SGC" is therefore not comparable across metrics without stating how extreme the SGC is under each.

**Empirical findings:**
- (E1, high within this model) Similarity-driven growth without column structure (A) shifts codes toward robustness but almost never to SGC level under FH-weighted PR (0/6000 for PR-similarity).
- (E1, high within this model) Column-wise growth (B) is much more effective: up to 1.6% (FH-weighted) / 3.4% (unweighted) reach SGC level with PR-similarity; 0.2–0.5% with KD/HW; ~0 with mass.

**Inferences:**
- (moderate) "Non-selective growth can produce SGC-level robustness" is true in my model, but at rates of ~0.5–3% on the PR metric, not ~20–25%, unless additional SGC information is supplied (E022).
- (moderate) Most of the effect requires (i) columns fixed by second base before expansion and (ii) a similarity measure correlated with the scored property. Mass-based similarity gives nothing because mass is nearly uncorrelated with PR here.
- (low–moderate) Massey's process is not identical to mine (he builds codon assignments rather than permuting fixed SGC blocks, and uses a threshold with random fallback); my numbers test the idea, not a reproduction of his runs.

**Hypotheses:**
- H8.4: Massey-size fractions (~20%+) arise mainly from SGC-derived founders and from using the same matrix for similarity and for scoring. Test: factorial design founders {random, SGC} × similarity {= score, ≠ score} → done in E022.

**Theoretical explanations:**
- Unchanged from E020 (selection; coevolution; stereochemistry; emergent growth). This entry gives the emergent account a working mechanism with a quantified, modest yield in this space.

**Speculation:**
- None.

**Unknowns:**
- Massey 2008/2016 full methods (exact codon-assignment rules, threshold values, the EM scoring) → paywalled full texts.
- Which "elements of natural selection" Di Giulio 2023 identifies → full text.
- Whether my block-preserving restriction understates or overstates growth outcomes relative to free codon assignment → implement a codon-level grower (not done).
- FH98 weight derivation (carried over from E020) → still inaccessible; docslib copy has only the first pages.

**Contradictions:**
- Massey: "over 25%" of grown codes better than SGC vs mine: ≤3.4% (unweighted PR), ≤1.6% (FH-weighted PR), with random founders. Not resolved here; E022 shows the gap closes when SGC-derived founders and same-matrix similarity are added and when the metric is one where the SGC is less extreme.

**Sources:**
1. Massey 2015, Life 5:1301 — https://pmc.ncbi.nlm.nih.gov/articles/PMC4500140/ (`notes/free_hour_2/massey2015.txt`)
2. Massey 2008, J Mol Evol 67:510 — https://doi.org/10.1007/s00239-008-9167-4 (abstract only)
3. Massey 2016, J Theor Biol 408:237 — https://doi.org/10.1016/j.jtbi.2016.08.022 (abstract only)
4. Koonin 2017, "Frozen accident pushing 50", RNA Biol — https://pmc.ncbi.nlm.nih.gov/articles/PMC5492144/ (`koonin2017.txt`)
5. Di Giulio 2023, Biosystems 104838 — https://doi.org/10.1016/j.biosystems.2023.104838 ; abstract https://europepmc.org/article/MED/36657560
6. Biopython `Bio.Data.IUPACData.protein_weights` (installed biopython 1.88)

**Corrections to earlier entries:**
- None.

**Thread update:** T08 status → active · next step → see the T08 row.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (Di Giulio 2023 critique of Massey; Koonin 2017 summary) [x] next step set
