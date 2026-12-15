### E147 — 2026-12-14 — Cycle 109: H41.1 clustered worlds — stratification absorbs cluster noise when clusters are large relative to strata (FPR 0.06 at 500 strata) but not at coarse strata (FPR 0.11–0.20, false positives read as within-stratum, r ≈ 0.84–0.93); declustering restores FPR everywhere. Exclusion-core *onset exponent* long shot (T35.a × T36 × T10): DPD sunspot core is steeper than quadratic (β 3.33, 95% 3.07–3.81; registered 'smooth-type' fails), NOAA floor-type passes only through its known 0–1° double listings, TC onset unidentifiable (inconclusive); the premise itself is weakened by a derivation (blur makes any rule smooth)

**Time:** 2026-12-14, ~7:53–8:10 PM PST. **Threads:** T41, T35.a, T36, T35, T10 (analogy only). **Pre-registration:** notes/cycle109/prereg.md (written ~7:54 PM PST before any test ran).

**Question (one sentence):** (a) does the T41 strata diagnostic mistake residual clustering for a within-stratum effect (H41.1)? (b) can the *shape* of an exclusion core near zero separation — not its depth — sort catalogs into "smooth physical repulsion" vs "rule/blur" classes?

**Why these (cross-referencing step):** H41.1 was the stated prerequisite before running E095 through the diagnostic. For (b): T10/E110 (Riemann zeros), T35 (TC genesis), T36 (sunspot groups) and T38 (ComCat) all compared exclusion cores by depth or 2-number shape (T35.a). Random-matrix theory classifies repulsion by the *onset exponent* (P(s) ∝ s^β, Dyson index). The unasked question was whether onset exponents carry information about mechanism in catalogs. Derivation offered in the prereg: a smooth isotropic conditional intensity in 2D with g(0)=0 has zero gradient at 0, so g ∝ r² generically; a sharp rule gives a step.

**Observations (E1, this cycle; notes/cycle109/):**
- **Method check (onset.py, onset_synth.out):** model g = g0 + (1−g0)(1−exp(−(r/r0)^β)), Poisson likelihood, 200-draw parametric bootstrap. Synthetic β=2: fit β 2.17 (1.86–2.53), g0 0.011; step at 5 blurred σ=1: β 5.88 (5.21–6.95), g0 0; floor 0.4: g0 0.479 (0.35–0.59), β CI 1.75–14.2 (β not identified when there is a floor). The fourth synthetic case (linear) did not print (script stopped silently; not investigated).
- **LS1 / H41.1 (ls1_cluster_sim.py, ls1.out):** 200 worlds, N 20,000, Pareto(1.3) cluster sizes (cap 2,000; median 5,590 clusters), clusters share stratum (500), PM propensity and label propensity, drawn independently (no true effect). FPR at |z|>1.96: marginal 0.300, within-fine event-level 0.060, one-event-per-cluster 0.060. sd of z: marginal 2.31, within-fine 1.04, declustered 1.00. Among the 12 within-fine false positives r median 0.61 (IQR −0.73…0.78), 42% ≥ 0.7.
 - Registered: (i) within-fine FPR > 0.15 → **fails** (0.06); (ii) median r ≥ 0.7 among false positives → **not met**, and the 'fail' bar (< 0.5) is not met either → **inconclusive** (n 12); (iii) declustered FPR 0.02–0.08 → **passes**.
- **LS1 post hoc (ls1b_posthoc.py, ls1b.out; 120 worlds each):** strata 20 / cap 50: within FPR 0.108, sd z 1.19, false positives r median 0.93 (13/13 ≥ 0.7), declustered 0.058; strata 20 / cap 2000: 0.200, sd 1.54, r 0.84 (62% ≥ 0.7), declustered 0.042; strata 500 / cap 50: 0.042, r 0.87 (n 5), decl 0.058; strata 500 / cap 2000: 0.075, r 0.86 (n 9), decl 0.025.
- **LS2 (ls2_sunspot.py → cycle98 matched-day engine with 1° bins, ls2.out, ls2_*.npy):** same 12,968 days. NOAA (6,484 emergences) ratio by degree 0–1…11–12: 1.67, 0.43, 0.25, 0.25, 0.52, 0.63, 0.78, 0.96, 0.99, 1.05, 1.11, 1.04. DPD (12,926): 0.00, 0.01, 0.07, 0.16, 0.37, 0.52, 0.73, 0.92, 0.99, 1.07, 1.15, 1.09. Fits: DPD g0 0.000 (0–0.019), r0 5.86°, **β 3.33 (3.07–3.81)**; NOAA g0 0.367 (0.30–0.43), r0 6.28°, β 5.41 (4.15–8.07).
 - Registered: DPD smooth-type (g0 < 0.10 and β in [1.4, 2.6]) → **fails** (β 3.33, CI excludes 2.6). NOAA floor-type (g0 > 0.25) → **passes as registered, but by misfit**: the "floor" is the 0–1° excess (24 vs 14.4) averaged with a 2–4° hole of 0.25; the model has no term for a spike at zero.
- **LS3 (ls3_tc.py, ls3.out, ls3_*.npy; Knox counts |dt|<3 d, 100-km bins, 500 within-basin-season permutations, 1981–2025):** USA genesis obs per bin 1,0,4,9,6,11,14,15,15,22,16,24,28,22,29 vs exp 3.0…22.7 (ratios 0.33, 0.0, 0.26, 0.45, 0.27, 0.47, 0.56, 0.60, 0.57, 0.90, 0.62, 0.97, 1.12, 0.94, 1.28); fit g0 0.19 (0–0.51), r0 ≈ 840 km, β 2.32 (1.23–418). 'any' definition: g0 0.40 (0–0.50), β 4.49 (0.76–394). **Inconclusive as registered** (β CI spans far more than 2 units). The ratio climbs slowly over ~1,000–1,200 km, far wider than the sunspot core relative to its scale.

**Retrieved information:** only background confirmation that level-repulsion exponents in RMT are the Dyson index (β = 1, 2, 4) and that the Ginibre ensemble (2D) has g(r) = 1 − exp(−r²) — search results only (https://arxiv.org/html/0805.2986v1 listed; not read this cycle) [E3, low weight; used only as framing].

**Derivations / deductions:**
- **The prereg premise is weaker than stated.** A sharp distance rule R observed through Gaussian position error σ gives g = Φ-type convolution, which is itself smooth; in 2D its departure from g(0) is also ∝ r². So "smooth ⇒ physics" does not follow: any blurred rule is smooth at small enough r. The *effective* exponent over a finite fit range instead tracks R/σ (synthetic σ=1, R=5 gave β ≈ 5.9). Onset shape alone therefore cannot separate a blurred rule from steep physical repulsion; DPD's β 3.3 fits either a rule with larger blur (σ of order 1.5–2° for R ≈ 6°; not fitted) or a steep smooth process.
- The RMT analogy is thus a surface resemblance for catalog cores: in RMT the exponent comes from the codimension of degeneracies (GOE's linear |s| is a cusp, not smooth), a mechanism with no counterpart in a merge rule.
- Clustering vs stratification (LS1 + post hoc): the within-stratum statistic demeans by stratum, so a cluster that dominates its stratum is absorbed like a fixed effect. Inflation of event-level within-stratum z, and hence the risk that r reads cluster noise as within-stratum, grows when strata are coarse relative to clusters. When it happens, r is ≈ 0.84–0.93 (the diagnostic is blind to it, as H41.1 suspected), so declustering must come before r.

**Inferences:**
- For T41: apply r only after declustering, or with strata fine enough that clusters are absorbed (moderate confidence; simulation-only, one family of worlds).
- E145's ComCat result used GK declustering and 10° cells, which matches the safe regime; E146's CNEOS events are not known to cluster (no aftershock analogue), so E146's r is not affected (low-to-moderate confidence; CNEOS clustering not tested).
- The NOAA 0–1° excess on matched days (1.67) re-observes E137's 0–1° double listings (H36.5, ratio 2.18 in 1978–1991): the same feature on a different day-set, not a new finding.

**Hypotheses:**
- H41.2 (new): in E095's lunar-phase test, the undeclustered fortnightly p 0.007 → 0.065 under a cluster-phase null is the coarse-strata regime of LS1; prediction: event-level within-(10° cell) z will be inflated relative to declustered z by a factor ≈ sd ratio > 1.2. Test with notes/cycle57 data.
- H35.a-1 (weak, post hoc): the TC core is a slow ramp (~1,000 km) rather than a step, in contrast to both sunspot catalogs; if TC exclusion were an agency designation rule with fixed radius, the ramp would need position error ~300–500 km at genesis — larger than typical best-track genesis uncertainty (not checked). Prediction: the ramp width does not shrink in the satellite-era subset with better positions (2000–2025 vs 1981–1999).

**Speculation (labelled):** catalog exclusion cores may be describable by two numbers that do carry provenance — the spike at zero (double listings) and the ramp width relative to the catalog's position precision — rather than by depth or exponent. If a catalog's ramp width greatly exceeds its position precision, the core is probably not a merge rule. Untested.

**Unknowns:** TC best-track genesis position error (would settle H35.a-1); the silent stop in the linear synthetic case; NOAA/USAF and DPD grouping-rule radii (documentation not read; would let the blurred-rule model be fitted with R fixed).

**Contradictions:** none. E136's NOAA "0–3° 0.43" combines the 0–1° spike with a 2–4° hole of 0.25 — a clarification of what that number averaged, not a contradiction (E137 had already shown the 1° structure).

**Corrections to earlier entries:** the cycle-109 prereg's derivation "smooth isotropic intensity ⇒ β=2 ⇒ physical" is corrected here (blur makes rules smooth too). No earlier entry depends on it.

**Cross-references:**
- E145, E146 (T41): direct continuation; H41.1 tested — shared method. LS1 bounds where E146's r is trustworthy.
- E095 (T22): cluster-phase null there is the same structure as LS1's coarse-strata regime — real shared structure; H41.2 proposes the check.
- E135, E136, E137 (T36): same data and engine (cycle98 dpd.py); NOAA 0–1° excess = E137's double listings (shared result); DPD β is new.
- E126–E129, E134 (T35, T35.a): same Knox machinery (cycle89 knox2.py); onset fit is the T35.a 'shape' question with a third number — shared method; TC result inconclusive.
- E110, E128, E129 (T10/T28 zeros): RMT onset exponent was the analogy; judged surface resemblance only for catalog cores (different mechanism of the exponent).
- E138, E139 (T38 ComCat hole + duplicate shell): NOAA's 0–1° spike + 2–4° hole resembles ComCat's hole + duplicate shell — possible shared structure (association rules producing both a hole and double listings), not tested this cycle.

**Working assumptions relied on:**
- The three-parameter onset model is adequate over 0–12° (sunspots) and 0–1,500 km (TC); a spike at zero is not modelled.
- cycle98 matched-day engine and its CMD-redraw null are valid (E136); cycle89 within-basin-season time permutation is a valid null (E126–E127).
- Simulated clusters: Pareto(1.3) sizes, independent cluster propensities, one stratum per cluster; real aftershock sequences spread over strata and time, which is not represented.

**Self-evaluation:**
- "Stratification absorbs clusters at fine strata; at coarse strata false positives read as within-stratum" (LS1 + post hoc): (b) for the simulated family; the regime boundary (cluster size vs stratum population) is inferred from four settings only. The registered prediction (i) failed and is reported as failed; the more useful regime result is post hoc and labelled so.
- "DPD onset steeper than quadratic" (LS2): (b) as a fitted number with CI; its interpretation (e), since the derivation shows β cannot separate blurred rules from steep physics.
- "NOAA floor-type passes": (a) if read at face value — it passes by misfit; stated so.
- TC inconclusive: (b).
- Premise correction: the prereg derivation was too strong (a), caught during the cycle; recurring pattern from E144–E146 (design reasoning checked after registration). Non-detection: none treated as absence.
- Connections: T41×E095 real shared structure; RMT×catalog cores surface resemblance; NOAA×ComCat (spike + hole) possible shared structure, untested.
- Adjustment: before registering a shape-based discriminator, check whether a measurement-error convolution of the rival mechanism produces the same shape.

**Thread update:** T41 continues: H41.1 answered (regime-dependent; decluster first). Next: H41.2 on E095 data (cycle57), then E080. T35.a continues with the onset result (TC inconclusive; H35.a-1 ramp-width test by era). T36: DPD β recorded; H36.5 still untested. No registered long shot survived needing a full follow-up (LS2 NOAA passed only by misfit). No obligation to continue any thread.
**Checklist:** [x] categories [x] sources (background only) [x] reproducible (onset.py, ls1_cluster_sim.py, ls1b_posthoc.py, ls2_sunspot.py, ls3_tc.py) [x] unknowns [x] disconfirmation (method check on synthetic shapes; blur derivation against own premise) [x] pre-registered (~7:54 PM PST) [x] next step
