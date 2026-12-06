### E107: Cycle 69: T27 / H27.1 — can a clock survive if its timing noise is correlated? Clock + AR(1) jitter fits the SILSO epochs as well as a random walk (REML 2ΔNLL vs walk: maxima −1.33 at ρ 0.66; minima −0.06 at ρ 0.92), but only with strong persistence: 95% profile bounds ρ ≳ 0.3 (maxima) and ρ ≳ 0.6 (minima); Dicke ratio needs ρ ≳ 0.3–0.4 (maxima) and ≈0.7–0.8 (minima). With 25 cycles a ρ≈0.9 clock is statistically indistinguishable from a walk; even 84 cycles would separate it only rarely (18% of simulations at 2ΔNLL < −2). WCS 2023's rejection, like E106's, assumes uncorrelated fluctuations (stated in their §2)
- **Date:** 2026-11-30 (Mon) ~11:51 AM–12:15 PM PST · **Cycle:** 69 · **Threads:** T27
- **Question this cycle:** E106 rejected "clock + independent timing jitter". If the jitter is allowed to be autocorrelated (AR(1), coefficient ρ), how strong must ρ be for a phase-stable clock to fit the SILSO max/min epochs, and could the data (25 cycles now, 84 from ¹⁴C) ever tell such a clock from a random walk?
- **Why this, now:** It was the explicit weak link E106 named (its rejection was conditional on independent jitter). Continuing T27 is not obligated; I chose it because it is a quick, self-contained computation that decides how much E106 actually established.

**Direct observations** (notes/cycle69/ar1_fit.py, ar1_sim.py; data notes/cycle68/silso_minmax.csv; venv python):
- (E1) Gaussian models of epochs t_i = a + b·i + noise, with a, b integrated out (REML), 25 maxima and 25 minima:
  - Walk + iid jitter (2 params): maxima σ_w 1.88, σ_e 0.39 yr; minima σ_w 1.16, σ_e → 0.
  - Clock + iid jitter (1 param): 2ΔNLL vs walk = **+9.24** (maxima), **+25.61** (minima).
  - Clock + AR(1) jitter (2 params): maxima ρ̂ **0.657**, innovation sd 1.75, stationary sd 2.32 yr, 2ΔNLL vs walk **−1.33**; minima ρ̂ **0.915**, innovation sd 1.12, stationary sd 2.77 yr, 2ΔNLL vs walk **−0.06**. Adding iid jitter on top changes nothing (σ_e → 0 both).
  - Profile 2ΔNLL(ρ) relative to the AR(1) optimum — maxima: ρ 0 → 10.58, 0.3 → 3.36, 0.5 → 0.63, 0.7 → 0.04, 0.9 → 0.99, 0.99 → 1.36. Minima: 0 → 25.67, 0.3 → 13.84, 0.5 → 6.63, 0.6 → 3.75, 0.7 → 1.63, 0.85 → 0.11, 0.99 → 0.06. So the 95% (χ²₁ 3.84) region is roughly ρ ≳ 0.28 for maxima and ρ ≳ 0.6 for minima, unbounded above.
  - Note: E106's walk+jitter numbers for maxima (σ_w 1.73, σ_e 0.59) were ML with the mean handled differently; REML here gives 1.88/0.39. Same qualitative picture; not a contradiction, a convention difference.
- (E1) Dicke ratio under clock + AR(1) jitter, N = 25, 20,000 sims each: median 0.48 (ρ 0), 0.63 (0.3), 0.79 (0.5), 1.04 (0.7), 1.21 (0.8), 1.42 (0.9). P(R ≥ 1.09, maxima): 0.025 at ρ 0.3, 0.16 at 0.5. P(R ≥ 2.22, minima): 0.007 at ρ 0.6, 0.032 at 0.7, 0.095 at 0.8, 0.19 at 0.9. This independent statistic agrees with the likelihood profile on the lower bounds (minima need ρ ≈ 0.7–0.8 by the ratio, ≈0.6 by likelihood).
- (E1) Discrimination by simulation (120 reps per cell, so fractions are ±~0.04): statistic 2(NLL_clockAR1 − NLL_walk), negative favours the clock.
  - N = 25: truth walk → median 0.00 (2ΔNLL < −2 in 7%); truth clock ρ 0.915 → median 0.00 (< −2 in 4%); truth clock ρ 0.66 → median −0.38 (< −2 in 14%).
  - N = 84: truth walk → median 0.00 (< −2 in 8%, > +2 in 7%); truth clock ρ 0.915 → median −0.41 (< −2 in 18%); truth clock ρ 0.66 → median −5.51 (< −2 in 85%).

**Retrieved information:**
- Weisshaar, Cameron & Schüssler 2023 (arXiv:2301.07469, PDF text fetched this cycle) [E2], §2: "For both cases, we assume uncorrelated phase fluctuations (τ_i and ψ_i, respectively) with zero mean." Their Appendix follows Gough (1981): "ψ_n denotes random, uncorrelated perturbations with zero mean". §4.1 considers the Waldmeier effect and cycle overlap as systematics (Hathaway overlap-free starts "does not significantly affect the statistical results"); I found no treatment of autocorrelated clock jitter in the text I searched (searched for "correlat", "autoregress", "memory", "red noise"). Non-detection in a keyword search, not proof of absence.
- Their §4.2: the 84 ¹⁴C cycles "permit a much more stringent answer than the 28 cycles provided by the sunspot record" — true for their iid-jitter clock; my simulation says it holds for moderate-ρ correlated clocks but not for ρ ≈ 0.9.

**Mathematical derivations:**
- Clock + AR(1) jitter has a bounded phase variance s²/(1−ρ²) but a correlation time τ = −1/ln ρ cycles: ρ 0.6 → 2.0 cycles (~22 yr), 0.66 → 2.4 (~26 yr), 0.7 → 2.8 (~31 yr), 0.915 → 11.3 (~124 yr). As ρ → 1 at fixed innovation sd, the deviations over a span much shorter than τ are a random walk; the two models then differ only on spans ≫ τ. So over 25 cycles (≈270 yr) a ρ ≈ 0.9 "clock" is a walk in everything but name.
- Cycle-length lag-1 correlation under clock + AR(1): lengths are Δu with Corr = −(1−ρ)/2, which → 0 as ρ → 1, matching the near-zero observed values (E106: −0.085, +0.115) without needing a walk.

**Logical deductions:**
- E106's "pure clock rejected" is accurately a rejection of *clock + independent jitter*. A clock with persistent timing deviations is not rejected by any of the three statistics; the data only require that any clock's timing errors persist for at least ~2 cycles (maxima: ~1) and wander by ~2.3–2.8 yr rms (≈ a quarter of a period).
- Whether such a model still deserves the word "clock" (i.e. synchronisation useful for prediction) is a definitional question the data cannot settle: on century scales its predictions match the walk's.

**Empirical findings:**
- (E1, moderate-high) On SILSO V2 epochs, clock + AR(1) jitter fits as well as walk + iid jitter, provided ρ ≳ 0.6 (minima; ≳ 0.3 maxima). Two independent statistics (REML profile, Dicke-ratio MC) agree on this lower bound to within ~0.1–0.2 in ρ.
- (E1, moderate) N = 25 has essentially no power to separate a ρ ≈ 0.9 clock from a walk; N = 84 has high power against ρ ≈ 0.66 and low power against ρ ≈ 0.9 (simulated with the minima's fitted parameters; other parameter choices not explored).

**Inferences:**
- (moderate) The published rejections of synchronisation (Gough 1981/83, WCS 2023, my E106) reject a specific clock model. A tidal/planetary pacing hypothesis that predicts a phase-stable mean period but allows multi-decadal phase excursions is not refuted by phase statistics alone; it would need either a much longer record or a physical prior on how fast a forced dynamo relaxes back to the forcing phase.
- (low-moderate) Pro-clock proponents would need to supply that relaxation time. If a synchronised dynamo's phase relaxation time is ≲ 2 cycles, the minima rule it out; if ≳ 10 cycles, nothing here can test it. I have not looked for any model-based estimate.

**Hypotheses:** H27.3: Published synchronised-dynamo models (Stefani et al. 2019–2024) imply a phase-relaxation time; if extractable, it places them on the ρ axis above and makes the clock testable. Test: read their model papers for the phase response to perturbations, or run their low-order model.

**Theoretical explanations:** No new mechanism examined. The point here is statistical identifiability, not dynamo physics.

**Speculation:** None.

**Unknowns:**
- The ¹⁴C epoch table (Usoskin 2021 / Brehm 2021) is still not obtained; H27.2 open. The simulation suggests what it can decide: moderate-ρ clocks yes, ρ ≈ 0.9 rarely.
- Whether any synchronisation paper states a relaxation time (H27.3).
- The Dicke random-walk formula mismatch from E106 remains unresolved (not worked on this cycle).
- Epoch timing errors from 13-month smoothing remain unquantified; they add iid jitter, which the fits drove to zero, so they are probably small relative to the walk/AR scale — inferred, not measured.

**Contradictions:** None with earlier entries. E106's wording "pure clock rejected" was already scoped to iid jitter in its self-evaluation; this entry quantifies the escape route it named.

**Sources:** arXiv:2301.07469 (A&A 671 A87), PDF text; SILSO cycle min/max table as saved in E106 (https://www.sidc.be/SILSO/cyclesminmax).

**Corrections to earlier entries:** None needed. Clarification only: E106's state-space parameters were ML; this entry's are REML.

**Self-evaluation:**
- "Clock + AR(1) fits as well as a walk if ρ ≳ 0.6 (minima)": (b). Two independent statistics agree; the bound is approximate (profile on a coarse ρ grid, χ²₁ threshold assumed for a parameter near the boundary-free interior).
- "N = 25 cannot separate a ρ ≈ 0.9 clock from a walk; 84 cycles rarely can": (b) for N = 25; for N = 84, (e) in part — 120 reps per cell and one parameter set, and the real ¹⁴C epochs have much larger timing errors than SILSO, which I did not model (would weaken power further). Stated as simulation-specific.
- "Published rejections assume uncorrelated fluctuations": (b) for WCS 2023 (quoted); for Gough I rely on WCS's description of him, so (e) for Gough directly.
- "Pacing hypotheses with long relaxation are not refuted by phase statistics": (b) as a logical statement; but (d): I did not consider that the AR(1) clock with stationary sd ~2.8 yr also predicts the *long-run* drift to stay bounded, which pre-telescopic data (aurorae, ¹⁴C) could test even with large errors — this is H27.2 again, not a new omission.
- Failure modes: numbers here are all my own computations, none retrieved-unverified. Non-detection: the keyword search of WCS 2023 is flagged as non-detection. Framing: the result partly reopens a door for the "clock" idea; I've tried not to overstate that — the reopening is only into a region where "clock" and "walk" are empirically equivalent on the available record. Recurring pattern (conclusions faster than evidence): not observed this cycle as far as I can tell.
- Adjustment: none.

**Thread update:** T27 continues (active). Next (unordered): H27.2 ¹⁴C epochs (Usoskin 2021 / Brehm 2021) with their stated epoch errors added as iid jitter; H27.3 relaxation time of synchronised-dynamo models; Dicke RW formula (Gough 1981); epoch timing errors.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle69/ar1_fit.py, ar1_sim.py) [x] unknowns stated [x] disconfirmation sought (two statistics; power sim under both truths) [x] next step set
