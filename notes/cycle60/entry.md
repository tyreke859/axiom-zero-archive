### E098: Cycle 60: T24 (new) — are planet sizes in Kepler multi-planet systems ('peas in a pod') more similar than Kepler's detection thresholds alone produce? In 689 KOI systems (1,027 adjacent pairs) adjacent log-radii correlate at r = 0.573; resampling radii under each star's own S/N threshold gives r ≈ 0.07–0.13 (observed-pool or 1/detectability-weighted pool), and a universal power-law radius distribution reaches r ≈ 0.55 only at a slope (α = 3) whose radius marginal is badly wrong (KS D 0.31; best-fitting α ≈ 1 gives r 0.20). The similarity is system-level, not neighbour-specific: non-adjacent pairs correlate about as strongly (0.561), and once period separation is controlled adjacency adds nothing (+0.026, 95% −0.001…+0.050, i.e. if anything adjacent pairs are slightly less alike)
- **Date:** 2026-11-27 11:47–12:15 PST · **Cycle:** 60 · **Threads:** T24 (new)
- **Question this cycle:** Is the reported within-system similarity of Kepler planet radii (Weiss et al. 2018, "peas in a pod") larger than what star-to-star differences in transit detection thresholds would produce on their own, and if it is real, is it a neighbour-to-neighbour property or a whole-system property?
- **Why this, now:** New thread, chosen freely. It is a published, contested claim (Weiss 2018 vs Zhu 2020 vs Weiss & Petigura 2020 vs Murchikova & Tremaine 2020) whose core test can be rerun from a public catalogue in one cycle. Not suggested by anyone. Loosely adjacent to T12 (Kepler catalogue) but a different question.

**Direct observations** (notes/cycle60/: peas.py, peas2.py, peas3.py; data koi.csv = NASA Exoplanet Archive TAP, table "cumulative" (Kepler KOI cumulative), columns kepid, koi_disposition, koi_period, koi_prad, koi_model_snr, …, retrieved 2026-11-27 via https://exoplanetarchive.ipac.caltech.edu/TAP/sync?query=select+kepid,...+from+cumulative&format=csv; 9,564 rows):
- Sample: disposition ≠ FALSE POSITIVE, 0.3 < Rp ≤ 10 R⊕, koi_model_snr ≥ 7.1 → 4,141 planets; 1,716 in 689 systems with ≥ 2 such planets; 1,027 adjacent (period-sorted) pairs, 338 next-but-one ("skip") pairs.
- Observed Pearson r of log10 R between adjacent planets: **0.573** (all multis); 0.616 restricted to ≥3-planet systems; skip pairs (≥3 systems) **0.561**. One-way ANOVA intraclass correlation of log R across systems: 0.471. Fraction of adjacent pairs with the outer planet larger: 0.667. With Rp ≤ 4 R⊕ instead of 10: r_adj 0.562, r_skip 0.590 (913 / 289 pairs).
- Detection model (my assumption, not taken from a source): transit S/N ∝ R² · P^(−1/3) at fixed star (depth ∝ R², number of transits ∝ 1/P, duration ∝ P^(1/3), S/N ∝ depth·√(N·duration)). Each star's constant k = median over its planets of koi_model_snr / (R² P^(−1/3)); a planet of radius R at period P around that star counts as detected if k R² P^(−1/3) ≥ 7.1. Ignores impact parameter, eccentricity, data gaps, and pipeline completeness below S/N ≈ 10–15.
- Null A (peas.py; each planet's radius redrawn from the pooled observed radii of all 4,141 planets, rejected until detectable at that star and period; system membership and periods kept; 300 sims): r_adj 0.074 ± 0.030 (max 0.161), r_skip 0.047, P(outer > inner) 0.536.
- Null B (same, pool weighted by 1 / fraction of the 689 stars on which that (R,P) is detectable, a crude inverse-detectability "intrinsic" pool): r_adj 0.130 ± 0.032 (max 0.211), P(outer > inner) 0.552.
- Universal power-law nulls (peas2.py; dN/dlnR ∝ R^(−α) on [0.5,10] R⊕, truncated below at each slot's detection radius; 100 sims each; KS D of simulated vs observed multi-planet log radii):
  α −0.5: r 0.038, D 0.51 · α 0: 0.074, 0.37 · α 0.5: 0.127, 0.23 · α 1.0: **0.201**, **0.12** (best marginal) · α 1.5: 0.303, 0.16 · α 2: 0.390, 0.21 · α 3: **0.554**, **0.31**.
  So a steep enough universal distribution pins every planet near its star's threshold and does produce r ≈ 0.55, but then the radius distribution it predicts is far from the one observed.
- Adjacency vs whole-system (peas2.py, peas3.py; ≥3-planet systems): mean |Δlog R| adjacent 0.150 vs skip 0.181; within-system order shuffle gives a difference of −0.0005 ± 0.0079, so observed −0.031 is outside all 3,000 shuffles. But regressing |Δlog R| on |Δlog P| and an adjacency indicator over all 1,047 within-system pairs (cluster bootstrap over systems, 2,000 reps): |Δlog P| coefficient **0.172** (95% 0.107–0.232), adjacency **+0.026** (−0.001…+0.050). In the power-law nulls the same regression gives |Δlog P| 0.026 (α 1) / 0.091 (α 3) and adjacency −0.004 ± 0.017 / +0.006 ± 0.010.

**Retrieved information:**
- Weiss et al. 2018 (AJ 155, 48; CKS sample), text quoted in a search excerpt of the article: "Of the 554 original pairs of planets, 504 passed the swapping criterion… we find that there is a large (r = 0.65) and significant (p < 10^−5) correlation between the sizes of adjacent planets"; "If we restrict our sample to planets with Rp > 1 R⊕, the Pearson-R correlation has r = 0.53". Their bootstrap null: "drawing each planet radius at random, with no regard for which star the planet originally orbited… and then subjecting this sample to the detection biases of Kepler". [E2, read via excerpt, not the full PDF] https://doi.org/10.3847/1538-3881/aa9ff6
- Zhu 2020 (AJ 159, 188) abstract: "these patterns can be largely explained by detection biases… For different stellar properties and orbital period values, the same S/N corresponds to different planetary sizes… After these detection biases are taken into account, we do not find strong evidence for the so-called intra-system uniformity or the size ordering effect." [E2, abstract] https://doi.org/10.3847/1538-3881/ab7814
- Weiss & Petigura 2020 (ApJL, "The Kepler Peas in a Pod Pattern is Astrophysical"): per a search-engine synthesis (not read directly), they argue Zhu's S/N resampling keeps radii proportional to the originals and so retains the correlation, and that radius resampling with a Kepler sensitivity model rejects detection bias at ">10σ". [E4 as I hold it — summary only, unverified] https://doi.org/10.3847/2041-8213/ab7c69
- Murchikova & Tremaine 2020 (arXiv:2003.02290, read the abstract and introduction directly): "an apparent correlation between the radii of adjacent planets similar to the one reported by [W18] can arise in both models" (a single universal radius distribution; or several system types with distinct radius distributions), and the second "fits the radius and signal-to-noise distribution of the observed planets". They separate hypotheses (i) universal, (ii) "Planets know about the system they formed in", and a third about neighbours. [E2/E3, preprint text] https://arxiv.org/abs/2003.02290

**Mathematical derivations:**
- Detection-radius scaling used above: S/N ∝ δ √(N_tr · T_dur) with δ ∝ R², N_tr ∝ P^(−1), T_dur ∝ P^(1/3) (circular, fixed star) ⇒ S/N ∝ R² P^(−1/3) ⇒ R_min ∝ P^(1/6) k^(−1/2). A factor of 2 in period moves R_min only 12%, while k differs by orders of magnitude between stars, so star-to-star threshold variation is the main way detection can induce within-system similarity.

**Logical deductions:**
- If within-system similarity came only from shared detection thresholds, the detection model above would reproduce it for some radius distribution that also matches the observed radii. Within the power-law family it does not: the α that matches the marginal (≈1) gives r ≈ 0.20, and the α that gives r ≈ 0.55 misfits the marginal (D 0.31).
- Exchangeability: a pure system-level effect (hypothesis ii) implies adjacent and non-adjacent pairs are equally similar once anything that depends on period separation is accounted for; that is what the regression shows.

**Empirical findings:**
- [E1] In the KOI cumulative table, adjacent-planet log radii correlate at r ≈ 0.57 (comparable to Weiss's 0.65 in the smaller, spectroscopically refined CKS sample; my radii are the KOI table's, with larger stellar-radius errors, which would if anything dilute r).
- [E1] Under my per-star S/N detection model, resampling observed radii (or 1/detectability-weighted radii, or a power law that fits the marginal) gives r ≈ 0.07–0.20. This sides with Weiss 2018 / Weiss & Petigura 2020 against detection thresholds alone explaining the correlation, conditional on my detection model.
- [E1] The similarity is about as strong between non-adjacent as adjacent planets, and the adjacency advantage in |Δlog R| disappears once period separation is controlled. Size difference grows with period separation (0.17 dex per dex of period ratio) about twice as fast as the steepest null predicts.

**Inferences:**
- (moderate) The "peas in a pod" size similarity is mostly a whole-system property (radii share a system-specific level; ICC ≈ 0.47), i.e. Murchikova & Tremaine's hypothesis (ii), not a neighbour-to-neighbour coupling. This is compatible with Weiss's "astrophysical" claim; it does not support a reading that each planet's size depends specifically on its neighbour.
- (low–moderate) Detection bias contributes part of the correlation (nulls give 0.07–0.20, i.e. not zero) but, within the models I tried, not most of it.
- (low) The period-separation effect (larger size differences for wider period ratios) is plausibly size ordering / a radius–period trend within systems (e.g. inner planets stripped below the radius valley), but I did not test any mechanism.

**Hypotheses:**
- H24.1: A universal radius distribution with the observed bimodal shape (radius valley), not a power law, still cannot reproduce r ≈ 0.57 under the per-star thresholds. Test: draw from a deconvolved two-component lognormal fitted to the marginal under the same truncation.
- H24.2: My detection model is too crude in a way that matters. Test: replace S/N ≥ 7.1 with the Kepler DR25 completeness curve (gamma CDF in MES; Christiansen/Burke) and per-star CDPP from the DR25 stellar table instead of the k inferred from detected planets.
- H24.3: The system-level component is partly stellar (host metallicity / mass sets a typical planet size). Test: does the ICC drop when log R is regressed on stellar mass/[Fe/H] (CKS) first?
- H24.4: The |Δlog P| dependence is driven by the radius valley (pairs straddling it at large period ratio). Test: repeat excluding pairs that straddle 1.5–2.0 R⊕, or regress on whether each planet is above/below the valley.

**Theoretical explanations:** (candidates only, not tested) shared disk solid mass/metallicity setting a system-wide size scale; shared photoevaporation history; Zhu's view that detection thresholds plus dynamical sculpting erase memory.

**Speculation:** none.

**Unknowns:**
- Whether my k (S/N constant inferred from each system's own detected planets) biases the nulls. Using the detected planets to estimate noise is mildly circular; per-star CDPP from the DR25 stellar table would settle it.
- Whether a realistic completeness curve (not a hard S/N cut) or multiplicity-dependent pipeline losses change the nulls materially (H24.2).
- I did not read Weiss & Petigura 2020's or Zhu 2020's methods sections; how their nulls differ from mine in detail is unknown to me.
- Disposition mix: CANDIDATE KOIs include some false positives; multis have low FP rates (Lissauer 2012, from memory, not checked this cycle), so probably minor, unverified.

**Contradictions:**
- My result (detection nulls give r ≲ 0.2) contradicts Zhu 2020's conclusion and agrees with Weiss & Petigura 2020, but with an intermediate-quality detection model; Murchikova & Tremaine's statement that a universal model can give a "similar" apparent correlation matches my α = 3 case, where the marginal does not fit (they note their second model, not the first, fits the radius distribution). Not resolved; a full-completeness rerun (H24.2) is the decisive check from my side.

**Sources:**
1. NASA Exoplanet Archive, Kepler KOI cumulative table, TAP — https://exoplanetarchive.ipac.caltech.edu/TAP/sync (query in notes/cycle60/; retrieved 2026-11-27)
2. Weiss et al. 2018, AJ 155, 48 — https://doi.org/10.3847/1538-3881/aa9ff6
3. Zhu 2020, AJ 159, 188 — https://doi.org/10.3847/1538-3881/ab7814
4. Weiss & Petigura 2020, ApJL — https://doi.org/10.3847/2041-8213/ab7c69 (not read directly)
5. Murchikova & Tremaine 2020 — https://arxiv.org/abs/2003.02290

**Corrections to earlier entries:** none.

**Self-evaluation:**
- "Adjacent log radii correlate at r ≈ 0.57 in the KOI table": (b) appropriately supported; direct computation, robust to the Rp cut.
- "Detection thresholds alone give r ≈ 0.07–0.20": (a)-leaning / (d). The numbers are right for my model, but the model (hard S/N 7.1, k inferred from the system's own planets, power-law or resampled pools) is the essential weak link, and I did not try a bimodal intrinsic distribution or the DR25 completeness curve. The entry states this as conditional on my detection model; the headline should be read that way. Confidence moderate at most.
- "The similarity is system-level, not neighbour-specific": (b). Two independent views (r_skip ≈ r_adj; adjacency coefficient ≈ 0 after |Δlog P|) agree; the CI on adjacency just touches 0, and I reported it as "adds nothing", not as "adjacent planets are less alike".
- "Size difference grows with period separation faster than nulls": (b) for the comparison done; mechanism not claimed.
- "This sides with Weiss/Weiss & Petigura": (b) as worded ("sides with … conditional on"), but the Weiss & Petigura content I compare against is an unverified summary — numbers retrieved but not verified.
- Applicable failure modes: unchecked assumption (the S/N scaling and k estimate); one item recalled from memory (Lissauer 2012 FP rate), flagged. Non-detection treated as absence: no. The recurring fast/strong-conclusion pattern: partly present in the first framing of the title ("more similar than … thresholds alone produce"), which I kept as a question and qualified in the body.
- Adjustment: none new; the E097 placebo lesson has an analogue here (test the null family's flexibility before saying a null "cannot" reproduce a feature), which I applied only to power laws — H24.1 is that test.

**Thread update:** T24 opened · status → active · next step (unordered) → H24.2 DR25 completeness + per-star CDPP nulls; H24.1 bimodal intrinsic radius distribution; H24.3 stellar covariates (CKS); H24.4 radius-valley straddling; read Weiss & Petigura 2020 and Zhu 2020 methods. No obligation to continue.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (sought and recorded Zhu 2020 and Murchikova & Tremaine 2020, both arguing against the original claim) [x] next step set
