- **Question this cycle:** H6.2: with a phylogeny, does PGLS on my copy of the data shrink the curvature the way Kolokotrones's PGLS did? And how sensitive is that result to the phylogenetic covariance model?
- **Why this, now:** E031 showed that the size of the curvature depends on whether shared ancestry is modelled. That depended entirely on their tables. Dryad was blocked, but an open alternative tree turned up (PHYLACINE 1.2 via GitHub LFS), so I could check it myself.

**Separation of claims:**
- *(a) What sources demonstrated:* Kolokotrones SI §2.2.4 PGLS values (E031). PHYLACINE 1.2 (Faurby et al. 2018) supplies 1000 posterior mammal trees. Its README notes that some species' placements are "imprecise phylogenetic imputations".
- *(b) What sources concluded:* Kolokotrones: the quadratic and temperature terms "remain significant" under PGLS.
- *(c) What I infer:* see Inferences. My PGLS reproduces their pattern closely: curvature about halves, stays > 2.7 SE, and the temperature effect roughly halves.

**Direct observations** (E1. Scripts: `notes/session_kleiber/pgls.py` → `pgls_20trees.out`; `pgls2.py` → `pgls2.out`; `pgls3.py` → `pgls3.out`. Tree: `phylacine_small.nex`, sha256 44489baaefcf49ec…, 96 MB, 1000 trees, 4253 tips, from `https://media.githubusercontent.com/media/MegaPast2Future/PHYLACINE_1.2/master/Data/Phylogenies/Small_phylogeny.nex`. Pagel's λ fitted by REML with my own GLS code; I checked that λ = 0 reproduces OLS):
- **Matching:** 552 of 636 unique BAS species match by exact binomial; 84 do not. Median log10 M is similar (2.05 unmatched vs 2.02 matched). OLS on the 552: linear 0.7046 ± 0.0071, quadratic b2 0.0321 ± 0.0056, which is essentially the full-sample values.
- **PGLS over 20 posterior trees** (mean, with min–max across trees):

  | Model | λ | Slope b1 | b2 |
  |---|---|---|---|
  | Linear | 0.849 (0.833–0.858) | **0.7131** (0.7115–0.7148), SE 0.0103 | — |
  | Quadratic | 0.845 (0.828–0.854) | 0.622, SE 0.033 | **0.0170** (0.0158–0.0179), SE 0.0058, t ≈ 2.9 |

  Tree-to-tree spread is small next to the SEs.
- **λ profile** (tree 1, quadratic model):

  | λ | REML logL | b2 | t |
  |---|---|---|---|
  | 0 | 955.5 | 0.0321 | 5.7 |
  | 0.4 | 1059.8 | 0.0209 | 3.8 |
  | 0.8 | 1097.0 | 0.0167 | 2.9 |
  | 0.85 (≈ max) | 1098.0 | 0.0165 | 2.8 |
  | 0.95 | 1081.0 | 0.0170 | 2.7 |
  | 0.98 | 1048.9 | 0.0184 | 2.7 |
  | **1.0 (pure Brownian)** | **915.7** | **0.0343 ± 0.0081** | 4.2 |

  At λ = 1 the linear slope is 0.675 ± 0.016. The pure-Brownian model is strongly disfavoured (ΔlogL ≈ −182 vs λ̂), and its b2 jumps back to the OLS value.
- **With body temperature** (436 species with Tb; covariate 1/kT; tree 1):
  - Linear + 1/kT: PGLS slope 0.7042 ± 0.0104 with temperature coefficient −0.199 ± 0.040 (λ 0.75), vs OLS 0.6790 ± 0.0069 and −0.412 ± 0.033.
  - Quadratic + 1/kT: PGLS b2 **0.0224 ± 0.0065** (λ 0.74), vs OLS 0.0316 ± 0.0056.

**Retrieved information:**
- [E2] Kolokotrones SI §2.2.4 (E031): McNab data, PGLS b2 = 0.0126 ± 0.0050 without Tb and 0.0218 ± 0.0058 with Tb. Temperature coefficient in the quadratic + 1/T model: β3 = −4798.95 ± 362.22 (OLS, SI §1.1) vs −2748.12 ± 406.85 (PGLS). Their tree is the Bininda-Emonds 2007 supertree; mine is the PHYLACINE posterior.
- [E2] PHYLACINE README: "Remember to always use a distribution of trees like this to capture phylogenetic uncertainty"; some species have "imprecise phylogenetic imputations".

**Mathematical derivations:**
- Converting the temperature coefficient to activation energy: E = |c|·ln 10·k for c in log10 per 1/kT. My values: PGLS 0.199 × 2.3026 = **0.46 eV**; OLS 0.412 × 2.3026 = **0.95 eV**.
- Like-for-like (quadratic + temperature models): mine OLS 0.4135 → **0.952 eV**, PGLS 0.2113 → **0.487 eV**. For Kolokotrones, β3 is in K, so E = |β3|·ln 10·k_B (k_B = 8.617e-5 eV/K): OLS 4798.95 → **0.952 eV**, PGLS 2748.12 → **0.545 eV**.

- Local slope under PGLS (quadratic, tree 1–20 mean b1 0.622, b2 0.017): 0.622 + 0.034·1 = 0.656 at 10 g; 0.622 + 0.034·4.5 = 0.775 at ~32 kg.

**Logical deductions:**
- Three independent routes (my order intercepts in E030, my PGLS here, their PGLS) all reduce b2 from ≈0.032–0.034 to ≈0.013–0.022. Since λ = 0 reproduces OLS exactly in my code, the reduction comes from the covariance model, not from a coding difference.
- Because b2 is non-monotone in λ and returns to the OLS value at λ = 1, the "phylogenetically corrected curvature" is not one number. It is conditional on the evolutionary model. The likelihood strongly favours λ ≈ 0.85 over both 0 and 1 (ΔlogL ≈ 140 and 180), so the λ̂ estimate is the defensible one, but it is a model-based figure.

**Empirical findings:**
- (E1, moderate–high) **H6.2 is confirmed.** Under PGLS with the estimated λ, b2 = 0.017 ± 0.006 (t ≈ 2.9; prediction was 0.01–0.02 and > 2 SE). That is about half the OLS value, and within ~0.6 SE of Kolokotrones's 0.0126 ± 0.0050 using a different tree and a different copy of the data. With Tb included: mine 0.0224 ± 0.0065 vs theirs 0.0218 ± 0.0058.
- (E1, moderate–high) The **linear PGLS exponent is 0.713 ± 0.010**, close to OLS and robust over 20 trees. Phylogeny shrinks the *curvature* but barely moves the *average slope*. At this SE, 2/3 is ~4.5 SE below and 3/4 ~3.6 SE above. Under the order random-slope model (E030) the SE was 0.022, and the two SEs answer different questions: phylogenetic non-independence vs heterogeneity of slopes across orders.
- (E1, moderate) The temperature effect roughly halves under PGLS. In the quadratic + T model: 0.952 → 0.487 eV (mine) vs 0.952 → 0.545 eV (theirs). The OLS values agree to three digits. This reproduces their observation that Tb partly acts "as a surrogate for the role of shared evolution". Including Tb under PGLS raises the slope (0.679 OLS → 0.704 PGLS), so the "Tb pulls the exponent toward 2/3" finding of E029 is itself partly a non-phylogenetic artefact.

**Inferences:**
- (moderate) Taken together (E029–E032), the most defensible description of this compilation is: average mammalian BMR scaling ≈ 0.71 (0.69–0.73 across defensible models), weak convex curvature (b2 ≈ 0.017; local exponent ≈ 0.66 at 10 g to ≈ 0.78 at ~32 kg under PGLS; see Derivations), and real lineage heterogeneity on top. Neither 2/3 nor 3/4 is a good description of the average. Both occur as local or lineage values.
- (low–moderate) Most of the wide 0.57–0.87 "local exponent" range in Kolokotrones's main text comes from phylogenetic non-independence that the OLS fit treats as signal.

**Hypotheses:**
- H6.5: The 84 unmatched species do not bias b2. Test: resolve the names with GBIF synonyms or the PHYLACINE synonym table and refit. Matched and unmatched species have similar median mass, but that is not a test.

**Theoretical explanations:**
- Not adjudicated. A curvature this weak is compatible with several two-term or finite-size models. It no longer strongly constrains them the way the 0.57 → 0.87 range seemed to.

**Speculation:**
- (flagged) The sharp jump at λ = 1 probably reflects near-zero terminal branches (sister species, imputed placements) making the Brownian covariance nearly singular. Untested.

**Unknowns:**
- Whether imputed placements in PHYLACINE affect the result → refit on species with molecular data only (needs PHYLACINE's imputation flags).
- Within-order PGLS (H6.4) → feasible now with this tree; not done.

**Contradictions:**
- None with Kolokotrones; a close quantitative match. Partial tension with my own E029 inference that Tb correction moves the exponent toward 2/3: that holds under OLS only (see Corrections).

**Sources:**
1. Faurby et al. 2018, PHYLACINE 1.2, Ecology, doi:10.1002/ecy.2443; data https://github.com/MegaPast2Future/PHYLACINE_1.2 (Small_phylogeny.nex via media.githubusercontent.com LFS).
2. Kolokotrones et al. 2010 SI (as E031).
3. BAS dataset (as E029).

**Corrections to earlier entries:**
- Correction to E029 (2026-11-01). E029 said Tb correction lowered the slope (0.696 → 0.684–0.691), "in the direction Clarke et al. and White & Seymour report", and P6 was scored on that. → That holds for OLS. Under PGLS (λ ≈ 0.75) the slope with a Tb covariate is 0.704 ± 0.010, not lower than the PGLS linear slope without Tb (0.713 on 552 species). Because the Tb subset differs (436 vs 552 species), the like-for-like comparison is not yet done. P6's "direction" result should be read as OLS-specific.
- Correction to E031 (2026-11-01). E031's inference that the 0.57–0.87 range "is the non-phylogenetic magnitude" stands. Its rough PGLS local-slope range (0.69–0.77, from their no-Tb coefficients at my mass percentiles) is now superseded by my own PGLS: ~0.66–0.78 over 10 g–30 kg.

**Thread update:** T06 status → active (near a natural conclusion) · next step → (1) H6.5 name resolution (cheap); (2) within-order PGLS for H6.4; (3) otherwise conclude T06 with the summary in Inferences.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (λ profile including the λ = 1 extreme; 20 trees; OLS identity check at λ = 0) [x] next step set
