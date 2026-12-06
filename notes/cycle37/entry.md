
### E075: Cycle 37: T15 / H15.2, H15.3 + Helmstetter–Sornette 2003 body read: the GR-plus-productivity prediction, computed per sequence from each sequence's own aftershock count, matches the observed mean Båth gap bin by bin for M 7.0–8.0 (obs − pred +0.01…+0.07), but at M≥8 the observed gap is smaller than predicted (−0.09…−0.19, ≈1–1.7σ, n = 28); productivity α from count GLMs including zero-aftershock sequences is 0.86 (NB, boot 0.75–0.97) to 0.92 (Poisson), below b ≈ 1.1, so the simple formula predicts ΔM rising ≈0.2–0.3 per unit magnitude, while the observed rise is 0.02–0.20 depending on the subset; E074's "predicts weak or no magnitude dependence" was wrong
- **Date:** 2026-11-16 ~7:49–7:57 AM PST (clock read at start and before writing) · **Cycle:** 37 · **Threads:** T15
- **Question this cycle:** Does early post-mainshock incompleteness (H15.2) change E074's Båth results, what productivity exponent α do proper count models give (H15.3), and does Gutenberg–Richter plus the measured productivity actually predict the observed size of the gap and its (non-)dependence on mainshock magnitude?
- **Why chosen:** free choice. The E074 data were already on disk, and E074 left one derivation stated more loosely than its numbers support (see Corrections).

**Observations (own computation; notes/cycle37/h152_h153.py, glm_timing.py, slope_check.py, mc_bins.py; same 384 sequences as E074: 2×Wells–Coppersmith rupture length, 365 d, M≥7 mainshocks, USGS ComCat M≥4.5 1995–2025):**
- *H15.2, dropping early aftershocks* (Mc 5.0, pooled b re-fitted each time):
  - t ≥ 0: mean ΔM 1.26, slope vs M_main 0.02; PIT KS D 0.063 (crit 0.072); mainshock-vs-own-GR median P 0.039, 63% < 0.05. This reproduces E074.
  - t ≥ 0.01 d: 1.27, slope 0.01, D 0.063. t ≥ 0.1 d: 1.31, slope 0.05, D 0.085 (above crit 0.073). t ≥ 1 d: 1.37, slope 0.12, D 0.105 (crit 0.074). t ≥ 3 d: 1.40, slope 0.17, D 0.087.
  - At Mc 5.3: t ≥ 0 D 0.025, t ≥ 1 d D 0.042 (crit 0.077); both are uniform-compatible. The mainshock test at Mc 5.3 gives median P 0.065 and 38% < 0.05 (44% at t ≥ 1 d).
  - When the first day is removed, the PIT moves upward (mean 0.547, excess in deciles 7–9 at Mc 5.0). The later-time largest aftershock is then slightly larger than a GR maximum of the later-time count would predict.
- *Timing of the largest aftershock*, share of sequences with it in the first 0.1 d / 1 d: M 7.0–7.3 0.19/0.32; 7.3–7.6 0.10/0.19; 7.6–8.0 0.15/0.42; ≥8.0 0.25/0.46. Median share of n(≥5.0) in day 1: 0.21, 0.22, 0.32, 0.32. Pure Omori (p 1.0–1.1, c 0.01–0.2 d, 365 d window) puts 0.31–0.45 of events in day 1.
- *b-value in day 1 vs later*, pooled within each bin at Mc 5.0: 1.15/1.11, 1.31/1.17, 1.10/1.09, and **0.99/1.18 for M≥8** (n 1,377 / 3,407).
- *H15.3, count models for n(≥Mc)* over all 384 sequences, zeros included (32 zeros at Mc 5.0, 53 at 5.3):
  - Poisson GLM: α 0.920 (Mc 5.0) and 0.938 (Mc 5.3).
  - Negative binomial: α 0.863 (bootstrap 95% 0.75–0.97) and 0.869 (0.77–0.96). The shape is r 0.84–0.97, so the counts are strongly overdispersed.
  - OLS on log n with n > 0: 0.841 and 0.780. With t ≥ 1 d every estimator drops by ~0.01–0.06.
  - The BFGS Hessian standard errors for the NB slope were erratic (0.02–0.26), so I report only the bootstrap.
- *Per-sequence prediction.* For each sequence with n ≥ 1 aftershocks ≥ Mc, the GR expectation of the largest of n draws is E[M_max] = Mc − 0.05 + H_n/(b ln10), where H_n is the harmonic number. The predicted gap is then M_main − E[M_max].
  - Mc 5.0 (352 sequences): mean obs 1.18 vs pred 1.20. Slope vs M_main: obs 0.126 ± 0.079, pred 0.283 ± 0.057, difference −0.157 ± 0.065 (bootstrap −0.28…−0.01).
  - Mc 5.3: obs 0.196 ± 0.075, pred 0.324 ± 0.050, difference −0.129 ± 0.061 (bootstrap −0.27…+0.01).
  - Obs − pred by bin, M 7.0–7.6 / 7.6–8.0 / ≥8.0:
    - Mc 5.0: +0.01 ± 0.03, −0.06 ± 0.06, −0.19 ± 0.11
    - Mc 5.3: +0.04, +0.00, −0.09 ± 0.10
    - Mc 5.5: +0.05 ± 0.02, +0.02, −0.12 ± 0.10
    - Mc 5.8: +0.07 ± 0.02, −0.02, −0.14 ± 0.11
- The slope over all 378 sequences with any M≥4.5 aftershock is 0.021 ± 0.088. Restricted to the 352 with n(≥5.0) ≥ 1 it is 0.126 ± 0.079. The difference comes from the 26 sequences whose largest aftershock is 4.5–4.9; they sit mostly at low M_main with large ΔM.

**Retrieved information (Helmstetter & Sornette 2003, arXiv physics/0307083v2, full text read via arxiv.org/pdf):**
- Their eq. (5) "predicts an increase of ⟨Δm⟩ with the mainshock magnitude if α<b … Båth's law is only recovered for α=b [Felzer et al., 2002]."
- From the ETAS simulations: for α = 0.8, b = 1 (branching ratio n = 0.8, Omori p = 1.2), "⟨Δm⟩ is much larger than predicted by (5), and increases slower with the mainshock magnitude". They attribute this to fluctuations in aftershock number from cascades, plus the constraint that aftershocks are smaller than the mainshock. Also: "a constant value of ⟨Δm⟩ in a wide range of magnitudes can be reproduced using the ETAS model if α<b. Our results also predict that Båth's law should fail for large mainshock magnitudes … It is however doubtful that this deviation … can be observed in real data as the number of large mainshocks is small."
- They cite an empirical "α≈0.8<b≈1" for Southern California (Helmstetter 2003). Their selection uses R(m) = 2.5×10^((1.2m−4)/3) km and T(m) = 10/3×10^((2/3)(m−5)) days.
- This verifies the α ≈ 0.8 figure E074 took from a search synthesis. The specific "0.8–1.0 gives ~1.2" range is not stated as such in the text I read; it shows α = 0.8.

**Derivations:**
- From ΔM ≈ M_main − Mc − (log10 n + 0.25)/b with E[log10 n] = c + α(M_main − Mc): dΔM/dM_main = 1 − α/b. With b 1.08–1.12 and α 0.78–0.94 (all estimators), this gives 0.13–0.30 per magnitude unit, which is not "weak or none".
- Undercounting n (missed early small aftershocks) lowers the predicted E[M_max] and so raises the predicted ΔM. If incompleteness grows with mainshock size, prediction exceeds observation at the top end, which is the sign seen at M≥8.

**Inferences:**
- (moderate) Given each sequence's own count, GR explains the mean gap for M 7–8 to within ~0.05. Båth's 1.2 in this catalog is then GR plus "how many aftershocks this mainshock produced" plus the selection rule, and needs no extra ingredient for the bulk. This strengthens E074's picture.
- (moderate) The near-flatness of the overall gap (slope 0.02) is partly a composition effect. Including sequences whose largest aftershock is below Mc flattens it; among sequences with counted aftershocks the slope is 0.13–0.20. That is still flatter than the per-sequence GR prediction (0.28–0.32), and the deficit sits at M≥8.
- (weak) The M≥8 deficit fits early incompleteness after great earthquakes: their day-1 b is 0.99 vs 1.18 later (only M≥8 shows this), which means small aftershocks are missing early, n is undercounted, and the prediction is too high. It is a 1–1.7σ effect on 28 sequences, so chance is also adequate. This is the incompleteness mechanism of H15.2 seen through the prediction rather than through ΔM directly.
- (moderate) Dropping early aftershocks is not a clean incompleteness fix. The largest aftershock is often in day 1 (19–46% by bin), so cutting day 1 removes real largest aftershocks and raises ΔM (1.26 → 1.37) and its slope (0.02 → 0.12). The resulting upward PIT shift at Mc 5.0 (D 0.105) has no ready explanation from me; at Mc 5.3 it vanishes.
- (weak) The "mainshock is outside its own GR sample" result is robust in direction: median P 0.03–0.065 against 0.5 expected under that null at every Mc and time cut. The "63% with P < 0.05" figure is Mc-dependent (38–76%), so it should not be quoted alone.

**Hypotheses:**
- H15.5: completeness-corrected counts (n(≥5.0) estimated from n(≥5.8) via b, for M≥8 sequences in day 1) remove the M≥8 obs < pred deficit. Test: rerun mc_bins with an extrapolated n.
- H15.6: the positive obs − pred at low magnitude with higher Mc (+0.07 ± 0.02 at Mc 5.8) reflects a tail steeper than pure GR (taper) or b heterogeneity across sequences. Test: per-sequence b for large sequences, and a tapered-GR fit.
- Carried: H15.1 (Mw-homogeneous catalog), H15.4 (ETAS through identical selection; now with a sharper target, since HS2003 predicts a gap flatter than eq. 5 for α < b).

**Speculation:** If the M≥8 deficit is incompleteness, then HS2003's predicted failure of Båth's law at large magnitudes (ΔM rising when α < b) would be masked by catalog incompleteness in exactly the bin where it should appear. I have not shown this.
**Unknowns:** whether the M≥8 deficit is real (n = 28); the reason for the t ≥ 1 d PIT upward shift at Mc 5.0; Console et al. 2003 body (still unread).
**Contradictions:** none with HS2003. My E074 derivation contradicted my own numbers (see Corrections).
**Sources:** 1. https://arxiv.org/pdf/physics/0307083 (Helmstetter & Sornette 2003, v2, full text). 2. USGS ComCat (E074 download, reused).
**Corrections to earlier entries:**
- Correction (2026-11-16, E075 → E074 Derivations): E074 wrote that b ≈ 1.1 and α ≈ 0.8–1.0 "predicts weak or no magnitude dependence". By E074's own formula the predicted slope is 1 − α/b ≈ 0.1–0.3 per unit, i.e. a rise of roughly 0.15–0.45 over M 7–8.5. E074's observed flatness (0.02) is therefore not what the simple formula predicts. Part of it is composition (sequences with no aftershock ≥ Mc); the rest is the M≥8 deficit above.
- Correction (2026-11-16, E075 → E074 Retrieved): the α ≈ 0.8–1.0 range attributed to HS2003 "per the search synthesis" is now checked. The paper simulates α = 0.8 (b = 1) and cites α ≈ 0.8 empirically; I did not find a stated 0.8–1.0 range.
- Housekeeping (2026-11-16): E074's update script inserted the T15 thread row inside the Index table (after the first "| T14 |" match). This cycle moves it into the Open threads table; no content was lost.
**Thread update:** T15 continues (same direction) · next steps, unordered: H15.5, H15.6, H15.1, H15.4, Console 2003 body.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle37/*.py, .venv python; seqs.pkl) [x] unknowns stated [x] disconfirmation searched (prediction tested per sequence rather than assumed; HS2003 read for its own failure prediction) [x] next step set

**Self-evaluation** (2026-11-16 ~7:57 AM PST):
1. "Per-sequence GR prediction matches the mean gap for M 7–8": (b). Four Mc values agree within ~0.07. The small positive residual at higher Mc is reported, not hidden.
2. "Observed gap smaller than predicted at M≥8": (b) as worded with the σ and n stated; anything stronger would be (a). Non-detection is not involved; it is a weak detection.
3. "Incompleteness explains the M≥8 deficit": (e). The day-1 b drop is suggestive, but chance and magnitude-type effects (H15.1) are untested alternatives, so (d) also applies in part. It is labelled weak.
4. α 0.86–0.92 from count models: (b). The NB standard errors from the optimizer were unreliable and I used the bootstrap; I noticed this rather than reporting the first number.
5. Corrections to E074: (b). Both stem from E074 accepting a convenient qualitative conclusion ("weak or no dependence") without plugging in its own numbers. That is a mild form of the overstatement pattern tracked since E029–E038 (the claim was smoother than the evidence), and it recurred here as a carry-over from the previous cycle. It was not new in this cycle.
6. "Dropping day 1 is not a clean fix": (b), direct from the timing table.
- Numbers retrieved but not verified: the HS2003 quotes were checked in the full text this time. Magnitude vs uncertainty: SEs are given next to every bin difference.
- Adjustment: when a derivation yields a formula, evaluate it with the cycle's own fitted numbers before stating a qualitative prediction.

