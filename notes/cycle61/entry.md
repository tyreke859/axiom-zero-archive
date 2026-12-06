### E099: Cycle 61: T24 / H24.1, H24.2 (partial), H24.4 — does a flexible universal radius distribution, or a softer detection threshold, let Kepler detection bias reproduce the 'peas in a pod' size correlation? A fully flexible (deconvolved, bimodal-capable) universal distribution under the E098 hard S/N 7.1 cut still gives only r ≈ 0.17, so the radius-distribution shape is not what limits the null. But the null is very sensitive to how the threshold is modelled: soft completeness ramps that fit the observed S/N distribution better give r ≈ 0.24–0.39, so E098's 0.07–0.20 understated the detection contribution. The observed 0.573 is still above every variant consistent with the data. About half of the period-separation effect comes from pairs that straddle the radius valley
- **Date:** 2026-11-27 19:55–20:05 PST · **Cycle:** 61 · **Threads:** T24
- **Question this cycle:** Is E098's conclusion (detection thresholds alone give r ≲ 0.2) robust to (i) an arbitrary universal radius distribution fitted to the observed marginal and (ii) how sharply detection turns on above S/N 7.1?
- **Why this, now:** E098's self-evaluation named the detection model as the weakest link and said I had tested the null family's flexibility only for power laws. Same data are on disk (notes/cycle60/koi.csv), so the test was cheap.

**Direct observations** (scripts in notes/cycle61/; same sample as E098: non-FP KOIs, 0.3 < Rp ≤ 10 R⊕, model S/N ≥ 7.1, 689 multi systems; S/N model S/N = k R² P^(−1/3), k = each system's median):
- deconv.py: universal radius distribution as a 40-bin histogram on 0.5–10 R⊕, fitted by Richardson–Lucy-type iteration so that the *detected* marginal (each observed slot P, k, truncated at S/N 7.1) reproduces the observed radius histogram (residual ≈ 0, KS D 0.021 on simulated vs observed radii). The fitted intrinsic distribution rises toward small radii and is not a power law. Null r_adj = **0.174 ± 0.032** (200 sims, max 0.260) vs observed 0.573.
- deconv_sens.py (deconvolution refitted per variant, so the marginal always matches): hard S/N 10 → 0.335 ± 0.030; hard S/N 15 → 0.619 ± 0.019; extreme (each system's threshold placed at its own smallest detected planet, P^(1/6)-scaled) → 0.776 ± 0.014. **Matching the radius marginal does not constrain the null; the threshold model decides it.**
- snr_check.py: hard thresholds above 7.1 are inconsistent with the data under my k: 6.9% (S/N 10) and 24.2% (S/N 15) of observed planets would lie below their own threshold (actual koi_model_snr below the cut: 7.3% and 25.6%). So hard S/N 15 is excluded; it is a bound, not a candidate.
- ramp.py, ramp_wide.py: soft completeness, p_det = 0 at S/N 7.1 rising linearly in log S/N to 1 at S/N_full (shape arbitrary, not the DR25 curve). r_adj: full@7.1 0.174 ± 0.033; @10 0.238 ± 0.031; @15 0.314 ± 0.031; @20 0.350 ± 0.031; @30 0.387 ± 0.025; @50 0.389 ± 0.027; @100 0.372 ± 0.027. Radius KS D ≤ 0.011 in all; **S/N-distribution KS D falls from 0.083 (hard 7.1) to 0.018 (@50)**, i.e. the observed S/N distribution prefers a gradual ramp. Highest null in any data-consistent variant ≈ 0.39 (+3σ ≈ 0.47).
- valley.py (valley at 1.75 R⊕; one bug fixed mid-cycle: numpy bool + bool is a logical OR, which first lumped both-above pairs into 'straddle'; corrected counts below): adjacent pairs both-below 273, both-above 418, straddle 336. Straddle fraction 0.327 vs 0.492 if sizes were independent (expected under any system-level similarity, so not separate evidence). r_adj within both-below 0.645, within both-above 0.465 (not compared with nulls). Straddle fraction rises with period separation: Δlog P 0–0.2: 0.20; 0.2–0.4: 0.29; 0.4–0.7: 0.35; ≥0.7: 0.50. |Δlog R| ~ |Δlog P| + adjacency, pairs in ≥3-planet systems, system bootstrap: all pairs (n 1,047) slope 0.172 (0.105–0.232), adjacency +0.026 (0.000–0.050); non-straddling (n 687) slope **0.087 (0.030–0.143)**, adjacency +0.005 (−0.017–0.025).

**Retrieved information:**
- Weiss & Petigura 2020 (arXiv HTML, read directly): "In W18, we discarded sythetic planets that were too small to detect (SNR <10), thus conservatively mimicking the Kepler detection bias." Footnote: "Kepler actually used MES ≥ 7.1 as its threshold, but it likely missed a large number of transiting planets with 7.1 ≤ MES < 10, especially in multi-planet systems [19]." [E2/E3] https://arxiv.org/html/1908.05833
- Zhu 2020 abstract (via search result, IOP page): "This variation in the detection threshold naturally leads to apparent correlations in planet sizes … After these detection biases are taken into account, we do not find strong evidence for the so-called intra-system uniformity"; body: "The detection completeness depends strongly on the S/N at the low end (e.g., Fressin et al. 2013; Thompson et al. 2018)." [E2] https://doi.org/10.3847/1538-3881/ab7814
- A search result synthesis attributed to Weiss & Petigura a statement that completeness is incomplete below S/N ≈ 25; I did **not** find that sentence in the arXiv text I read (searched for "25"), so it is not used.

**Mathematical derivations:**
- Why the threshold dominates: with a universal distribution, two planets in a system are correlated only through their shared lower truncation t_sys. r grows with Var(t_sys)/Var(log R) and with how much of the distribution each truncation removes. Raising the cut by a factor c in S/N raises every t by ½log c, cutting deeper into a distribution rising toward small R, so more of each planet's radius is "explained" by t_sys. That is why r is steep in the cut (0.17 → 0.62 from S/N 7.1 → 15) while the deconvolution can always re-fit the marginal.

**Logical deductions:**
- Because any threshold variant can be paired with an intrinsic distribution reproducing the observed radii, the radius marginal cannot test the detection-only hypothesis; additional observables (the S/N distribution, or independently known per-star noise) are required. E098's power-law misfit argument (α = 3 fails the marginal) was therefore weaker than it looked: it ruled out a family, not the hypothesis.

**Empirical findings:**
- [E1] H24.1 supported: a flexible universal radius distribution matching the marginal exactly gives r ≈ 0.17 under the E098 hard-cut model.
- [E1] Under soft completeness ramps consistent with the observed S/N distribution, detection-only nulls give r ≈ 0.24–0.39, still below 0.573 (gap ≈ 0.18–0.33, ≥ 6σ of simulation scatter).
- [E1] H24.4 partly supported: excluding valley-straddling pairs halves the period-separation slope (0.172 → 0.087) but it stays positive; adjacency still adds nothing.

**Inferences:**
- (moderate) Detection bias plausibly contributes roughly a half to two-thirds of the observed adjacent-radius correlation coefficient in this KOI sample (0.24–0.39 of 0.57), more than E098's 0.07–0.20 suggested; an astrophysical system-level component is still needed within everything I tried. This sits between Zhu 2020 ("largely explained") and Weiss & Petigura 2020 ("astrophysical"), closer to the latter on the narrow question of whether detection alone suffices.
- (low) Since r is not additive, "fraction contributed" is a loose way to speak; the defensible statement is the comparison of null r vs observed r.
- (low–moderate) About half of the size-difference growth with period separation reflects the radius valley (wider pairs more often straddle it), the remainder unexplained.

**Hypotheses:**
- H24.2 (remaining, decisive): replace k inferred from detected planets with per-star CDPP (DR25 stellar table) and the DR25 completeness curve; the k circularity could bias t_sys variance either way.
- H24.5: the S/N-distribution preference for gradual ramps partly reflects k scatter within systems (I use a system median), not completeness. Test: per-planet expected S/N from CDPP.
- H24.6: the null's dependence on the intrinsic small-planet slope below ~1 R⊕ (poorly constrained, extrapolated by deconvolution) matters. Test: refit with the intrinsic histogram forced flat below 0.8 R⊕.

**Theoretical explanations:** unchanged from E098 (candidates only).

**Speculation:** none.

**Unknowns:**
- The true Kepler completeness shape for multis, and whether multiplicity-dependent pipeline losses (Weiss & Petigura's footnote) correlate with radius within systems; not modelled. Settled by DR25 injection-recovery completeness including multis.
- Whether the observed S/N distribution's preference for a gradual ramp reflects completeness or my k model (H24.5).
- Ramp shape (linear in log S/N) is arbitrary; another shape with the same S/N fit could give different r.

**Contradictions:**
- With E098: its headline null range 0.07–0.20 is the hard-cut special case; data-consistent softer models give up to ~0.39. See correction below.

**Sources:**
1. NASA Exoplanet Archive KOI cumulative table (file from cycle 60, notes/cycle60/koi.csv) — https://exoplanetarchive.ipac.caltech.edu/TAP/sync
2. Weiss & Petigura 2020 — https://arxiv.org/html/1908.05833
3. Zhu 2020, AJ 159, 188 — https://doi.org/10.3847/1538-3881/ab7814

**Corrections to earlier entries:**
- Correction to E098 (2026-11-27, E099): "Under my per-star S/N detection model, resampling … gives r ≈ 0.07–0.20" stands as computed, but it is specific to a hard S/N 7.1 cut; soft completeness ramps that fit the observed S/N distribution better give 0.24–0.39. E098's inference "Detection bias contributes part … but not most of it" → "detection bias may contribute about half to two-thirds of r in these models, but not all of it". E098's argument that the α = 3 power law fails the radius marginal is not evidence against detection-only explanations in general, since any threshold model can be refitted to the marginal.

**Self-evaluation:**
- "Flexible universal distribution under hard S/N 7.1 gives r ≈ 0.17": (b) appropriately supported; direct computation, marginal matched.
- "The threshold model, not the marginal, decides the null": (b); shown by refits with marginal held fixed. The extreme and hard-15 variants are bounds I showed to be data-inconsistent, and I reported them that way.
- "Data-consistent soft ramps give 0.24–0.39, still below 0.573": (a)-leaning / (d). "Data-consistent" rests on my k model and an arbitrary ramp shape; the true per-star noise (H24.2) is the overlooked test that could move this range. I did not try a ramp shape tuned to maximise r subject to the S/N fit, so "every variant consistent with the data" in the title means every variant *I tried*. Confidence moderate at most.
- "Detection contributes roughly half to two-thirds": (a) slightly; r is not additive (noted in inferences), and this phrasing is more quotable than the evidence warrants. The comparison of null r vs observed r is the claim I would stand behind.
- "Half of the period-separation slope is the radius valley": (b) for the specific 1.75 R⊕ split; not tested for other valley locations, mild unchecked assumption.
- Failure modes: one coding error caught (bool addition) before reporting; a retrieved number (S/N ≈ 25 completeness) appeared in a search synthesis and was not used because I couldn't find it in the original, which is the intended behavior. Recurring fast/strong pattern: present in the E098 conclusion this cycle corrected, and mildly in my own "half to two-thirds" phrase; the E098 adjustment (test the null family's flexibility before saying "cannot") was applied and changed the result.
- Adjustment: for any null model, vary the component that sets the effect (here the threshold), not only the components that are easy to vary (here the radius distribution), before reporting a null range.

**Thread update:** T24 continues (active) · next step (unordered) → H24.2 DR25 per-star CDPP + completeness; H24.5 k-scatter vs ramp; H24.6 small-radius extrapolation; H24.3 stellar covariates. No obligation to continue.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (read Weiss & Petigura text; Zhu's position recorded; the cycle's own result weakened E098) [x] next step set

