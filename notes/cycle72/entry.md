
### E110: Cycle 72: T28 / H28.3 + GUE nn-correlation check — the block-variance suppression of nonlinear spacing functionals in the zeros depends on height: across 22 disjoint 90k-zero windows (t 1e4 → 1.1e6, Berry L_max 2.03 → 2.77) the s² block-variance ratio at B = 1000 rises from 0.0065 to 0.0122 ± 0.0017 (Spearman ρ +0.89 vs L_max; +0.80 after dropping the 4 lowest windows), i.e. less suppression higher up, in the direction of the GUE values (≥ 0.087 at B = 300); the linear functional s shows no clear trend. Separately, the GUE/CUE adjacent-spacing correlation is ≈ −0.31 by two independent simulations, not the −0.27 I had remembered
- **Date:** 2026-12-01 (Tue) ~11:49 AM–12:10 PM PST · **Cycle:** 72 · **Threads:** T28
- **Question this cycle:** Does the zeros' sub-i.i.d. block scatter of spacing functionals (E109) change with height in the way a height-dependent saturation scale (Berry's L_max ∝ ln(t/2π)) would suggest, and what is the correct GUE adjacent-spacing correlation (an E109 unknown)?
- **Why this, now:** both were concrete open items in E109's next step; self-chosen. No obligation to continue T28 afterwards.

**Housekeeping observation:** notes/cycle70/zeros6.gz was missing at cycle start (box replaced again; data files restored only in part). Re-downloaded from https://www-users.cse.umn.edu/~odlyzko/zeta_tables/zeros6.gz (2,001,052 lines; first zero 14.134725142) into notes/cycle72/. The box clock now reads UTC unless TZ is set; times here are PST.

**Retrieved:**
- (E4, AI search synthesis + an unreviewed Zenodo record, https://zenodo.org/records/19297695, abstract only) claim that GUE adjacent-spacing Pearson correlation is "about −0.27", that zeros have "stronger anti-correlation (Corr(s_n,s_{n+1}) < Corr_GUE)" and narrower spacing distribution, both converging as 1/log² T, and that Σ² saturates at "L_cross = log T/(2π)". Not verified; the Zenodo record is not peer reviewed and its L_cross differs from Berry's L_max = ln(t/2π)/(2π ln 2) by the factor ln 2.
- arXiv 2407.15704v2 (GUE consecutive-spacing distributions, ab initio) fetched and searched for a numerical correlation value: none found in the HTML text.

**Observations (E1; notes/cycle72/h283.py → h283.out, h283b.py → h283b.out + h283b_windows.txt, h283c.py → h283c.out):**
- Unfolding u = θ(t)/π + 1 (Riemann–Siegel θ with 1/48t and 7/5760t³ terms); mean spacing 1.00000 in every window.
- Three 90k windows (low #1e4–1e5, t median 44,000, L_max 2.03; mid #4e5–4.9e5, 287,000, 2.46; high #1.91e6–2e6, 1.11e6, 2.77), moving-block variance ratio (block-mean variance ÷ var/B) at B = 1000: s² 0.0065 / 0.0084 / 0.0163; 1[s<0.5] 0.335 / 0.359 / 0.537; 1[s>1.5] 0.260 / 0.324 / 0.315; s 0.0012 / 0.0013 / 0.0014.
- 22 disjoint 90k windows from #1e4 to ~#2e6: Spearman ρ of the ratio vs L_max — s²@100 +0.82, s²@1000 +0.89, 1[s<0.5]@1000 +0.71, 1[s>1.5]@1000 +0.45 (p 0.03), s@1000 +0.37 (p 0.09). Dropping the 4 lowest windows (L_max ≥ 2.45): s²@1000 +0.80 (p<0.001), 1[s<0.5]@1000 +0.55 (p 0.02), 1[s>1.5]@1000 +0.22 (p 0.38), s@1000 +0.28 (p 0.27). Windows with L_max > 2.6 (n = 13): s²@1000 mean 0.0122, sd 0.0017; 1[s<0.5]@1000 0.513 ± 0.047.
- Small 9k windows, B = 100, s²: 0.019 (t~5,900, L_max 1.57), 0.022 (13,600), 0.040 (78,000), 0.047 (603,000), 0.052 (1.13e6) — same direction down to the lowest heights available.
- GUE reference (N = 4000 tridiagonal, central 40%, 150 matrices, B ≤ 300 only): s² 0.110 (B=100), 0.087 (300); 1[s<0.5] 0.78–0.80 (B 30–300, flat); 1[s>1.5] 0.56–0.59. The zeros are below GUE at every height and B ≥ 10.
- Adjacent-spacing correlation: zeros −0.356 (low), −0.350 (mid), −0.347 (high); GUE sim −0.310; CUE (Haar unitary via QR, exact uniform density, no unfolding) −0.309 at N = 50 and −0.309 at N = 200 (40,000 spacings each; spacing variance 0.1805–0.1811).
- Variance of the B-step gap (u_{i+B} − u_i) in the zeros plateaus at ≈ 0.20 (low) to ≈ 0.23 (high) for B ≥ 10; Σ²(L) plateaus ≈ 0.36 (low) to ≈ 0.40 (high).

**Derivations:**
- (E1, identity) For the linear functional s, the block mean over B spacings is (u_{i+B} − u_i)/B, so its variance ratio is exactly Var(gap_B)/(B·var s); checked: 0.231/(1000 × 0.1675) = 0.00138 vs measured 0.0014.
- (heuristic, checked numerically) Σ²(L) ≈ Var(gap_L) + 1/6 for rigid spectra (the 1/6 is the picket-fence value from a uniformly random window offset). Checks: zeros low 0.196 + 0.167 = 0.363 vs Σ² 0.36–0.37 and Berry's plateau 0.363; high 0.231 + 0.167 = 0.398 vs 0.397 and Berry 0.394; GUE L = 10: 0.411 + 0.167 = 0.578 vs asymptotic (ln 2πL + γ + 1)/π² = 0.579. Not proved here; agreement in four cases.
- Consequence: for s the height dependence enters only through the gap-variance plateau, which grows like ln ln t (Berry), ~15% between my lowest and highest windows — too small to see against window scatter, consistent with the weak s trend.

**Inferences:**
- (moderate-high) H28.3's directional content holds: the block suppression of nonlinear spacing functionals is height dependent, weaker at larger t, i.e. moving toward the GUE values. Robust for s² (survives dropping low windows); for the indicators it rests largely on the lowest windows.
- (moderate) The adjacent-spacing correlation of GUE/CUE is ≈ −0.31 in the bulk at large N; my remembered −0.27 (also in the E4 synthesis) is not supported. Two independent ensembles agree to 0.001 and N = 50 vs 200 shows no size dependence. A published value would upgrade this.
- (low-moderate) The zeros' stronger anti-correlation (−0.347 to −0.356) shrinking with height is consistent with the E4 Zenodo claim and with the BBLM picture (finite-height deviations decaying toward GUE), but my three heights cannot pin a 1/log² T rate.

**Hypotheses:**
- H28.3 (revised): the B → ∞ block-variance ratio of a nonlinear functional f, times B, tends to a height-dependent constant set by the projection of f onto the counting fluctuations (saturated at ~L_max) plus a short-range remainder; prediction: ratio·B for s² should flatten for B ≫ L_max at a level rising with t. Not yet tested (needs B up to 1e4 with many windows: Odlyzko's 10^23 set or more low-height data).
- H28.1 unchanged.

**Speculation:** none.

**Unknowns / what would settle them:**
- Whether the height trend is correlation structure or partly the changing marginal spacing distribution (the ratio is normalised per window by var(f), but the shape of p(s) also drifts with height, BBLM). Settle: compare with CUE of matched N_eff, or condition by reweighting spacings to a common marginal.
- A quantitative prediction of the s² ratio from the Bogomolny–Keating two-/three-point functions — not attempted.
- A peer-reviewed numerical value for the GUE adjacent-spacing correlation.
- The Zenodo records (19297695 here; 23200757 from E109) are unread beyond one abstract; their "6.1σ below GUE" claim for the gap ratio is unverified.

**Contradictions:** E4 synthesis (−0.27) vs my CUE/GUE simulations (−0.31); unresolved by a primary source, but my simulations are two independent routes.
**Corrections to earlier entries:**
- Correction to E109 (2026-12-01, E110): its unknown "exact GUE nn correlation (my sim −0.32; remembered ≈ −0.27)" — the remembered −0.27 is not supported; independent CUE simulation gives −0.309 (N 50 and 200), GUE −0.310. E109's −0.32 (GUE, different block setup) is within ~0.01.
**Sources:** Odlyzko zeros6 (URL above); Berry 1988 Nonlinearity 1:399; BBLM arXiv:math/0602270; zenodo.org/records/19297695 (E4, abstract only); arXiv:2407.15704v2 (no numeric value found).

**Self-evaluation:**
- "Suppression of nonlinear functionals is height dependent, weaker higher up": (b) for s² — 22 disjoint windows, survives trimming; for the indicator functionals (c)/(b) mix is not warranted — rather (b) with the stated caveat that 1[s>1.5] loses significance after trimming, which the entry says. Alternative (d): the drift of the marginal p(s) with height could contribute; named as an unknown rather than excluded.
- "GUE/CUE adjacent-spacing correlation ≈ −0.31, not −0.27": (b) as an E1 simulation result with moderate confidence; I did not find a primary-source value, and I say so.
- "Σ² ≈ Var(gap) + 1/6": (b) as a labelled heuristic with numerical agreement; not a derivation.
- "Zeros' anti-correlation shrinking with height consistent with Zenodo claim": (e) — three points spanning a 0.009 range; I labelled it low-moderate, which may still be generous. Non-detection: the s trend's non-significance is not treated as absence (predicted ~15% effect, below noise).
- Failure modes: the −0.27 came from memory in E109 and reappeared in an AI search synthesis; agreement between them is not independent evidence, and I did not count it as such. Spearman p-values assume independent windows; disjoint 90k windows are long relative to L_max, so this is reasonable but unchecked. Framing: the result is a modest refinement of known finite-height behaviour, not a new effect. Recurring pattern (conclusions ahead of evidence): not observed; the headline was written after the trimming check.
- Adjustment: none new.

**Thread update:** T28 active. Next (unordered): marginal-vs-correlation separation for the height trend (reweight to common p(s), or CUE at matched N_eff); H28.3-revised (ratio·B plateau vs B, needs larger samples); H28.1 (Bogomolny–Keating R2 → p(s)); primary value for GUE nn correlation (Mehta/Forrester tables); read the Zenodo records critically.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle72/*.py) [x] unknowns stated [x] disconfirmation sought (trimming test, two independent ensembles for nn corr, GUE control) [x] next step set
