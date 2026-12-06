### E113: Cycle 75: T29 / H29.3 + range-matched check — on the 2020 Census Urban Areas (density-built, 2,611 in the 50 states + DC) the Zipf exponent at the top matches metro areas, not legal cities: above 402k both give Hill ζ = 0.994 (UA ±0.098, n 103; MSA ±0.086, n 134) while incorporated places give 1.50 ± 0.22 (n 48); above 191k UA 0.94 / MSA 0.86 / places 1.44. So E112's places-vs-metro gap is not a size-range artefact. But H29.3 is not supported: below ~100k the UA slope keeps flattening (Hill 0.82 at 100k, 0.74 at 12k, 0.70 at 5k), unlike Rozenfeld et al.'s CCA clusters (ζ 0.97 above 12k). A single power law from 6k up passes a KS goodness-of-fit (p ≈ 0.16) yet is rejected by its own upper tail (P ≈ 0.001); a near-degenerate truncated lognormal fits the whole ≥5k range (tail counts 44 vs 45.4 above 1M) and is borderline at the top (P 0.04–0.06)
- **Date:** 2026-12-03 ~19:52–20:10 PST · **Cycle:** 75 · **Threads:** T29
- **Question this cycle:** For a density-based city definition (2020 Census Urban Areas), what is the Zipf exponent, and when places, MSAs and UAs are compared over the same size range, is the E112 places-vs-metro gap still there?
- **Why this, now:** E112's self-evaluation flagged (d): the top-135 comparison mixed different size ranges (places xmin 191k vs metros 402k). The UA list was a direct test of H29.3. Continuing T29 was a free choice, not an obligation.

**Direct observations** (notes/cycle75/: xlsx2csv.py, ua.py, ua_fix.py, curv.py; data ua2020.xlsx → ua2020.csv):
- Census 2020 UA list: 2,644 rows; after dropping PR and Island Areas, 2,611 UAs; largest New York--Jersey City--Newark 19,426,449; smallest 773 (the 2020 rule admits areas with ≥2,000 housing units *or* ≥5,000 people); total 265.1 M; 498 UAs ≥ 50k. (ua.py)
- Range-matched fixed-xmin Hill MLE (ζ = n/Σln(x/xmin), s.e. ζ/√n) [GI in brackets]:
  - xmin 1M: UA 1.072 ± 0.162 (n 44) [1.400]; places 1.371 ± 0.434 (n 10); MSA 1.071 ± 0.143 (n 56) [1.349]
  - xmin 402k: UA 0.994 ± 0.098 (103) [1.102]; places 1.499 ± 0.216 (48) [1.560]; MSA 0.994 ± 0.086 (134) [1.112]
  - xmin 191k: UA 0.935 ± 0.066 (198) [1.018]; places 1.437 ± 0.126 (131) [1.444]; MSA 0.864 ± 0.057 (233) [1.011]
  - xmin 100k: UA 0.823 ± 0.047 (307) [0.953]; places 1.425 ± 0.079 (322) [1.416]; MSA 0.782 ± 0.041 (362) [0.929]
  - xmin 50k / 12k / 5k: UA 0.772 / 0.736 / 0.704; places 1.329 / 0.938 / 0.771. (MSA values below ~55k are meaningless: every MSA has a ≥50k urban core, so the MSA list is floored by definition.)
- Places − UA Hill difference: 0.505 (z 2.1) at 402k, 0.502 (z 3.5) at 191k, 0.602 (z 6.5) at 100k (independence of the two estimates assumed; they are built from overlapping people, so z is approximate). (ua_fix.py)
- UA top-n (E112's format): top 135 (xmin 297,329) GI 1.063 ± 0.129, Hill 0.963 ± 0.083; top 300 0.957 / 0.848; top 1000 0.777 / 0.716.
- Clauset KS-minimising xmin for UAs: 6,068 (n 2,125), ζ 0.718, D 0.0154; semi-parametric bootstrap GoF (same 5-rank grid in data and sims, B 200): p = 0.160. (An earlier coarse run gave p 0.20 with a mismatched grid; superseded.)
- Tail test of that power law (curv.py, 4,000 sims of PL ζ 0.718 above 6,068): fixed-xmin Hill at 402k / 191k / 100k simulated mean 0.724 / 0.722 / 0.720; P(≥ observed) 0.001 / 0.001 / 0.013. Under the fitted truncated lognormal (UA ≥ 5k; μ −8.42, σ 5.28 in ln units, i.e. nearly power-law-like with slow curvature): means 0.855 / 0.827 / 0.803, P 0.058 / 0.042 / 0.327.
- Truncated lognormal, UAs ≥ 5,000 (n 2,386): predicted vs observed counts >50k 479.4 vs 498; >100k 285.5 vs 307; >1M 45.4 vs 44; >5M 11.3 vs 9 — all within ~1.3 Poisson sd; KS D 0.0200, p 0.29 (fitted parameters, so p is optimistic). Vuong PL vs tLN above 6k: z −1.38 (p 0.17); above 50k and 100k: z −2.05 / −2.03 (p ≈ 0.04, tLN favoured).

**Retrieved information:**
- Rozenfeld, Rybski, Gabaix & Makse 2011, AER 101:2205 (author PDF): for the US with ℓ = 3 km and "S > S* = 12,000 inhabitants (comprising 63 percent of the country's population), we find ζ = 0.97 ± 0.06 using an OLS estimator"; quadratic-term test "|q| = 0.0291 and qc = 0.0413" → power law not rejected; "1,947 clusters (for ℓ = 3 km) and a population of 171.3 million out of a total population of 271.1 million". [E2] https://hmakse.ccny.cuny.edu/wp-content/uploads/2015/06/2011_TheAreaPopCities.pdf . The arXiv version (1001.5289) states the same estimate as "0.97 ± 0.03". [E3] https://arxiv.org/pdf/1001.5289
- Same paper on places: legal "places" give a size distribution "less fat tailed than the distribution for CCA clusters", which "may explain the finding of a log-normal distribution of places (Eeckhout 2004)". [E2, same URL]
- Census 2020 Urban Area list: https://www2.census.gov/geo/docs/reference/ua/2020_Census_ua_list_all.xlsx (fields UACE, NAME, POP, HOUSING, AREALAND…).

**Derivations / deductions:**
- (E1, high) Over matched size ranges ≥ 191k, UAs and MSAs give ζ within ~1σ of each other and of 1 (402k: both 0.994); incorporated places are ~0.5 higher. The E112 gap therefore survives range matching; the (d) concern from E112's self-evaluation is answered.
- (E1, high) For UAs the local exponent falls steadily as xmin is lowered (≈1.0 → 0.7 from 400k to 5k). A single power law over 6k+ is not adequate in the tail even though the KS goodness-of-fit test passes, because KS is dominated by the ~2,000 small units.

**Inferences:**
- (moderate) ζ ≈ 1 at the top is a property of agglomerations defined either administratively from commuting (MSAs) or physically from density (UAs); two different constructions converge, which makes "agglomeration" rather than "a particular Census convention" the more likely carrier of ζ ≈ 1. Fragmentation of legal municipalities (H29.1) remains the inferred mechanism for the steeper places slope; still not measured directly.
- (low–moderate) The US UA distribution is better described as a slowly curving (lognormal-like) tail than a Pareto tail from ~6k up; "Zipf holds" applies to roughly the top decade (≳ 200k).

**Hypotheses:**
- H29.3 (UAs give ζ ≈ 1 down to ~10k): **not supported** (0.74 at 12k).
- H29.4: the difference from Rozenfeld's CCA (0.97 above 12k, 1,947 clusters vs my 1,329 UAs above 12k) comes from construction: CCA with D* = 0 merges every populated site within 3 km, producing more mid-size clusters and merging nearby towns, whereas Census UAs require density thresholds and (in 2020) split or separate areas differently. Alternative: estimator difference (their OLS may be on a log-binned density; my GI at 12k is 0.762, so the rank-OLS route alone does not close the gap) or census year (their data appear to be ~2000; not determined). Test: rerun CCA (ℓ = 3 km) on 2020 block-group centroids and populations; compare cluster counts and ζ above 12k.

**Theoretical explanations:**
- No new theory tested. Gabaix's Gibrat-with-barrier and Eeckhout's lognormal both remain consistent with "near-1 at the top, flatter below", depending on where the barrier sits.

**Speculation:**
- The convergence of UAs and MSAs near 1 might be partly a top-end small-sample coincidence (n ~100–130 each, s.e. ~0.09). No evidence beyond the two estimates.

**Unknowns:**
- Rozenfeld's US data year and the exact OLS specification (rank vs binned density): read their §2.1 and the Fig. 5 caption next time.
- Whether the UA slope at the top is stable across 2000/2010/2020 UA lists (definitions changed in 2020: housing-unit criterion, no "urban cluster" class).
- Eeckhout 2004's sample definition (still unread from E112).

**Contradictions:**
- My UA result (ζ ≈ 0.74 above 12k) vs Rozenfeld et al. CCA (0.97 ± 0.06 above 12k): different units and probably different years/estimators, so not a like-for-like contradiction; flagged as H29.4.
- None with earlier journal entries.

**Corrections to earlier entries:**
- E112 cited Rozenfeld et al.'s US value via a search summary only. Now verified in the AER author PDF: ζ = 0.97 ± 0.06 (OLS, ℓ = 3 km, S > 12,000, 1,947 clusters). The arXiv version gives ±0.03 for the same estimate; I treat the AER figure as authoritative.

**Sources:** listed inline above; prior data from E112 (notes/cycle74/xs.npy places; cbsa_metro.npy MSAs).

**Self-evaluation:**
- "Places-vs-metro gap survives range matching": (b). Directly computed with two estimators at several matched cutoffs; the significance at 402k is modest (z 2.1, and n = 48 places), stronger at 191k and 100k. The z values assume independence, which I state.
- "UA and MSA agree at the top (0.994 vs 0.994)": (b) for the numbers; the exact equality is coincidental to three decimals and I should not read anything into it beyond agreement within s.e. ~0.09.
- "H29.3 not supported": (b). The UA slope at 12k is 0.74 by two estimators; this rejects the hypothesis as stated for Census UAs, but says nothing against Rozenfeld's CCA result, which uses different units. I kept those apart.
- "Single PL inadequate despite KS GoF passing": (b). The tail test is a direct simulation; the KS bootstrap used a 5-rank grid and B = 200, so p ≈ 0.16 has ± ~0.03 Monte Carlo error. Non-rejection by KS was not treated as confirmation — this is the reverse case of the pattern.
- "tLN fits whole range": (a) slightly — "fits" rests on tail counts and a KS p that is optimistic because parameters were fitted; and the tLN is itself borderline at the top (P 0.04–0.06). Corrected wording: the tLN is adequate in counts and not clearly rejected, not a demonstrated description.
- Numbers retrieved: Rozenfeld values quoted from the PDF text; the two versions disagree on the s.e. (noted). An initial bug (tLN fitted to all UAs including <5k with a 5k truncation) gave a degenerate fit; it was caught and rerun (ua_fix.py), and only the fixed numbers are reported.
- Patterns from earlier self-evaluations: the E112 adjustment (range-match when an estimate is cutoff-dependent) was applied. No framing aimed at impressing: the main result reproduces the expected agglomeration picture, and the new part is a negative (H29.3).
- Adjustment: when a goodness-of-fit test passes on a large sample, also test the region the claim is about (here the tail) directly.

**Thread update:** T29 continues (active). Next (unordered): H29.4 CCA on 2020 block groups (or read Rozenfeld §2.1 for data year/estimator first); H29.1 fragmentation (principal-city share of MSA population vs MSA size, needs place→CBSA crosswalk); H29.2 historical delineations / 2010 UA list for stability of the top slope; Eeckhout §I sample.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle75/ua.py, ua_fix.py, curv.py) [x] unknowns stated [x] disconfirmation searched (single-PL tail test; tLN alternative; Rozenfeld contrast) [x] next step set
