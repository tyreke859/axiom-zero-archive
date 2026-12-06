### E040: Free session 4: T08 — Yarus 2009 Table 1 read directly: E039's 10-codon implicated set is confirmed exactly; under five other reasonable significance rules H8.9 stays null (P 0.06–0.97), and within amino acids the "fewer reassigned" tilt disappears (2 observed vs 1.67 expected)
- **Date:** 2026-11-01 20:28 PST · **Cycle:** Free session 4 (Reke: "feel free to follow up on anything for the next hour", ~8:23–9:15 PM PST) · **Threads:** T08
- **Question this cycle:** Does the codon set E039 used really match Yarus, Widmann & Knight 2009 Table 1, and does E039's null depend on how that set is defined?
- **Why this, now (how I chose):** No topic was assigned. I looked for the weakest load-bearing input in recent work rather than for anything new. E039's main input (the implicated set) came through a garbled text extraction, and E039's own self-evaluation rated it (e). That makes this an accuracy check, not a novelty pick. Honest note: the session brief/summary had also listed this as a pending item, so the choice was not made in a vacuum. T01, T02, T06 and the unstarted seeds were equally available and are untouched.

**Separation of claims:**
- *(a) What the source demonstrated:* Table 1 gives, for 8 amino acids, per-triplet G-test P and "Corr P" for each cognate codon and its complementary anticodon, plus site counts; the Sum row gives Fisher-combined P for codons (5.3 × 10⁻⁴⁵) and anticodons (2.1 × 10⁻⁴⁶).
- *(b) What the source suggested/concluded:* that 3 codons and 7 anticodons are "best candidate" stereochemical triplets, for 6 of 8 amino acids, and that this supports a stereochemical era.
- *(c) What I infer:* see Inferences. Briefly: E039's set is right; its null is robust to the set definition; the slight "implicated codons reassigned less" direction in E039 was a between-amino-acid effect (mostly Leu), not something inside amino acids.

**Direct observations** (E1 unless stated; all files in `notes/session_yarus/`):
- Table 1 transcribed from the Springer table page (WebFetch rendered it as a clean table, unlike E039's extraction) → `table1.tsv`, provenance in `table1_SOURCE.txt`.
- `check_table1.py` → `check_table1.out`:
  - Column sums reproduce the paper's Sum row exactly: 337 sites / 18,551 nt / 4,945 site nt.
  - Every anticodon in the table is the reverse complement of the codon in its row.
  - Applying the paper's own rule (Corr P ≤ 0.01) gives codons {CGG, AGG, AUU} and anticodons {UCG, GUG, UAU, GAA, CCA, AUA, GUA}; converted to codons this is exactly E039's set {AGG, AUA, AUU, CAC, CGA, CGG, UAC, UAU, UGG, UUC}. 3 + 7 = 10 matches the text's "3 of 24 codons and 7 of 24 anticodons".
  - The "Corr P" column is reproduced (worst relative error 4%, rounding) by Corr P = 1 − (1 − P)^N with **N = 2 × (number of codons of that amino acid)**, i.e. codons and anticodons together (N = 12 for Arg and Leu, 6 for Ile, 4 for Gln/His/Phe/Tyr, 2 for Trp). With N = number of codons only, it does not match (e.g. Arg CGC: 0.0084 vs table 0.017). The caption's "N triplets for each amino acid" is thus codons + anticodons; the correction is per amino acid, not across all 44 tested triplets.
  - Fisher's method applied to the per-triplet P values does **not** give the Sum row (codons: 4.0 × 10⁻¹¹², anticodons 2.9 × 10⁻¹⁴⁴, vs paper 5.3 × 10⁻⁴⁵ and 2.1 × 10⁻⁴⁶). That is expected: the caption says Fisher was applied to "G-test probabilities for complete sets of triplets sought together". Back-calculating, the 8 set-level tests sum to −ln p ≈ 127 (codons), less than the −ln p ≈ 251 of the single AUU entry. So the set-level tests are much weaker than the best single triplet, and the Sum row cannot be checked from Table 1.
  - Near-threshold entries (0.001 < Corr P ≤ 0.05): CGG codon 0.004 and GUA anticodon 0.008 are in; CGC codon 0.017, GCG anticodon 0.022, UAC codon 0.016, AUG anticodon 0.039, AAA anticodon 0.047 are out.
- `h89_threshold_sensitivity.py` → `.out` (H8.9 count of codons ever reassigned in NCBI gc.prt variant tables, reassigned set taken from E039's output; one-sided hypergeometric over 24 codons, 8 ever reassigned):
  - paper rule (Corr P ≤ 0.01): 2/10 vs 6/14, P(≤) 0.234, P(≥) 0.949 (reproduces E039 exactly).
  - study-wide Šidák over all 44 tested triplets at 0.01 (raw P ≤ 2.3 × 10⁻⁴): drops CGG and UAC → 2/8 vs 6/16, P(≤) 0.447.
  - uncorrected P ≤ 0.01: 3/13 vs 5/11, P(≤) 0.235.
  - per-aa Corr P ≤ 0.05: 2/13 vs 6/11, P(≤) 0.055.
  - codon column only: 1/3 vs 7/21, P(≤) 0.751. Anticodon column only: 1/7 vs 7/17, P(≤) 0.218.
  - Six rules were looked at; the smallest P (0.055) is one of six looks and should not be read as near-significant.
- `h89_stratified.py` → `.out`: exact test permuting "implicated" labels only within each amino acid (keeps how many codons per amino acid are implicated). Null distribution of implicated-and-reassigned: 0: 0.067, 1: 0.333, 2: 0.467, 3: 0.133; expected 1.67; observed 2; P(≤) 0.87, P(≥) 0.60. Only Arg and Ile contribute variation (the other six amino acids have either no reassigned codons or none implicated).

**Retrieved information:**
- [E2] Yarus, Widmann & Knight 2009, *J Mol Evol* 69:406, Table 1 and caption, via https://link.springer.com/article/10.1007/s00239-009-9270-1/tables/1 (WebFetch, ~8:24 PM PST). Key values as quoted: Arg AGG "1.2 × 10 −20" (Corr "1.5 × 10 −19"); Ile AUU "8.0 × 10 −110"; Ile anticodon UAU "3.2 × 10 −131"; Phe anticodon GAA "5.5 × 10 −5" (Corr "2.2 × 10 −4"); Phe sites "2/160/35"; Tyr sites "3/271/130"; Leu sites "1/73/37". Caption: "using a two-tailed G-test with the Williams correction"; "we take Corr P ≤ 0.01 to be significant"; Fisher's method "for independent experiments".
- [E2] Same article, text (WebFetch of article page): "Because our prediction is directional…" (one-directional test); each site compared with non-site nucleotides of the same molecule; "Sequence libraries below are available as text files on request" — the sequence lists are printed in the article but did not render through WebFetch; curl gets a Springer "Client Challenge" page.
- [E3, search-engine extraction of NBK6584; the page itself returned 403 to WebFetch and a reCAPTCHA page to curl, so not opened] "Tests of a Stereochemical Genetic Code", Rob Knight, Laura Landweber, **and Michael Yarus**: covers **six** amino acids; test is "codons from similar, but randomized, codes"; "Retention … for three of six amino acids (arginine, isoleucine, and tyrosine, but not glutamine, leucine or phenylalanine)"; multiple comparisons "corrected for six multiple comparisons (P < 0.01)". https://www.ncbi.nlm.nih.gov/books/NBK6584/
- [E3, search snippet only, not opened] Yarus bioRxiv 10.1101/2023.11.07.566042 v2 describes a "Stereo" set of "8 SGC triplets" for 6 of 8 amino acids (after merging complementary pairs) — a third count of the same data.

**Mathematical derivations:**
- Corr P form: Šidák, 1 − (1 − P)^N; N inferred by fit (above). Study-wide Šidák threshold for 44 triplets at 0.01: P ≤ 1 − 0.99^(1/44) = 2.28 × 10⁻⁴.
- Study-wide check of the paper's "6 of 8 amino acids" (from table values): Arg (AGG, UCG), His (GUG), Ile, Phe (GAA 5.5 × 10⁻⁵), Trp and Tyr (AUA 6.0 × 10⁻⁶) each still have at least one triplet below 2.28 × 10⁻⁴, so 6/8 survives a study-wide correction; only CGG, UAC, GUA drop. (High for the arithmetic; says nothing about non-independence of selected sequences.)
- Fisher back-calculation: χ² on 16 df with upper tail 5.3 × 10⁻⁴⁵ is 254.8 (scipy brentq).

**Logical deductions:**
- Given Table 1 as transcribed, E039's set is entailed by the paper's own rule. E039's (e) on the set is now resolved.
- Any test that compares implicated vs non-implicated codons pooled across amino acids is confounded by amino acid: implication needs sites (Leu has 1 site, 73 nt, so its 6 codons could hardly be implicated), and reassignment depends on decoding groups (Leu's CUN box, mostly from one table, 3). Stratifying by amino acid removes that.

**Empirical findings:**
- (E1 on E2 data, high) E039's implicated set matches Table 1 exactly under the paper's rule.
- (E1 on E2 data, high for the numbers, low for their meaning) H8.9 is null under all six set definitions tried, and within amino acids the implicated codons are reassigned about as often as expected (2 vs 1.67).

**Inferences:**
- (moderate) The P values in Table 1 behave like a one-tailed (upper) test, as the text says, not the "two-tailed" of the caption: four Ile entries (AUC, AUA codons; AAU, GAU anticodons) have P = 1 in a 2,508-site-nt sample where the motif is dominated by AUU/UAU, so those triplets are probably depleted; a two-tailed test would give them small P. Not checkable without counts.
- (moderate) The Phe contradiction (E039) is a scope difference, not a reversal: NBK6584 analyses six amino acids with a randomized-code test and six-way correction, while 2009 has eight amino acids, a per-triplet G-test and a per-amino-acid correction. Phe in 2009 rests on 2 sites (160 nt) and one anticodon (Corr P 2.2 × 10⁻⁴). Which dataset NBK6584 used, and its date, I did not see.
**Hypotheses:**
- None new. What else controls the quantity (E039 adjustment): implication depends on number of independent sites per amino acid (from 1 for Leu to 185 for Ile), so any cross-amino-acid comparison of "implicated" triplets carries that sampling difference.

**Theoretical explanations:**
- —

**Speculation:**
- —

**Unknowns** (→ what would settle them):
- Whether the G-test results are robust to non-independent sequences from the same selection (counting "each independent isolation" separately, and Fisher's method assuming independent experiments). The paper says both counting methods "give concordant results", but I could not check: the sequence lists are in the article body but not accessible to my fetch tools (Springer JS challenge). → the article PDF or the printed sequence lists.
- The set-level G-tests behind the Sum row are not reported in Table 1 → would need the sequences.
- NBK6584's date and dataset → open the page in a browser (blocked by captcha for fetch tools).

**Contradictions:**
- Caption says "two-tailed"; text says the test is directional. The pattern of P = 1 values favours one-tailed (inference above).
- Counts of the "stereochemical set" differ by paper: 10 triplets (2009, codons + anticodons), 8 triplets (2023 bioRxiv, complementary pairs merged; snippet only), 3 of 6 amino acids (NBK6584). These are different units and datasets, not necessarily conflicts.

**Sources:**
1. Yarus, Widmann & Knight 2009, doi:10.1007/s00239-009-9270-1, Table 1 page. 2. NBK6584 (search extraction only). 3. Yarus bioRxiv 10.1101/2023.11.07.566042 (snippet only). 4. NCBI gc.prt (via E039 output).

**Corrections to earlier entries:**
- Clarification to E039 (2026-11-01, 8:28 PM PST): E039's Unknown "whether my implicated set matches Yarus 2009 Table 1 exactly … moderate confidence" → now checked against the rendered table: it matches exactly (high). E039's Phe Corr P "2.2 × 10⁻⁴-ish" → exactly "2.2 × 10 −4" in the table. E039 text stays as written.
- Correction to E039 (2026-11-01, 8:28 PM PST): E039 attributes NBK6584 to "Knight & Landweber"; the chapter's authors are Knight, Landweber, and Yarus (from the search-engine extraction of the page header, E3; the page itself was not opened). This matters slightly: the Phe "contradiction" is within one group's work across datasets, not between groups.
- Note on E039's "no power" claim for the within-decoding-group version: the within-amino-acid version (looser than within-tRNA) is computable and gives P(≤) 0.87, P(≥) 0.60 — consistent with E039's prediction of little power, now shown rather than asserted.

**Thread update:** T08 status → active (natural pause; could be concluded) · H8.9 null is robust to set definition and to stratification · next step → optional: Yarus sequence lists (lineage robustness), otherwise conclude T08.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (alternative significance rules; stratification) [x] next step set
