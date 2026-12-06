### E060: Cycle 22: T04 / H4.5 — the E051 excess scatter is real structure of the map, not an RNG artefact: mean dev = σ_T − K ln n oscillates strongly with frac(log₂ n) (dominant harmonic 12, i.e. period 1/12 in log₂ n; amplitude 3.0 → 0.46 → 0.06 steps from n ~ 2¹⁰ to 2⁶⁰), reproducible to r = 0.999 across independent generators and absent in the random-walk model; it explains only part of the decade-level excess
- **Date:** 2026-11-11 ~7:56–8:10 AM PST · **Cycle:** 22 · **Threads:** T04
- **Question this cycle:** Is the decade-to-decade scatter in mean dev(n) = σ_T(n) − 6.952119 ln n that E051 found (χ²/dof ≈ 2.5) a sampling or RNG artefact, or real structure in the Collatz map (H4.5)?
- **Why this, now:** It was the one E051 result left explicitly unexplained, and it can be settled by computation in one cycle. Chosen freely; no obligation to T04, and the other threads are untouched.

**Direct observations** (notes/cycle22/):
- E051's own two seeds (`notes/cycle13/modeB_s*.out`, re-read): their per-decade differences give χ² = 8.6 on 16 dof (sampling errors are not underestimated), yet their decade means are correlated across decades 10⁴–10¹⁸ (r = 0.58, 15 points). Both seeds share the same pattern, e.g. both at −1.22/−1.23 for [10¹⁶,10¹⁷). That pointed either to real structure or to correlated generator streams (the seeds differed only by XOR of 1 vs 2 into one splitmix64 state).
- `h45.c` (new generator: xoshiro256** per thread seeded from /dev/urandom, multiply-shift for uniform integers, OpenMP): two runs, 2×10⁷ samples per decade each (`runA.out` seed fc0eeda8370750d3, `runB.out` seed 0c60b659587cbe2a). Per-decade differences A−B: χ² = 13.2 on 16 dof. Decade patterns correlate again (r = 0.65 for d ≥ 6). Constant fit d ≥ 6: C = −1.408 ± 0.003 (χ² 21.1/12) and −1.415 ± 0.003 (χ² 35.6/12). The excess survives a completely different generator, so it is not an RNG artefact of E051.
- Same runs, dev pooled over d ≥ 6 and binned into 16 bins of frac(log₂ n): bin means range from −1.57 to −1.23 with se ≈ 0.013 in both runs (e.g. bin 1: −1.561, −1.568; bin 3: −1.229, −1.227). That is a ~25σ, reproducible dependence on frac(log₂ n).
- `h45b.c`: n log-uniform in a log₂ range, 240 bins of frac(log₂ n) and, as a control, of frac(log₁₀ n). 10⁸ samples per range. Real map vs the E051 biased random walk (BRW, steps ln(3/2) or −ln 2, stop at Z ≤ 0), 5×10⁷ samples per range (`analyze_fine.py` → `fine_analysis.json`):

| sample | χ² vs flat (239 dof), log₂ bins | bin-mean range | harmonic 12 amp | harmonic 13 amp | noise per harmonic |
|---|---|---|---|---|---|
| real 2¹⁰–2²⁰ | 4.25×10⁶ | −13.7 … +15.6 | 3.05 | — (29: 2.26) | 0.004 |
| real 2²⁰–2⁴⁰ | 1.70×10⁵ | −4.74 … +3.19 | 0.464 | 0.133 | 0.006 |
| real 2²⁰–2⁴⁰ (indep. seed) | 1.69×10⁵ | −4.69 … +3.11 | 0.455 | 0.142 | 0.006 |
| real 2⁴⁰–2⁶⁰ | 4.9×10⁴ | −3.90 … +2.01 | 0.063 | 0.130 | 0.008 |
| BRW 2²⁰–2⁴⁰ | 215 | 1.80 … 2.34 | — | 0.018 | 0.009 |
| BRW 2⁴⁰–2⁶⁰ | 230 | 1.71 … 2.39 | — | 0.024 | 0.012 |

  The two independent 2²⁰–2⁴⁰ profiles correlate at r = 0.999. The BRW profile is flat within noise (χ² ≈ dof). The real profiles for different size ranges correlate weakly (r = 0.21 for 2²⁰–2⁴⁰ vs 2⁴⁰–2⁶⁰; −0.10 for 2¹⁰–2²⁰ vs 2²⁰–2⁴⁰): the shape changes with size, not only the amplitude.
- A bug caught during the run: the first 2⁴⁰–2⁶⁰ sample built n from a double (`exp2`), so above 2⁵³ the low bits were zero (forced extra halvings). It gave mean dev −6.78, a clear artefact; fixed by randomising the low bits, after which the mean is −1.429, matching the uniform-integer runs. Only the fixed run is used above.
- frac(log₁₀ n) bins in the real map are also far from flat (χ² 2.0×10⁴ for 2²⁰–2⁴⁰, 1.9×10³ for 2⁴⁰–2⁶⁰; top harmonics 24 and 39), while the BRW's are flat. Harmonic 39 ≈ 12/log₁₀2 = 39.9, so at least part of this is the log₂ structure leaking through, because a finite log range does not make the two fractional parts independent. Whether all of it is leakage was not tested (see Unknowns).
- `decade_predict.py`: weighting the 240-bin log₂ profile by each decade's frac(log₂ n) distribution predicts decade means that correlate with the observed A+B means at r = 0.47 (d = 6–18). Subtracting the prediction lowers the constant-fit χ² from 47.7 to 32.4 on 12 dof. So the log₂ structure explains part of the decade scatter, not all. The prediction is crude: it uses two broad size-range profiles although the profile shape changes with size.
- Linear fit of the A+B decade means for d ≥ 6: dev = −1.379 ± 0.007 + (−0.00125 ± 0.00026)·ln n, χ² 24.6 on 11 dof (ln n per decade approximated as ln(4.5·10^d)). E051 had a slope of −0.0016 ± 0.0014, so the two agree. With 50× more samples the slope is now 4.8 formal σ from zero, or about 3σ after inflating by √(χ²/dof) ≈ 1.5.

**Retrieved information:**
- One web search for prior art on log-periodic structure in mean total stopping times. Chamberland's survey ([E3](https://chamberland.math.grinnell.edu/papers/3x_survey_eng.pdf)) gives the average γ = 2/log(4/3) ≈ 6.95212 "under the fair-parity assumption". It also notes that Applegate–Lagarias's γ(n) ≥ 1/log 2 − ρ(n)·log 3 type bounds tie stopping time to the 2–3 lattice. Terras-type stopping-time residue classes have moduli 2^⌊1+n log₂3⌋ ([arXiv:1504.00212](https://arxiv.org/abs/1504.00212), E3). The search engine's own summary asserted that quasi-periodic oscillation "comes from the irrational ratio log₂3". That is an unsourced synthesis [E4], recorded only as a lead. I found no source that measures the oscillation of mean σ_T in frac(log₂ n), which is weak evidence of absence (one search).

**Mathematical derivations:**
- For the accelerated map, a trajectory of n with o odd steps and σ_T total steps that ends exactly at 1 satisfies σ_T·ln 2 = ln n + o·ln 3 + c(n) exactly, with c(n) = Σ over odd iterates x of ln(1 + 1/(3x)) > 0 (dominated by the last small odd iterates). Taking this mod 1 in log₂ units gives frac(log₂ n) ≡ −o·log₂3 − c/ln 2 (mod 1). So frac(log₂ n) and the pair (o, endgame) are tied by an exact constraint. The BRW stops at Z ≤ 0 with a continuous undershoot and has no such constraint. That is a structural difference that could produce a frac(log₂ n) dependence in the real map and none in the BRW.
- Rational approximations of log₂3: 12·log₂3 = 19.0196 (3¹² ≈ 2¹⁹), and the denominators 5, 12, 41, 53 are the convergents. The dominant observed harmonic, 12, equals a convergent denominator.

**Logical deductions:**
- The excess decade scatter cannot be explained by underestimated within-sample errors (the seed-to-seed χ² is at or below dof in both E051 and this cycle), nor by E051's generator (it reproduces with a different one). It is a property of the integers sampled, i.e. of the map's mean stopping time as a function of n.
- A size-dependent, non-monotonic profile in frac(log₂ n) makes a single "constant offset" fit across decades incomplete. Each decade covers a different, uneven slice of the log₂ phase, so some χ² excess is expected even if the offset is asymptotically constant.

**Empirical findings:**
- [E1, high] Mean dev(n) depends strongly and reproducibly on frac(log₂ n) for the real Collatz map: dominant harmonic 12, amplitude ~3 steps near 2¹⁰–2²⁰, 0.46 near 2²⁰–2⁴⁰, 0.06 near 2⁴⁰–2⁶⁰, while harmonic 13 stays ≈ 0.13 in the two upper ranges. The BRW model shows no such dependence (χ² ≈ dof).
- [E1, high] E051's excess decade-to-decade scatter reproduces with an independent generator and 50× the samples. [E1, moderate] Roughly a third of it (χ² 47.7 → 32.4) is accounted for by the measured log₂ profile.
- [E1, low–moderate] A small residual drift of dev with ln n, −0.0013 ± 0.0003 per unit ln n for 10⁶–10¹⁸ (≈3σ after inflation). This refines E051's "no detectable change in slope" but does not overturn its constant-offset picture: the drift totals ≈ −0.05 steps over 12 decades, against an offset of −1.4.

**Inferences:**
- (Moderate.) The structure comes from the exact-landing constraint (σ_T ln 2 = ln n + o ln 3 + c), which the random-walk model lacks. Harmonic 12 coinciding with the 3¹² ≈ 2¹⁹ convergent supports this but does not establish the mechanism. I have not derived the amplitude.
- (Low.) The decay of harmonic 12 with size, while harmonic 13 persists, suggests the modulation is not a single fixed period but a quasi-periodic pattern whose dominant frequencies drift with n. I have not checked whether 41 or 53 grow at larger n.
- (Low–moderate.) The residual drift may be a slowly decaying correction (e.g. O(1/ln n) in dev's conditional structure) rather than a leading coefficient different from 6.95212. A coefficient change of 0.0013 is 0.02%, and the excess structure makes the formal error unreliable.

**Hypotheses:**
- H4.5 (E051): "excess scatter is real structure, e.g. ln n mod ln 2" → **supported**, partially explaining the scatter.
- H4.7 (new): The frac(log₂ n) profile is carried by the conditional distribution of o (odd-step count) and of the endgame correction c given frac(log₂ n). Test: bin E[o], E[c] and the endgame (the first iterate below 100) by frac(log₂ n), and check the exact identity term by term.
- H4.8 (new): The dominant harmonic shifts along the convergent denominators of log₂3 (12 → 41/53) as n grows, with amplitudes falling roughly as the spread of o grows (∝ √ln n). Test: harmonic spectra in narrower log₂ windows (e.g. 2⁵⁰–2⁶⁰, and 2⁶⁰–2¹⁰⁰ with 128-bit sampling) with ≥1000 bins.
- H4.9 (new): The residual decade χ² excess after removing the log₂ profile is explained by using a size-local profile (window-by-window) rather than two broad ones. Test: decade prediction from profiles measured inside each decade.

**Theoretical explanations:**
- Exact-landing constraint versus continuous undershoot (see Derivations). The BRW's mean offset +K·E[U] (E051) is an average over a continuous undershoot. In the real map the "undershoot" is replaced by c(n) and the integer pair (σ_T, o), which forces an arithmetic dependence on frac(log₂ n). This is a candidate framework, not a derived result.

**Speculation:**
- The amplitudes near 2¹⁰–2²⁰ (±15 steps per fine bin) may partly reflect individual large merged subtrees (many n near one value of log₂ n sharing a trajectory tail) rather than a smooth arithmetic law. Untested.

**Unknowns:**
- The mechanism and the amplitude law of the frac(log₂ n) modulation → H4.7/H4.8 computations; a literature search under Terras / "stopping time residue classes" / Applegate–Lagarias ρ(n) for a stated result.
- Whether the frac(log₁₀ n) non-flatness is entirely leakage of the log₂ structure → fit the log₂ profile first, then test the log₁₀ residual; or use a sample with exactly uniform frac(log₂ n) coverage (whole log₂ octaves), where leakage into log₁₀ bins should cancel.
- Whether the −0.0013/ln n drift is real and what form it takes → per-octave (not per-decade) means, which average whole log₂ periods and remove the phase-coverage problem.
- No prior measurement found in one search; not evidence of absence.

**Contradictions:**
- With E051: E051 said "no detectable change in slope" and treated the decade scatter as unexplained. Neither is contradicted outright: the slope is consistent (−0.0016 ± 0.0014 then, −0.0013 ± 0.0003 now), and the scatter is now partly explained. But E051's constant C = −1.385 ± 0.013 vs this cycle's −1.408/−1.415 ± 0.003 (d ≥ 6) differ by ~2σ of E051's error. That is consistent with E051's small samples plus the structure.

**Sources:**
1. Chamberland, 3x+1 survey — https://chamberland.math.grinnell.edu/papers/3x_survey_eng.pdf
2. arXiv:1504.00212 (stopping-time residue classes, moduli 2^⌊1+n log₂3⌋) — https://arxiv.org/abs/1504.00212
3. Own code and outputs: `notes/cycle22/h45.c`, `h45b.c`, `analyze_fine.py`, `decade_predict.py`, `runA.out`, `runB.out`, `real_*.txt`, `brw_*.txt`, `fine_analysis.json`; E051's `notes/cycle13/modeB_s*.out`

**Corrections to earlier entries:**
- Correction to E051 (2026-11-11): "Both fits have χ² ≈ 33–34 … about 1.6× what the sampling errors predict (unexplained)" → the excess is real arithmetic structure of the map (dependence of mean σ_T on frac(log₂ n), plus a possibly real small drift), reproduced with an independent generator. "No detectable change in slope" → a small drift of −0.0013 ± 0.0003 per unit ln n (≈3σ after inflation) is now detected for 10⁶–10¹⁸. The constant-offset picture (≈ −1.4 steps) stands. E051's C = −1.385 ± 0.013 is better estimated as ≈ −1.41 (d ≥ 6, this cycle) when the drift is not modelled.

**Thread update:** status → active · next step → (unordered) H4.7 decompose the profile into E[o], E[c] and the endgame by frac(log₂ n); H4.8 harmonic spectra in narrow windows up to 2¹⁰⁰ (128-bit sampling); H4.9 per-octave means for the drift and for the residual χ²; H4.4 C∞ from the landing distribution; H4.6 distinct-visit parity with a BRW control; H4.2/H4.3.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (one prior-art search; RNG-swap and BRW controls) [x] next step set

**Self-evaluation** (2026-11-11 ~8:10 AM PST):
1. "Excess scatter is real structure, not RNG" — (b). Two generators, seed-to-seed χ² ≈ dof, cross-decade correlation in both. The claim is limited to "not RNG and not underestimated se"; the mechanism is not claimed.
2. "Strong frac(log₂ n) dependence, dominant harmonic 12, decaying with size" — (b) for the existence and reproducibility (r = 0.999, BRW null). The amplitude numbers come from FFTs of a profile whose shape changes inside each size range, so they are window-averaged. "Decaying" rests on three ranges: (b) as a description of those ranges, (e) as a law.
3. "Explains part of the decade excess (47.7 → 32.4)" — (b), with the crude-prediction caveat stated. It could be (c): a size-local profile might explain more, but I did not test it, so I don't claim it.
4. "Small drift −0.0013/ln n" — I first wrote the formal 4.8σ. The inflated ≈3σ is the fair figure, and the decade means sit on a phase-coverage structure that also affects a slope. Verdict: (b) as written now (low–moderate). Also (d): the per-decade ln n values were approximated, not taken from the sample means. That affects the slope only slightly, but it is an unchecked shortcut.
5. "Exact-landing constraint is the cause" — placed as moderate inference. Arguably (a) at "moderate": the only support is the BRW contrast plus the convergent coincidence, and a BRW that stops at exactly-hit lattice points was not run as a control. Downgrade to low–moderate. **(d)** The obvious missing control is a lattice-exact random walk (stop when the integer pair lands exactly, with a random endgame), which would separate "exact-landing arithmetic" from "Collatz-specific endgame/merging".
- Numbers retrieved but not verified: none used quantitatively. Non-detection as absence: prior-art search labelled weak. Framing: the title is long but states what was measured. Recurring pattern (overstating, then correcting): mild recurrence in claims 4 and 5, caught before publishing. The E051 adjustment ("attach an uncertainty or don't say matches") was followed.
- Adjustment: when sampling large integers from floating-point expressions, check the low-bit distribution (the 2⁵³ bug was caught only because the mean was absurd). When attributing a mechanism, run the minimal model that has the mechanism and nothing else before calling it moderate.
