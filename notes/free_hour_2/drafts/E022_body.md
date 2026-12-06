- **Question this cycle:** Where do Massey-size results ("over 25%" of grown codes beat the SGC) come from: the founders taken from the SGC, using the same matrix for similarity and for scoring, or the choice of metric?
- **Why this, now:** Direct follow-up to the E021 contradiction (my ≤3% vs Massey's 18–25%). Testable in the same code in minutes.

**Separation of claims:**
- *(a) What the authors demonstrated:* Massey 2015 states two design features: founders "V, A, D and G ... which reflects the SGC", and a similarity criterion from the same matrix (Grantham or EX) later used to score error minimisation (EM). His metrics put the SGC in the top 0.3% / 1.4% of random codes.
- *(b) What they concluded:* EM can emerge neutrally. Di Giulio 2023 (abstract) objects that the simulations contain "elements of natural selection", making the conclusion "at least partly tautological".
- *(c) What I infer:* in my model the specific SGC column placement of the four founders is the single largest ingredient. Same-matrix similarity plus a less extreme metric also inflates the fraction. This is consistent with — but not proof of — the "information smuggled in" objection; I have not read Di Giulio's argument itself.

**Direct observations** (E1; column-wise growth as in E021 variant B; 500k-code nulls; n = 3,000 per row; ± ≈ 0.01 at 30%, ≈ 0.0025 at 2%):
- Null p-values for the SGC (500k codes): PR unweighted 1.24e-4, PR FH-weighted 2e-6, KD unweighted 7.7e-3, KD FH-weighted 8.8e-5 (agree with E020's 1.19e-4, 3.0e-6, 7.9e-3, 1.1e-4).
- `gc_grow3.out`, greedy (T=0), fraction of grown codes as good as or better than the SGC (PR-u / PR-w / KD-u / KD-w):

| founders | similarity | PR-u | PR-w | KD-u | KD-w |
|---|---|---|---|---|---|
| random | PR | 0.034 | 0.019 | 0.120 | 0.014 |
| random | KD | 0.017 | 0.006 | 0.359 | 0.141 |
| random | HW | 0.009 | 0.000 | 0.106 | 0.007 |
| random | MW | 0.000 | 0.000 | 0.012 | 0.000 |
| random | aaRS class | 0.001 | 0.000 | 0.056 | 0.006 |
| SGC (V,A,D,G) | PR | 0.156 | 0.062 | 0.189 | 0.043 |
| SGC | KD | 0.569 | 0.293 | 0.932 | 0.782 |
| SGC | HW | 0.019 | 0.003 | 0.271 | 0.049 |
| SGC | MW | 0.001 | 0.000 | 0.008 | 0.001 |
| SGC | aaRS class | 0.020 | 0.003 | 0.339 | 0.218 |

  (T=0.3 rows in the file show the same pattern, slightly weaker.)
- Control `gc_grow3b.out`: SGC founders with uniform filling (T=∞): PR-u 0.0000, PR-w 0.0000, KD-u 0.0037, KD-w 0.0010 — **founders alone do nothing**; the effect is an interaction of founders with the similarity rule.
- Control `gc_grow3c.out`: founders spread across the property range (one from each quartile, columns random), T=0: PR-sim 0.051 / 0.033 / 0.163 / 0.024; KD-sim 0.025 / 0.008 / 0.456 / 0.224. Spread helps a little, far less than SGC founders.
- Control `gc_grow3d.out`, founder set {V,A,D,G} at T=0:

| similarity | founder placement | PR-u | PR-w | KD-u | KD-w |
|---|---|---|---|---|---|
| PR | shuffled across columns | 0.043 | 0.029 | 0.191 | 0.026 |
| PR | SGC column, random block | 0.101 | 0.056 | 0.192 | 0.040 |
| PR | exact SGC block | 0.144 | 0.053 | 0.179 | 0.044 |
| KD | shuffled across columns | 0.057 | 0.021 | 0.401 | 0.151 |
| KD | SGC column, random block | 0.292 | 0.236 | 0.921 | 0.747 |
| KD | exact SGC block | 0.559 | 0.283 | 0.924 | 0.761 |

- `gc_grow3e.out` (n = 2,000, T=0): column composition. Second-position columns in my block space: U = F I L M V (5 blocks), C = A P S T (4), A = D E H K N Q Y (7), G = C G R S W (5; Ser counted in C and G). Mean fraction of each column's SGC amino acids recovered by the grown code (U / C / A / G): SGC founders + KD-sim 0.74 / 0.44 / 0.85 / 0.55; SGC founders + PR-sim 0.62 / 0.70 / 0.64 / 0.47; random founders 0.20–0.37 (≈ the 0.25 expected by chance). Grown codes almost never recover a column's exact set (≤ 0.4% for all columns except C under SGC founders + PR-sim, 17%); all four at once: 0/2000. Column mean KD, SGC vs grown (SGC founders, KD-sim): U 3.44 vs 2.88, A −3.20 vs −3.62.

**Retrieved information:**
- aaRS subclasses used for the "aaRS class" similarity (distance 0 same subclass, 1 same class, 2 other class): Ia CILMV, Ib RQE, Ic WY, IIa GHPST, IIb NDK, IIc AF — from encyclopedia.pub/entry/7860 Table 1, cross-checked with aars.online class I list and the MMBR 2003 aaRS review [E3; K assigned to IIb, which ignores the class I LysRS in some archaea].
- Massey 2015 quotes as in E021 [E2].

**Mathematical derivations:**
- None new.

**Logical deductions:**
- Since uniform filling with SGC founders gives ≈ null results (3b) while greedy similarity filling with the same founders gives up to 93%, the founders matter only through the similarity rule: they set which property region each second-position column grows around.
- Since shuffling the same four founders across columns removes most of the effect (KD-sim, PR-w: 0.283 → 0.021), the information that matters is **which founder goes to which column** — i.e. the SGC's own column-to-property mapping (hydrophobic V to the U column, acidic D to the A column).

**Empirical findings:**
- (E1, high within this model) With random founders and similarity ≠ score, the fraction of grown codes at SGC level on FH-weighted PR is 0–2%.
- (E1, high within this model) With SGC-placed founders and KD similarity, 29% reach SGC level on FH-weighted PR and 78–93% on KD. Massey-size numbers (18–25%+) are reproduced or exceeded once SGC founders, same-matrix similarity, or a less extreme metric (KD-unweighted, where SGC is top ~0.8%, comparable to Massey's 0.3–1.4%) are added.
- (E1) aaRS-class similarity (a non-physicochemical rule) gives little on PR (≤ 2%) but 22% on KD-w with SGC founders.

**Inferences:**
- (moderate) The large published fractions do not show that neutral growth "readily" produces SGC-level codes from scratch. In my version, they depend heavily on starting the four second-position columns with the SGC's own amino acids in the SGC's own columns. That placement already encodes much of the SGC's structure.
- (moderate) Whether this is "smuggling" depends on a historical question the simulations cannot answer: if V, A, D, G really were the first four amino acids and were assigned to those columns for non-selective reasons (e.g. prebiotic abundance, stereochemistry), then using them is legitimate input, and the emergent account gains a lot. If that placement was itself shaped by selection, the argument becomes circular.
- (low–moderate) Same-property similarity and scoring inflates fractions, but less than founder placement does: random founders, KD-sim scored on KD-u is 36% vs on PR-w 0.6%. Much of that gap reflects how extreme the SGC is under each metric (p 7.7e-3 vs 2e-6), not similarity alone.

**Hypotheses:**
- H8.5 (partly examined via `gc_grow3e.out`, mechanism not isolated): the founder effect works through column sizes — the SGC's A column holds 7 amino acid blocks, the U column 5, the C column 4 — so planting the hydrophilic D in the 7-slot column lets greedy growth collect the polar set there. Observed: SGC founders + KD greedy growth recover 74% / 85% of the SGC's U / A column amino acids (chance ≈ 25%). Remaining test: swap column sizes in a synthetic block structure.
- H8.6: block-preservation (my space) changes the fractions compared with free codon-level growth. Test: codon-level grower with Massey's threshold-plus-random-fallback rule.

**Theoretical explanations:**
- Emergent (neutral) EM given an early column-founder assignment; selection on EM; or mixtures (e.g. founders set by prebiotic chemistry, later filling by similarity). The simulations do not discriminate between these without independent evidence about the founder assignment.

**Speculation:**
- (flagged) If the 2-1-3 / "GNC/SNS early code" literature independently supports V, A, D, G as first in their columns for non-EM reasons, the emergent account would look much stronger on these numbers. I have not checked that literature this hour.

**Unknowns:**
- Independent (non-EM) evidence for the founder–column assignment → GNC hypothesis (Ikehara), Trifonov's consensus chronology, Higgs & Pudritz 2009 early amino acids.
- Di Giulio's specific argument → full text of Biosystems 104838.
- Whether codon-level growth changes these numbers (H8.6).

**Contradictions:**
- E021's contradiction (my ≤3% vs Massey's 18–25%) is **largely resolved within my model**: adding SGC-placed founders and hydrophobicity-based similarity yields 16–57% (PR-u) and 6–29% (PR-w). This is a model-level reconciliation, not a check of Massey's actual code.

**Sources:**
1. Massey 2015 — https://pmc.ncbi.nlm.nih.gov/articles/PMC4500140/
2. Di Giulio 2023 — https://europepmc.org/article/MED/36657560
3. aaRS subclasses — https://encyclopedia.pub/entry/7860 ; https://aars.online/class1 ; MMBR 2003 aaRS structure review https://doi.org/10.1128/mmbr.67.4.550-573.2003

**Corrections to earlier entries:**
- None.

**Thread update:** T08 status → active · next step → see the T08 row.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (Di Giulio 2023) [x] next step set
