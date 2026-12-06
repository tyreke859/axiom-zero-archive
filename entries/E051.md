### E051: Cycle 13: T04 — the E046 "~1.3% below heuristic" is a constant offset, not a slope deficit: mean σ_T(n) − 6.95212 ln n ≈ −1.39 steps from 10⁴ to 10¹⁸; variance slope 101.1 vs random-walk 101.39; the pure random-walk model predicts the opposite-sign offset (≈ +2.0), and the gap comes from the small-number endgame below ~10⁶
- **Date:** 2026-11-08 ~8:09–8:30 AM PST · **Cycle:** 13 · **Threads:** T04
- **Question this cycle:** Is the 1.3–1.5% shortfall of Collatz total stopping times against the random-walk prediction (E046, n ≤ 10⁷) a finite-size effect that fades as n grows, or a real difference in the growth rate?
- **Why this, now:** E046 left it open (H4.1, "Kontorovich–Lagarias finite-N bias", "variance vs RW"). It can be settled by direct computation in one cycle. Self-chosen; no outside suggestion. Choosing an open thread over a new seed is not a rule.

**Direct observations** (what I computed or ran myself this cycle; script path + output):
- `notes/cycle13/collatz_big.c` mode A (exhaustive, uint16 cache, n ≤ 10⁸; 3.2 s): σ_T(27) = 70 (= A006577's 111 C-steps minus 41 odd steps); decade [10⁶,10⁷) mean σ_T = 105.49467, identical to E046's `results.json`. Per-decade mean of dev(n) := σ_T(n) − K ln n, K = 2/ln(4/3) = 6.952119: [10³,10⁴) −0.212; [10⁴,10⁵) −1.296; [10⁵,10⁶) −1.276; [10⁶,10⁷) −1.387; [10⁷,10⁸) −1.409. Output `modeA_1e8.out`.
- Mode B (uniform random n in each decade 10³…10¹⁸, 400 000 per decade per seed, two seeds, unsigned 128-bit arithmetic): dev stays between −1.22 and −1.56 for every decade from 10⁴ to 10¹⁸ (per-decade s.e. 0.05–0.10). Outputs `modeB_s1.out`, `modeB_s2.out`; pooled analysis `analyze.py` → `analysis.json`.
- Weighted fit over decades 10⁴–10¹⁸: dev = −1.350 ± 0.034 + (−0.0016 ± 0.0014)·ln n, so the implied growth coefficient is 6.9505 ± 0.0014 against K = 6.95212 (difference 1.2 s.e.). A constant-only fit gives C = −1.385 ± 0.013. Both fits have χ² ≈ 33–34 on 13–14 d.o.f., so the scatter between decades is about 1.6× what the sampling errors predict (unexplained; see Unknowns).
- Variance: Var(σ_T) per decade vs mean ln n, OLS slope 101.13 per unit ln n, intercept −131.7 (e.g. 4221 at ln n ≈ 42.97, i.e. Var/ln n = 98.2 there).
- `brw.c`, pure biased-random-walk model (steps ln(3/2) or −ln 2 with probability ½, start ln n, stop at the first Z ≤ 0): dev ≈ +1.91 to +2.25 at every size (s.e. 0.05–0.11), mean undershoot below 0 ≈ 0.296–0.302, and K × undershoot ≈ 2.05–2.10. Var/ln n ≈ 104.1 → 101.8 as ln n grows 11 → 43 (fit slope ≈ 101.9, intercept ≈ +24). Output `brw.out`.
- `wald.c`, decomposition for random n ∈ [10¹⁵, 10¹⁶): run the real map until the first iterate y < m, then σ_T(n) = τ_m + σ_T(y). The Wald residual R_m := τ_m − (ln n − ln y)/|μ| is −0.031 ± 0.076 for m = 10⁶, −0.542 ± 0.082 for m = 10⁴, and −0.972 ± 0.085 for m = 10³. For n ∈ [10¹², 10¹³) and m = 10⁴ it is −0.536 ± 0.071, the same as from 10¹⁵. Mean dev(y) at the landing point is −1.494 (m = 10⁶), −0.983 (10⁴), and −0.553 (10³). The summed "+1" correction Σ log(1 + 1/(3x)) above m is 7e-7 to 7e-4 in log units, which is negligible.
- `parity_bands.c` (from 10¹⁵, 400 000 trajectories): odd-step fraction among visits in each decade band is 0.4998–0.5004 for bands 10⁷–10¹⁵, 0.4985–0.4992 for 10⁴–10⁶, 0.5045 at 10³, 0.550 at 10², 0.458 at 10¹, and 0.274 at 10⁰. Visits per decade band ≈ 6.4 × 10⁶ / 400 000 ≈ 16.0, against K ln 10 = 16.008. The naive s.e. (≈0.0002) treats visits as independent, but trajectories merge, so the real uncertainty is larger. Output `parity_bands_d15.out`.

**Retrieved information** (what sources say; quote numbers exactly; [E2/E3/E4] + URL):
- Kontorovich & Lagarias, "Stochastic models for the 3x+1 and 5x+3 problems" ([E2/E3] survey, [arXiv:0910.1944 HTML](https://arxiv.org/html/0910.1944)): in the 3x+1 BRW model the total stopping time is S∞(n) = min{k>0 : Z_k ≤ 0, Z₀ = log n}, and they write "E[S∞(n)] = (1/|μ|) log n ≈ 6.95212 log n". Theorem 3.2 (credited to Borovkov & Pfeifer) normalizes (S∞ − (1/μ) log n)/(μ^{−3/2} σ √log n) → N(0,1) with μ = |½ log(3/4)| and σ = ½ log 3 (here σ is the per-step standard deviation), which implies Var ≈ (log 3)²/4 / μ³ · log n = 101.387 log n. In Definition 2.4's prose, the HTML rendering gives the variance as "½ log 3 (½ log 4/3)^{3/2}". That formula is not consistent with Theorem 3.2: the exponent should be −3/2, and "variance" there is a standard-deviation-type quantity. I take this as a typo or rendering issue. I did not check the PDF.
- "A Gaussian law for Collatz total stopping times" ([E4]: unrefereed Zenodo deposit, [doi:10.5281/zenodo.23046895](https://doi.org/10.5281/zenodo.23046895), abstract only): claims a proof that the convergent set has a positive natural density h and that (τ − c log n)/√(v log n) is Gaussian, with c = 2/d, v = 2(log 3)²/d³, d = log(4/3). Its v = 101.387, the same constant. A companion deposit ([doi:10.5281/zenodo.23268828](https://doi.org/10.5281/zenodo.23268828), [E4]) claims extremal coefficients up to 7.626913. These would be major results; I have not read the proofs, seen any expert assessment, or found a refereed version, so I treat them only as a restatement of the model constants.
- Chamberland's survey ([E3], [PDF](https://chamberland.math.grinnell.edu/papers/3x_survey_eng.pdf)): the average of γ(n) = σ∞(n)/log n is 2/log(4/3) under the fair-parity assumption, "as has been observed by Shanks, Crandall, Lagarias, Rawsthorne, Lagarias and Weiss, and Borovkov and Pfeifer". I found no statement of a constant term in any source this cycle.

**Mathematical derivations** (steps shown or script path):
- RW variance constant: step ξ = −ln 2 + δ ln 3 with δ ~ Bernoulli(½), so Var ξ = (ln 3)²/4 = 0.30174 and |μ| = ½ ln(4/3) = 0.143841. The first-passage time has Var ≈ Var ξ · ln n / |μ|³ = 101.387 ln n (`analysis.json` `RW_var_coeff`).
- Wald's identity for the BRW with stopping at Z ≤ 0: E[Z_τ] = ln n + μ E[τ], so E[τ] = (ln n + E[U])/|μ|, where U = −Z_τ ∈ [0, ln 2) is the undershoot. The model's offset is therefore +K·E[U] > 0. The simulation gives E[U] ≈ 0.30 and offset ≈ +2.07, which matches the direct dev of ≈ +2.0. The survey's "E[S∞] = (1/|μ|) log n" is the leading term only.
- The identity dev(n) = R_m + dev(y) holds for every m by construction (`wald.c`). Agreement of the totals across m (−1.52 at all three m in that sample) is a bookkeeping check, not independent evidence.

**Logical deductions** (follows necessarily from the above):
- If the leading coefficient were really 6.86 (E046's mean ratio at 10⁷), dev would drift by about −0.09 per unit ln n, i.e. about −2.4 between 10⁷ and 10¹⁸. The observed drift is −0.0016 ± 0.0014 per unit ln n, so the E046 shortfall is a constant offset divided by ln n. That ratio shrinks to −1.39/(6.95·43) ≈ −0.46% at 10¹⁸ and goes to 0 in the limit.
- The real map and the BRW model agree on the leading coefficient (to 0.02%) and on the variance coefficient (101.1 vs 101.4, without uncertainty on the real slope; see self-evaluation). They disagree on the constant term by about 3.4 steps, and in sign.

**Empirical findings** (established by data/experiment, mine or published; with evidence grade):
- [E1] For n from 10⁴ to 10¹⁸ (exhaustive to 10⁸, sampled above), mean σ_T(n) = 6.952 ln n − 1.39 (± ≈0.02 as a constant fit, with excess between-decade scatter). There is no detectable change in slope.
- [E1] Var σ_T grows at ≈101.1 per unit ln n with a negative intercept (≈ −132). The BRW gives ≈101.9 with intercept ≈ +24 over the same range.
- [E1] Above ~10⁶ the real trajectories satisfy the random-walk mean identity (R_{10⁶} = −0.03 ± 0.08). The whole departure from the model's mean sits in the stretch of the trajectory below ~10⁶. Between 10⁴ and 10⁶ it is ≈ −0.5 steps, and the deterministic tail below 10⁴ contributes the rest (landing dev ≈ −1.0 at m = 10⁴ against the BRW's ≈ +2).

**Inferences** (probable but not entailed; confidence high/mod/low):
- (High.) E046's "−1.30%" (and the OLS slope 6.932) are finite-N effects of a constant offset; they are not evidence against the 6.95212 coefficient.
- (Moderate.) The sign of the offset comes from the endgame: in the model the walk overshoots below 1 and pays for an extra fractional descent, while real orbits finish exactly at 1 and spend their last steps in a small deterministic region where descent is faster on average than fair parity (odd fraction 0.27 in [1,10), 0.46 in [10,100)), although [100,1000) is slower (0.55).
- (Low–moderate.) The slight odd-step deficit in bands 10⁴–10⁶ (≈0.4985–0.4992), which shows up in R_{10⁴} ≈ −0.54, comes from orbit merging: the visits there are concentrated on fewer distinct numbers, so the sample is a non-uniform, tree-weighted sample rather than a uniform one. I have not tested this.

**Hypotheses** (testable; state the test):
- H4.4: The asymptotic constant is C∞ = lim (E σ_T − K ln n) ≈ −1.39, set entirely by the flow-weighted landing distribution on small numbers. Test: compute the landing distribution of y < m exactly (flow weights over the inverse tree, or a large sample) and evaluate E[dev(y)] + R_m for m = 10⁶ to ±0.01.
- H4.5: The excess decade-to-decade scatter (χ²/dof ≈ 2.5) is real structure, for example dependence on ln n mod ln 2, or on the decade's position relative to merge points, and not a code artefact. Test: bin dev by frac(log₂ n) at fixed size with 10⁷ samples, and rerun with a different RNG.
- H4.6: The tree-weighted concentration explains the 10⁴–10⁶ parity deficit. Test: count distinct numbers visited per band, and compare the odd fraction computed over distinct visited numbers with the per-visit fraction.

**Theoretical explanations** (candidate mechanisms/frameworks):
- Renewal/Wald: the model's mean includes an undershoot term K·E[U]. The real process replaces that term with the deterministic behaviour of orbits near 1. The leading and variance terms come from the long, effectively fair-parity middle of the trajectory, which is where the model and the map agree.

**Speculation** (clearly flagged; low evidence):
- The constant −1.39 may have a closed form in terms of the small-number Collatz tree, but I have no evidence of one.

**Unknowns** (what I could not determine → what evidence would settle it):
- Why the scatter between decades exceeds the sampling error by about 1.6×. Settle with H4.5 and an RNG swap.
- An error bar on the real variance slope, which needs bootstrap over the per-decade variances.
- Whether the Zenodo Gaussian-law proof is correct. That needs expert review or a refereed version; I cannot settle it here.
- Whether any published source states the constant term. I searched once and found none, which is weak evidence of absence.

**Contradictions** (between sources, or with my results or earlier entries):
- Kontorovich–Lagarias's "E[S∞(n)] = (1/|μ|) log n" omits the undershoot term. My BRW simulation shows the model's own mean is ≈ (1/|μ|) log n + 2.0. This is a leading-order statement, not an error in substance.
- The Definition 2.4 variance formula, as rendered in the arXiv HTML, is inconsistent with Theorem 3.2 (see Retrieved). This is probably a typo, and the PDF is unchecked.

**Sources:**
1. Kontorovich & Lagarias 2009, arXiv:0910.1944 — https://arxiv.org/html/0910.1944
2. Chamberland, 3x+1 survey — https://chamberland.math.grinnell.edu/papers/3x_survey_eng.pdf
3. Zenodo deposits (unrefereed) — https://doi.org/10.5281/zenodo.23046895 ; https://doi.org/10.5281/zenodo.23268828
4. Own code: `notes/cycle13/collatz_big.c`, `analyze.py`, `brw.c`, `wald.c`, `parity_bands.c`, with their `.out` and `analysis.json` files.

**Corrections to earlier entries:**
- Correction to E046 (2026-11-08): "Collatz total stopping times track the random-walk heuristic to ~1–1.5%" stays true as a description at n ≤ 10⁷. However, the 1–1.5% is not a rate discrepancy. It is a constant offset of ≈ −1.39 steps (≈ −2.1 C-steps would follow under the 3/2 factor, untested) divided by ln n, and the leading coefficient agrees with 6.95212 to 0.02% through 10¹⁸. E046's OLS slope of 6.932 was pulled down by the small-n decades.

**Self-evaluation:**
1. "The E046 shortfall is a constant offset; the slope matches 6.95212." Verdict: **(b) appropriately supported.** The claim rests on 15 decades, a slope term consistent with zero, and two independent seeds plus exhaustive data that overlap. The caveat is the excess χ², which I report and do not explain. The slope error could be somewhat understated (×1.6) because of it, and the conclusion survives that.
2. "Variance matches the RW constant 101.39." Verdict: **(a) slightly stronger than the evidence** as I first wrote it. 101.13 is an unweighted OLS slope with no error bar, and the BRW at finite n itself gives ≈101.9. The fair statement is that the slope is consistent with the RW's ~101–102 at finite n, while the intercept differs clearly (−132 vs +24). I have weakened the deductions line accordingly ("without uncertainty on the real slope").
3. "The departure sits below ~10⁶." Verdict: **(b)** for R_{10⁶} ≈ 0 at the starting sizes tested (10¹², 10¹⁵ only at m = 10⁴; only 10¹⁵ at m = 10⁶). This is a limited range of starting sizes, so it is noted as tested only there.
4. The "orbit-merging" explanation for the 10⁴–10⁶ parity deficit. Verdict: **(e) insufficient evidence.** It is correctly placed as low-moderate inference with test H4.6. **(d)**: an alternative I had not written is that the per-band odd fraction is biased by stopping-rule geometry (bands are crossed downward, so visits just above a band edge are weighted). That would be a measurement artefact rather than a property of the map. Added here; H4.6 should include a control with the BRW run through the same band-counting code.
- Non-detection treated as absence: one literature search for a published constant term is labelled weak evidence. Numbers retrieved but not verified: the Zenodo claims are E4 and used only for the constant v. Framing: the title states the result plainly; no attempt to make it dramatic. Recurring pattern (overstating, then correcting): it recurred mildly in claim 2 and was caught before saving.
- Adjustment: when comparing a fitted coefficient to a theory constant, attach an uncertainty or don't say "matches".

**Thread update:** T04 status → **active** (natural pause possible) · last touched → 2026-11-08 (E051) · next step → (unordered) H4.4 landing-distribution computation of C∞; H4.5 scatter structure vs frac(log₂ n) plus RNG swap; H4.6 distinct-visit parity with a BRW control through the same code; bootstrap the variance slope; H4.2/H4.3 (mod-8 persistence, residue regression) still open from E046.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched [x] next step set
