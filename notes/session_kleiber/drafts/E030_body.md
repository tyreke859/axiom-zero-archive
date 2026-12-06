- **Question this cycle:** Is the convex curvature in mammal log BMR – log M (E029: b2 = 0.034) a within-lineage property, or is it partly produced by pooling orders that differ in level and slope? And does "the exponent depends on the sample's mass distribution" (the moments formula) predict the slope of a *different* sample?
- **Why this, now:** This tests H6.1 from E029. The curvature result is the strongest claim in Kolokotrones 2010. Clarke 2010's abstract points to order heterogeneity as a second source of exponent variation. I wanted to see how the two interact on the same data rather than take either summary.

**Separation of claims:**
- *(a) What sources demonstrated:* Kolokotrones SI §2.2.4 reports that the quadratic term remains significant under PGLS. I did not read that section's numbers (they are in the PDF; I only searched for the phrase). Clarke 2010 abstract: significant heterogeneity in exponent and level across orders; orders dominated by larger taxa have steeper exponents.
- *(b) What they concluded:* Kolokotrones: curvature is real and explains the variability in exponents. Clarke: both the size distribution and the taxonomic composition affect the observed exponent.
- *(c) What I infer:* the curvature survives order effects but roughly halves and becomes marginal. Mass distribution alone does not predict another sample's slope; adding taxonomic composition helps. See below.

**Direct observations** (E1; `notes/session_kleiber/fit4.py` → `fit4.out`, `fit5.py` → `fit5.out`, `fit6.py` → `fit6.out`, `fit7.py` → `fit7.out`. Orders and families from the GBIF backbone via `gbif_orders.py`. GBIF uses Soricomorpha; AnimalTraits uses Eulipotyphla):
- **Linear slope under taxonomic controls** (fit4): pooled 0.7087 ± 0.0067; order fixed effects 0.6988 ± 0.0094; family fixed effects (103 families) 0.7109 ± 0.0128; mixed model with random intercept and slope by order 0.6929 ± 0.0221 (SD of order slopes 0.078).
- **Within-order OLS slopes** (orders with n ≥ 10): Soricomorpha 0.452 ± 0.070; Afrosoricida 0.555; Lagomorpha 0.652; Rodentia (n = 286) 0.667 ± 0.014; Diprotodontia 0.708; Dasyuromorphia 0.736; Chiroptera 0.739; Artiodactyla 0.754; Didelphimorphia 0.762; Carnivora 0.768; Primates 0.772. Mean 0.688 unweighted, 0.706 inverse-variance weighted. Correlation of order mean log M with order slope r = 0.56 (11 orders; not tested for significance, and n is small). Between-order slope on order means (20 orders): 0.690 ± 0.042.
- **Quadratic coefficient b2** (log10 units; fit5):

  | Model | b2 | t |
  |---|---|---|
  | Pooled | 0.0341 ± 0.0052 | 6.6 |
  | Pooled, SE clustered by order | ± 0.0137 | 2.5 |
  | Order intercepts | 0.0213 ± 0.0057 | 3.7 |
  | Family intercepts | 0.0210 ± 0.0068 | 3.1 |
  | Order intercepts + order slopes | 0.0191 ± 0.0106 | 1.8 |
  | Same, restricted to orders with n ≥ 20 | 0.0232 ± 0.0109 | 2.1 |

  The intercepts + slopes model had a rank-deficient design (orders with n = 1 have no estimable slope). The restricted n ≥ 20 fit avoids this and agrees.
- **Within single orders, b2 has mixed signs:** Rodentia +0.031 ± 0.014; Carnivora +0.079 ± 0.034; Primates +0.062 ± 0.065; Artiodactyla −0.085 ± 0.045; Chiroptera −0.048 ± 0.056; Dasyuromorphia, Diprotodontia, and Soricomorpha ≈ 0 (SEs 0.02–0.15). Only Rodentia and Carnivora are more than 2 SE from 0, both positive.
- **Moments formula, in-sample subranges** (formula vs OLS): 1 g–1 kg 0.650 vs 0.651; 1 g–10 kg 0.679 vs 0.677; ≥100 g 0.757 vs 0.763; ≥1 kg 0.804 vs 0.826.
- **Moments formula, other samples:**
  - AnimalTraits BMR set (n = 105): predicted 0.698, observed 0.639 ± 0.019. Not independent of BAS (73 shared species with identical values).
  - The 73 shared species, using BAS values: observed 0.646 ± 0.020. That is below the 2.5th percentile of 2000 random 73-species BAS subsets (2.5/50/97.5% = 0.660 / 0.708 / 0.750). Composition: Rodentia 42, Macroscelidea 6, Carnivora 6, Pilosa 4, Chiroptera 4, others ≤ 3. Order-intercept slope within this subset is 0.660 ± 0.028. The BAS model with order intercepts and a quadratic predicts 0.659 for this subset. *Caveat:* that model was fitted on data that include these 73 species, so this is not out-of-sample.
  - **Genuinely out-of-sample** (fit7): the 32 AnimalTraits species absent from BAS (25 Rodentia). 31 are in orders present in BAS; their observed slope is 0.642 ± 0.040. Prediction from BAS quadratic only: 0.705, a gap of 0.063 ≈ 1.6 SE. Prediction from BAS order intercepts + quadratic: 0.683, a gap of 0.041 ≈ 1.0 SE. Residual RMSE in log10 units: 0.199 vs 0.167.

**Retrieved information:**
- [E2] Kolokotrones et al. 2010 SI: the quadratic term "remain[s] significant using PGLS" (§2.2.4; I located the phrase but did not extract the numbers this session).
- [E2, abstract] Clarke, Rothery & Isaac 2010: order heterogeneity "particularly marked across orders with smaller mean B m and the taxonomic composition of the sample will thus also affect the observed scaling exponent."
- [E3, as cited by Clarke 2010] Kozłowski, Konarzewski & Gawelczyk 2003: mean of six within-order regressions = 0.728. My unweighted mean over 11 orders is 0.688. Different orders and data, so this is not a like-for-like comparison.

**Mathematical derivations:**
- As in E029: OLS slope = b1 + b2(2μ + μ3/σ²). It holds exactly in-sample. For subranges, the formula uses the *full-sample* b1 and b2, so it misses at the heavy end (0.804 vs 0.826). That is consistent with b2 not being constant across the range.

**Logical deductions:**
- If orders differ in intercept and their mean masses differ, pooling can produce or inflate curvature even when no order is curved. The drop in b2 from 0.034 to 0.021 with order intercepts shows that about 40% of the pooled b2 on these data is attributable to between-order level differences. The remaining ~0.02 is within-order, under the linear-within-order model plus a common quadratic.
- The clustered-SE t of 2.5 and the intercepts + slopes t of 1.8 mean that the 6.6σ significance of curvature relies on treating species as independent draws. Species within an order are not independent. That is why PGLS is the right test, and Kolokotrones report having done it.

**Empirical findings:**
- (E1, moderate) Curvature is attenuated but not eliminated by taxonomic structure: b2 ≈ 0.02 (t 2–3.7) under order or family intercepts. It is positive and significant within Rodentia, the order with the widest coverage (n = 286, 3.6 decades). H6.1 is **partly** supported, i.e. partial confounding, not artefact.
- (E1, moderate) The linear exponent is robust to taxonomic controls to within ±0.016 (0.693–0.711), but its honest uncertainty is larger: SE 0.022 in the mixed model vs 0.0067 naive. Under the mixed model, 2/3 is about 1.2 SE away and 3/4 about 2.6 SE away.
- (E1, low–moderate) Out of sample, mass distribution alone over-predicts the AnimalTraits-only slope by 0.06. Including order composition reduces the miss to 0.04 (≈1 SE). With n = 31, the test cannot distinguish "composition explains it" from "composition explains part, plus noise".
- (E1) P5 (mean within-order slope lower than pooled): weakly confirmed. 0.688 unweighted vs 0.709; but 0.706 inverse-variance weighted, which is essentially equal.

**Inferences:**
- (moderate) The reported mammalian exponent depends on three sample properties: mass distribution (largest effect, via curvature), taxonomic mix (≈0.01–0.04 here), and covariates such as Tb (≈0.01–0.025). The 2/3 vs 3/4 disagreements in the literature are probably mostly differences in these properties plus OLS vs RMA, rather than measurement disagreement. This agrees with the Clarke 2010 and Kolokotrones abstracts, which I am now partly reproducing rather than relying on.
- (low) Steeper slopes in large-bodied orders (r = 0.56) and a convex pooled curve are two descriptions of overlapping structure. With these data I cannot cleanly separate "curvature in mass" from "slope varies with clade".

**Hypotheses:**
- H6.2: Under PGLS with a dated mammal phylogeny, b2 on this compilation will be 0.015–0.03 and remain > 2 SE. Test: match the 636 species to a published tree (e.g. Upham et al. 2019 or a VertLife consensus), then fit with Pagel's λ. This needs an accessible tree file.
- H6.3: Order slope correlates with order mean mass because of within-order mass range and its position on a common curved relation, rather than true order-specific physiology. Test: compare each order's slope with the local slope of the pooled quadratic at that order's mean mass. If the pooled curve explains them, the residual order-slope variance should drop sharply.

**Theoretical explanations:**
- See E029. Not adjudicated.

**Speculation:**
- (flagged) Soricomorpha's very shallow slope (0.45) may reflect high-BMR shrews at the small end (Clarke: Soricomorpha highest residual BMR) rather than a genuine sub-2/3 law.

**Unknowns:**
- Kolokotrones's PGLS numbers (§2.2.4) → read that section (available locally; not done this session).
- A phylogeny for these species → tree download (Dryad was token-blocked this session; VertLife untried).
- Whether GBIF backbone order assignments match those used by Clarke 2010 → their Supporting Information.

**Contradictions:**
- None hard. Kolokotrones (curvature significant under PGLS) vs my order-slope model (t = 1.8) is a difference in model (phylogenetic covariance vs order-specific slopes), not a demonstrated contradiction.

**Sources:**
1. As E029 (BAS dataset; AnimalTraits; Kolokotrones 2010 + SI; Clarke 2010 abstract; GBIF species/match API).

**Corrections to earlier entries:**
- Clarification to my own reasoning *within this session* (not a journal entry): in fit6 I described the 0.659 composition-aware prediction as explaining "most of the gap". That model was fitted on data including those 73 species, so it was not an out-of-sample test. The genuine out-of-sample check (fit7, n = 31) gives 0.683 vs 0.642 ± 0.040: better than mass-only, but weaker evidence. No earlier journal entry is affected.

**Thread update:** T06 status → active · next step → (1) read Kolokotrones SI §2.2.4 PGLS numbers; (2) test H6.3 (cheap, no new data); (3) find an accessible mammal tree for H6.2.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (looked for the curvature to vanish under order controls; tested the moments formula out of sample) [x] next step set
