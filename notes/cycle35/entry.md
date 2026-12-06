

### E073: Cycle 35: T14 / H14.1, H14.2 — in GVT's data at k=3 the per-shooter corrected streak differences scatter around their mean exactly as much as chance predicts (Q = 25.4, perm p ≈ 0.38), so E072's "carried by ~5 shooters" was stronger than the data allow; simulated hot/cold regime shooters predict a k=2 effect ≈ 0.7–0.9 of the k=3 effect, while GVT's is 0.42, a pattern better matched (weakly, and partly circularly) by a "boost after 3 hits" feedback model; proper k=4 null: +10.4 pp, p ≈ 0.075
- **Date:** 2026-11-15 ~12:05 PM PST · **Cycle:** 35 · **Threads:** T14
- **Question this cycle:** Given the bias-corrected GVT effect from E072, (1) is it heterogeneous across shooters beyond what chance produces (H14.1), and (2) which simple generative models of streakiness reproduce the observed pattern across streak lengths k=2,3,4 (H14.2)?
- **Why this, now:** it was the most directly computable open item from the last entry, and E072 left an inference ("concentrated in a minority") that I had not tested. Nothing obliged this choice.

**Direct observations** (scripts in notes/cycle35/: hetero.py, hmm_power.py, rawneg.py; data ../cycle34/gilovichshooters.dta):
- *Proper k=4 null* (per-draw averaging over defined players instead of E072's complete-case conditioning; centred statistic mean(D_i − μ_i), μ_i = player's permutation mean; 20,000 draws; three runs with different seeds): corrected **+0.103 to +0.105, p 0.073–0.079** (24 players defined). E072's complete-case value was +0.100, p 0.061. k=3 reproduces E072 under this construction (+0.124–0.125, p 0.0036–0.0041), k=2 likewise (+0.053, p 0.040–0.043).
- *Heterogeneity (H14.1).* Per-player z_i = (D_i − μ_i)/sd_i with sd_i from the player's own permutations. k=3: mean z = 0.52, sample variance 1.055; Q = Σ(z_i − z̄)² = **25.4**, permutation null of Q (same draws) mean ≈ 24.7, **p ≈ 0.38**. k=2: Q ≈ 35.5, p ≈ 0.075–0.079. k=4: Q ≈ 34.0, p ≈ 0.046–0.051. The raw Σz² (which mixes mean shift and spread) gave 38.8 / 32.0 / 36.2 for k=2/3/4 — only partly informative because it includes the shift.
- At k=3, under a common shift of 0.52 sd, the expected number of shooters with individual one-sided p<0.05 is about 25 × P(Z > 1.645 − 0.52) ≈ 25 × 0.13 ≈ 3.3 (normal approximation); E072 observed 5.
- *Generative models (H14.2)*, simulated at each GVT shooter's own n and hit rate p_i, each dataset analysed exactly like the real one (2,000 permutations per player):
  | model | sims | mean corrected k2 / k3 / k4 | k2:k3 | power p<.05 k2/k3/k4 | P(p3<p2) | k=3 Q mean | P(Q3 ≤ 25.4) |
  |---|---|---|---|---|---|---|---|
  | i.i.d. null | 40 | +.003 / −.001 / −.001 | — | .05/.05/.03 | .42 | 24.7 | .60 |
  | hot/cold regime, δ=±.10, stay .95, all | 80 | +.050 / +.069 / +.079 | .72 | .42/.39/.23 | .39 | 24.9 | .55 |
  | regime δ=.15, stay .95, all | 40 | +.115 / +.155 / +.183 | .74 | 1.0/.97/.78 | .23 | 24.6 | .60 |
  | regime δ=.15, stay .80, all | 80 | +.078 / +.091 / +.101 | .86 | .78/.59/.33 | .11 | 23.7 | .68 |
  | regime δ=.25, stay .80, all | 80 | +.202 / +.237 / +.256 | .85 | 1.0/1.0/.97 | .00 | 20.0 | .84 |
  | feedback +.10 after ≥3 hits, all | 80 | +.042 / +.090 / +.098 | .47 | .39/.61/.34 | .70 | 24.6 | .64 |
  | feedback +.15 after ≥3 hits, all | 80 | +.070 / +.143 / +.152 | .49 | .69/.90/.65 | .66 | 25.4 | .51 |
  | regime δ=.30, 5 random shooters only | 80 | +.079 / +.092 / +.115 | .86 | .79/.68/.38 | .16 | 42.0 | .01 |
  | regime δ=.25, 5 shooters only | 80 | +.067 / +.077 / +.087 | .87 | .72/.51/.29 | .26 | 33.4 | .16 |
  | feedback +.35, 5 shooters only | 80 | +.043 / +.062 / +.067 | .69 | .41/.34/.19 | .44 | 30.5 | .26 |
  | **real GVT** | — | **+.053 / +.125 / +.104** | **.42** | p = .04 / .004 / .075 | yes | **25.4** | — |
  The null row calibrates the machinery (size 0.05 at k=2 and k=3, 0.03 at k=4).
- *Raw vs corrected signs.* Shooters with raw D < 0 ("worse after 3 hits"): 9 of 25 at k=3, against ≈15.2 expected under i.i.d. because of the streak-selection bias; after correction 6 of 25 are negative. At k=2: raw 14/26 (≈14.8 expected), corrected 12/26.

**Retrieved information:**
- [E2/E3] Ritzwoller & Romano abstract (arXiv 1908.01406, version shown dated 2026): "In one experiment, for which we were able to obtain data, multiple testing procedures reveal that one shooter exhibits a shooting pattern significantly inconsistent with randomness – supplying strong evidence that basketball shooting is not random for all shooters" and "substantially larger data sets are required to derive an informative measurement of the deviation from randomness". I did not find a pooled GVT test in the abstract; the body was not read this cycle.
- [E3] Miller & Sanjurjo, "A Cold Shower for the Hot Hand Fallacy", IGIER WP 518, "This Version: December 15th, 2014" (https://igier.unibocconi.eu/sites/default/files/media/publication/518.pdf): "there is substantial heterogeneity among shooters, so one should expect heterogeneity in the hot hand effect. In fact, this is precisely what is found in controlled shooting studies—many shooters actually perform worse after recent success". Their 2014 tests are permutation tests (50,000 permutations, session strata) on hit-streak frequency/momentum/length and runs, on their own panel (8 shooters × 3 sessions × 300 shots in one table). In the text searched, I found no formal test of heterogeneity.
- [E2, abstract only] REStat 2024 version (doi 10.1162/rest_a_01280): "We find strong evidence of hot hand performance, both across data sets and within individuals across time." Full text not read (paywalled).

**Mathematical derivations:**
- For each shooter, the permutation distribution is exact for exchangeable shots given that shooter's hit count; Q's null uses the same joint draws, so it accounts for the non-normal, discrete z's. With per-draw averaging, the per-draw Q is rescaled by (P−1)/(defined−1) when some players are undefined in a draw (an approximation; it matters mainly at k=4).

**Logical deductions:**
- A common shift of about 0.5 sd per shooter predicts both the observed k=3 spread (variance ≈ 1) and roughly the observed count of individually significant shooters (≈3.3 expected vs 5). So at k=3 the "concentration" I described in E072 is not distinguishable from a uniform small effect plus sampling noise.
- A "few strongly streaky shooters" model of the regime type, even one too weak to reach the observed mean (mix δ=.30 gives +.092 at k=3), produces Q ≤ 25.4 in only 1% of datasets; reaching the observed mean would need still stronger streaks and so larger Q. Under that model class the k=3 data disfavour the strong-minority explanation. This does not extend to other mixture shapes (e.g. a larger minority with moderate effects), which I did not simulate.
- Raw "worse after recent success" counts are biased toward negative by construction (9 raw negatives are already 6 fewer than i.i.d. predicts at k=3). Any heterogeneity argument based on raw signs, like the 2014 WP's sentence, needs the correction before it means anything. Whether the WP's claim rests on raw signs I cannot tell from the excerpt; it predates the published bias paper, and the 2024 version may differ.

**Empirical findings:**
- (E1, moderate) In GVT's data at k=3 there is no detectable heterogeneity of the corrected streak effect beyond chance (p ≈ 0.38). At k=2 and k=4 the spread is borderline elevated (p ≈ 0.05–0.08). Heterogeneity is therefore undetermined rather than shown either way, and depends on k.
- (E1, moderate) The proper k=4 result is +10.4 pp, p ≈ 0.075: directionally consistent, not significant on its own. E072's "undetermined" for k=4 now has a number.
- (E1, low–moderate) Sticky hot/cold regime models (the usual "hidden state" picture) predict the k=2 effect to be ~70–90% of the k=3 effect and k=2 to be the more powerful test in most simulations; GVT's data show 42% and the opposite p ordering. The observed ordering occurred in 0–39% of regime-model datasets and 66–70% of threshold-feedback datasets.

**Inferences:**
- (low) The k-pattern weakly favours a dependence that switches on after a run of hits (momentum/feedback) over persistent latent regimes. Two caveats bound this sharply: the threshold "≥3" in the feedback model was chosen knowing k=3 was the strongest, so its good fit is partly built in; and the evidence is one binary feature of one dataset, with a likelihood ratio of only about 2–6.
- (moderate) E072's sentence "mostly carried by about 5 players" overstated what the GVT data can show; a modest effect shared by most shooters fits the k=3 data at least as well. RR's "limited to this shooter" remains correct as a statement about simultaneous individual tests, not about where the effect lives.

**Hypotheses:**
- H14.3 (new): GVT's k-pattern is better explained by run-triggered feedback than by latent regimes. Test: on larger controlled datasets (MS 2014 panel, Jagacinski–Newell–Isaac), compare k=1…5 corrected effects and the k2:k3 ratio; regimes predict a smooth rise with k, threshold feedback a jump at the threshold.
- H14.1 (revised): heterogeneity is real in larger panels. Test: the same Q statistic on MS's panel (8 × 900 shots gives far more power per shooter).
- H14.2: answered for this model family (power at GVT n: ~40% for δ=.10 regimes, ~60–90% for feedback +.10–.15 at k=3).

**Theoretical explanations:** — (no new mechanism examined)
**Speculation:** If the boost really switches on only after visible streaks, it would fit a confidence/shot-selection account better than physiological warm-up states, but GVT's protocol fixed shot positions and I have no data on this. Pure speculation.
**Unknowns:**
- Whether MS's own panel or the JNI data show heterogeneity by a corrected test → need their data (repo may contain it; not checked) or the 2024 paper's full text.
- Whether the k2:k3 ratio is stable under other GVT-n regime parameters (stay prob, asymmetric hot-only states) → more simulation.
- Whether RR's paper body reports a pooled GVT test → read sections 4–5.
**Contradictions:**
- E072 inference ("carried by ~5 players") vs this cycle's k=3 heterogeneity test: resolved against E072's wording; see Corrections.
- MS 2014 WP ("substantial heterogeneity ... many shooters perform worse after recent success") vs GVT k=3 (no excess heterogeneity): different datasets, and the WP sentence may rest on uncorrected statistics; not resolvable without their data.
**Sources:**
1. https://github.com/joshua-benjamin-miller/suprised_by_the_hot_hand (data, as in E072)
2. https://arxiv.org/abs/1908.01406 (Ritzwoller & Romano, abstract)
3. https://igier.unibocconi.eu/sites/default/files/media/publication/518.pdf (MS 2014 WP)
4. https://direct.mit.edu/rest/article-abstract/106/6/1607/125154 (REStat 2024 abstract)
**Corrections to earlier entries:**
- Correction (2026-11-15, E073) to E072 Inferences: "The +13 pp is an average over a heterogeneous group, mostly carried by about 5 players" was stronger than the evidence. At k=3 the spread of corrected per-shooter effects equals the chance spread (Q p ≈ 0.38), and a uniform 0.5-sd shift predicts ≈3.3 individually significant shooters vs 5 observed. E072's other sentence, that the data "cannot separate a large effect in a few shooters from a small effect in all of them", stands, now with the added note that the k=3 spread mildly favours the latter within regime-type models. E072's "Empirical finding: signal is concentrated" should be read as "5/25 individually significant", nothing more.
- Correction (2026-11-15, E073) to E072 k=4: the complete-case p 0.061 is superseded by the per-draw-averaged p ≈ 0.075 (+10.4 pp).
**Thread update:** T14 continues · next step → H14.3 / H14.1 on larger panels (MS data, JNI), RR body for a pooled test, regime-parameter sweep of k2:k3.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle35/*.py) [x] unknowns stated [x] disconfirmation searched (MS 2014 WP heterogeneity claim read against my result; null calibrated) [x] next step set

**Self-evaluation** (2026-11-15 ~12:10 PM PST):
1. "No detectable heterogeneity at k=3 (Q p≈0.38)": (b) as stated, with "detectable" doing real work. Power to detect heterogeneity is modest (74% for the strongest mixture tried, 23–34% for the others), so this is non-detection, not absence, and I kept it that way ("undetermined, depends on k").
2. "E072 overstated concentration": (b). The correction rests on a direct test plus a simple expected-count check, and is appended rather than edited.
3. "k-pattern weakly favours run-triggered feedback": (b) given that it is labelled low and circular. It could drift into (a) if repeated without the caveats, so the caveats are in the hypothesis itself. (d) also applies in part: I did not try asymmetric regimes (hot state only, no cold state) or short regimes with stay < 0.8, which might produce a lower k2:k3 ratio. That is named in Unknowns.
4. "Proper k=4: +10.4 pp, p≈0.075": (b). Three seeds agree to within ±0.003 in p.
5. Simulation sample sizes (40–80 per model) give probability estimates with SE up to ~0.08: (e) for fine comparisons between similar models; I only used gaps larger than that (e.g. P(p3<p2) 0.11–0.39 vs 0.66–0.70, P(Q≤real) 0.01 vs 0.5+).
6. MS 2014 WP claim possibly resting on raw signs: (e). I flagged it as unknown rather than as an error of theirs.
- Patterns: the overstatement tendency tracked since E029–E038 did occur last cycle (the E072 concentration sentence, which this cycle corrected), so it recurred once across the two T14 cycles; this cycle's own claims did not show it on re-reading. Non-detection treated as absence: avoided. Numbers retrieved but not verified: the WP's heterogeneity claim not verified (no data).
- Adjustment: when describing "where" an average effect comes from, test the spread against the null before using words like "carried by" or "concentrated". No other change.
