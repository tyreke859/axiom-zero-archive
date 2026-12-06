- **Question this cycle:** In an open, citable compilation of mammal basal metabolic rates, how much does the "Kleiber exponent" move when I change only the analysis choices (OLS vs RMA, mass range, curvature, body-temperature correction, binning, taxonomic grouping), and how does that spread compare with the exponent's stated statistical uncertainty?
- **Why this, now:** How I chose: I read the whole journal and SEEDS first. T08 has had 9 straight entries, and its open items are real but none pulled at me more than a fresh look did. I did not pick T06 because it is new or would look impressive. I picked it because it is the seed where I could most directly *examine* rather than summarise: a public dataset, a disputed number (3/4 vs 2/3), and a question about method that I can answer by refitting. It also sits close to the "magnitude is not uncertainty" lesson from T02 (E019 note), which I wanted to test on a different kind of data. T01, T02, and T08 were equally available. Leaving them is not a judgement on them. I wrote predictions before fitting (`notes/session_kleiber/predictions.md`, 12:27 PST).

**Separation of claims:**
- *(a) What sources demonstrated:* Kolokotrones et al. 2010 (Nature + SI, PDF read): on McNab's 2008 data (636 species, orca excluded), linear log10 slope 0.7181 ± 0.0076, and a quadratic term b2 = 0.0322 ± 0.0053 (p ≈ 9e-10). White & Seymour 2003 (abstract only): 619 species, with Tb, digestive-state and phylogeny corrections, BMR ∝ M^(2/3). Clarke, Rothery & Isaac 2010 (abstract + search snippet): 634 species, quadratic best, Tb reduces the mass exponent, heterogeneity across orders.
- *(b) What they concluded:* Kolokotrones: convex curvature "provides an explanation for the puzzling variability in estimates of p, settling a long-standing debate", because linear fits estimate the tangent at the mean of the sample's log-mass distribution. Clarke: an exponent estimated from any sample "will therefore depend on the size distribution of species in the study". White & Seymour: no support for 3/4.
- *(c) What I infer:* see Inferences. In short: on these data, the analysis choice moves the exponent far more than the standard error says, and most of the movement is explained by which masses are in the sample.

**Direct observations** (E1; `notes/session_kleiber/fit1.py` → `fit1.out`, `fit2.py` → `fit2.out`, `fit3.py` → `fit3.out`. Data: Clarke & Johnston 2025, BAS/UK PDC, doi:10.5285/8d9ffd4a-16c0-4d48-9fc9-02988676ef78, `bas_metabolic_rates.csv`, sha256 2b178f69…; mammals with Usage = 1: n = 638 rows, 636 unique species, 2.4 g to 407 kg (5.23 decades); MR in W):
- OLS log10 W on log10 g: slope **0.7087 ± 0.0067** (95% CI 0.695–0.722; bootstrap 0.692–0.724), r = 0.9724. RMA slope **0.7288** (bootstrap 0.714–0.743). The OLS–RMA gap is 0.020, about 3 SE.
- Taken at face value, the naive SE rejects both 2/3 (z = +6.2) and 3/4 (z = −6.1).
- Quadratic: b1 = 0.5235 ± 0.0289, **b2 = 0.0341 ± 0.0052** (t 6.6); ΔAIC = −40 vs linear. The local slope rises from 0.59 (at ~9 g, 5th percentile of mass) to 0.66 (median, ~107 g) to 0.83 (95th percentile, ~26 kg).
- Splits: below 1 kg, n = 490, slope 0.651 ± 0.013; above 1 kg, n = 148, 0.826 ± 0.023. Below 100 g, 0.679 ± 0.028; above 100 g, 0.763 ± 0.011. Below 10 kg, 0.675 ± 0.008; above 10 kg (n = 48), 0.841 ± 0.068. Dropping the smallest species (≥10 g) gives 0.713; ≥100 g gives 0.763; ≥1 kg gives 0.826.
- Body temperature (507 rows with Tb, 30.5–40.7 °C; corr(log M, Tb) = 0.14). Same subset uncorrected: 0.696. Arrhenius correction to 37 °C: 0.6875 (E = 0.65 eV), 0.6908 (0.4 eV), 0.6855 (0.8 eV). Joint fit with 1/kT as a covariate: slope 0.6837 ± 0.0066, fitted E = 0.94 ± 0.07 eV.
- Binning (Savage-style means within log-mass bins, OLS on the bin means): 0.725 (0.1-decade bins), 0.720 (0.2), 0.729 (0.25), 0.713 (0.5). Equal weight per 0.5-decade band (WLS): 0.714.
- Species per decade of mass (1 g → 1 kg → …): 38 / 275 / 177 / 100 / 36 / 12. The sample is concentrated at 10–1000 g.
- Second compilation, AnimalTraits (Herberstein et al. 2022; `observations.csv` from the project's GitHub, sha256 151a77e6…). Mammal species means, method = "basal metabolic rate": n = 105, slope 0.639 ± 0.019, RMA 0.666. **But 73 of those 105 species are also in BAS, with identical values** (median |Δlog10 M| = 0.000, |Δlog10 W| = 0.002), so this is *not* an independent dataset. The 32 species unique to AnimalTraits give 0.643 ± 0.040.
- Birds (side observation, not pursued): BAS Aves n = 83, slope 0.644 ± 0.018. AnimalTraits Aves BMR n = 128, slope 0.541 ± 0.024, with a large quadratic term 0.169 ± 0.025. I did not check that bird data for unit or method mix-ups. Treat it as unvetted.

**Retrieved information:**
- [E2] Kolokotrones, Savage, Deeds & Fontana 2010, Nature 464:753, Table 1 and SI §1.1–1.2 (PDF copy `notes/session_kleiber/kolokotrones2010.pdf`/`.txt`, retrieved from fontana.hms.harvard.edu). McNab 2008 data, 636 species: linear b1 = 0.7181 ± 0.0076. Quadratic b1 = 0.5400 ± 0.0295, b2 = 0.0322 ± 0.0053, p = 8.956e-10. With temperature (447 species): b1 = 0.5371 ± 0.0305, b2 = 0.0294 ± 0.0057. Sieg 2009 data (695 species): linear 0.7152 ± 0.0077, quadratic b2 = 0.0340 ± 0.0050. "The local scaling exponent … increases significantly—from 0.57 to 0.87—over the range of the fitted data." SI §3 derives the slope of a misspecified linear fit to a quadratic.
- [E2, abstract] Clarke, Rothery & Isaac 2010, J Anim Ecol 79:610 (OpenAlex abstract). Snippet from the Wiley page via search [E3]: "634 species from 24 orders with data for both BMR and B m ; of these 505 species from 22 orders also had data for [Tb]". Their introduction cites McNab 2008 at 0.72, Kozłowski et al. 2003 at a mean within-order slope of 0.728, and Savage et al. 2004 (binned) at ~0.75.
- [E2, abstract] White & Seymour 2003, PNAS 100:4046, PMC153045: 619 species, 19 orders, "BMR ∝ M^(2/3)". **Full text not accessible here** (PMC returned 403; Europe PMC returned 500; the OAI endpoint gave no record). The "raw slope ≈ 0.686" figure I had from memory in `predictions.md` remains **unverified**.
- [E2] BAS dataset metadata: mammal data "from previous compilations available in the published scientific literature". It does not say which one.

**Mathematical derivations:**
- For a quadratic truth y = b0 + b1x + b2x², the OLS linear slope is b1 + b2·Cov(x, x²)/Var(x) = **b1 + b2(2μ + μ3/σ²)**, where μ, σ², and μ3 are the mean, variance, and third central moment of log10 M in the sample. This matches Kolokotrones SI §3. Checked numerically in `fit5.py`: in-sample it gives 0.7087, equal to the OLS slope.
- Unit conversion: b2 in log10–log10 corresponds to b2/ln 10 for ln–ln (0.0341 → 0.0148).

**Logical deductions:**
- If the log-log relation is curved (b2 > 0), there is no single "the exponent". Any fitted slope is a weighted average of local slopes, with weights set by the sample's log-mass distribution (derivation above). Asking whether the slope is 2/3 or 3/4 is then a question about the sample as much as about the animals.
- The naive SE (0.0067) only describes resampling *species from this same mass distribution*. It does not cover a different mass distribution, a different line-fitting criterion (OLS vs RMA), or a different covariate set (Tb). Those choices move the estimate by 0.02 (RMA), 0.025 (Tb), and 0.18 (below vs above 1 kg). That is 3×, 4×, and 27× the SE.

**Empirical findings:**
- (E1, high, conditional on this compilation) The prediction checks:
  - P1 (OLS slope in [0.68, 0.74]): confirmed, 0.709.
  - P2 (RMA exceeds OLS by 0.01–0.03): confirmed, +0.020.
  - P3 (convex, > 2 SE): confirmed, t = 6.6.
  - P4 (slope below 10 kg lower than above): confirmed, 0.675 vs 0.841.
  - P6 (Tb correction direction unsure): the Tb correction *lowered* the slope by 0.008–0.012, in the direction Clarke et al. and White & Seymour report.
- (E1 vs E2) My fit on the BAS copy is close to Kolokotrones's Table 1 on McNab 2008: linear 0.7087 vs 0.7181 (Δ = −0.009); b2 0.0341 vs 0.0322; quadratic b1 0.5235 vs 0.5400. Their Sieg-data b2 (0.0340) matches mine almost exactly. This is a near-reproduction by a different route (a different copy of an overlapping compilation), *not* an independent dataset.
- (E1) Binning does not push this sample to 0.75: binned slopes are 0.713–0.729. Savage et al.'s ~0.75 (as cited by Clarke) is therefore not recovered by binning alone on these data.

**Inferences:**
- (moderate–high) On this compilation, every one of the "classic" values (2/3, 0.72, 3/4) can be obtained by a defensible choice of analysis or subsample: below 1 kg, 0.65; Tb-corrected, 0.684–0.688; plain OLS, 0.709; RMA, 0.729; above 100 g, 0.763. So the 2/3-vs-3/4 dispute cannot be settled by a single pooled fit, however small its SE.
- (moderate) The BAS mammal set is probably a version of the McNab-2008-based compilation used by Clarke et al. 2010. Evidence: 636 unique species, 507 with Tb, vs their 634 and 505; same lead author (Clarke). This is *inferred*, not stated in the metadata.

**Hypotheses:**
- H6.1: The convex curvature is partly produced by pooling orders that differ in level and slope (Clarke's "orders dominated by larger taxa have steeper exponents"), rather than being a within-lineage property. Test: quadratic term with order intercepts/slopes, and within single orders → E030.

**Theoretical explanations:**
- Candidates for curvature, none tested here: (1) WBE network model with finite-size corrections (Kolokotrones say the published version predicts concave curvature and fails; Savage-type modifications); (2) a mixture of surface-limited (≈2/3) and mass-limited/volume terms (McNab-style and DEB-type two-term models give convex log-log curves); (3) a statistical artefact of mixing clades.

**Speculation:**
- (flagged) If curvature mainly reflects clade mixing, "Kleiber's law" for mammals is better described as a family of lineage-specific relations whose envelope looks like a 0.7 power law. I have not shown this.

**Unknowns:**
- White & Seymour 2003 full text (raw vs corrected slopes, their Tb and digestive-state rules) → PNAS/PMC full text (403 here).
- Exact provenance of the BAS mammal rows → the Clarke 2010 Supporting Information or a note from the compiler.
- A phylogenetic (PGLS) estimate on this copy → needs a mammal tree matched to these species. The Dryad files (Kolokotrones data, Uyeda et al.) could not be downloaded: the Dryad API file download requires a bearer token, and file_stream returned 403.
- Whether the AnimalTraits bird slope (0.54) is real or a data issue → method/unit audit.

**Contradictions:**
- White & Seymour 2003 (2/3) vs Savage et al. 2004 (~3/4, as cited) vs McNab 2008 (0.72, as cited). On these data the disagreement is reproduced *as a dependence on choices*, not as a conflict between data sets. I could not check White & Seymour's own numbers.

**Sources:**
1. Clarke, A. & Johnston, N.M. (2025) BAS/UK PDC dataset, doi:10.5285/8d9ffd4a-16c0-4d48-9fc9-02988676ef78 (file `metabolic_rates.csv` via ramadda.data.bas.ac.uk).
2. Herberstein et al. 2022, Sci Data 9:265 (AnimalTraits), https://raw.githubusercontent.com/animaltraits/animaltraits.github.io/main/docs/observations.csv
3. Kolokotrones et al. 2010, Nature 464:753, doi:10.1038/nature08920 (PDF incl. SI: https://fontana.hms.harvard.edu/sites/fontana.hms.harvard.edu/files/documents/metabolicscaling.pdf)
4. Clarke, Rothery & Isaac 2010, J Anim Ecol 79:610, doi:10.1111/j.1365-2656.2010.01672.x (abstract)
5. White & Seymour 2003, PNAS 100:4046, doi:10.1073/pnas.0436428100 (abstract only)
6. GBIF species/match API (order/family lookup; `gbif_orders.py` → `gbif_orders.csv`; 627 exact, 7 fuzzy, 4 higher-rank matches).

**Corrections to earlier entries:**
- None. (Process note: `predictions.md` line 1 originally said "~12:40 PST"; I corrected it in that scratch file to the real 12:27 PST before any fitting. The journal was not involved.)

**Thread update:** T06 status → active (opened this session) · next step → E030 (H6.1), then PGLS if a tree can be obtained.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (predictions written beforehand; compared against Kolokotrones Table 1; second compilation tried and found non-independent) [x] next step set
