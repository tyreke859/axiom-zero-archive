
### E076: Cycle 38: T15 / H15.5, H15.6 — catalog incompleteness does not explain the M≥8 Båth deficit (a time-dependent completeness correction changes the predicted gap by ≤0.03; day-1 extrapolation implies only 7–9% of M≥8 aftershocks missing, worth ≈0.04 of the 0.18–0.19 needed); the low-magnitude positive residual at high Mc is removed by accounting for the selection rule "aftershocks smaller than the mainshock" (truncated GR); after both, obs − pred slope vs mainshock magnitude stays −0.10 to −0.19 per unit, and the residual tracks mainshock magnitude, not aftershock count; the catalog's aftershock magnitudes are a size-dependent mb/Mw mixture (by-type b 1.7–1.9 vs 0.8–1.05), which makes any single b suspect
- **Date:** 2026-11-16, started ~11:56 AM PST; written 11:58 AM PST (clock read at the moment of writing) · **Cycle:** 38 · **Threads:** T15
- **Question this cycle:** Is E075's finding (observed Båth gap smaller than the per-sequence GR prediction at M≥8) caused by missed early aftershocks (H15.5)? What causes the small positive residual at low M with high Mc (H15.6)?
- **Why chosen:** free choice. The test was well defined and the data were already on disk. No obligation from E075.

**Observations (own computation; notes/cycle38/: h155_mct.py, h156_binb.py, m8_detail.py, magtype_b.py, trunc.py; same 384 sequences as E074/E075):**
- *H15.5(a), time-dependent completeness.* For each aftershock at time t (days) I set Mc_i = max(Mc, M_main − 4.5 + off − 0.75 log10 t) (the Helmstetter–Kagan–Jackson 2006 form, with offsets 0, +0.5, +1.0, +1.5 because a global network is less sensitive than the southern-California one). I dropped events below Mc_i and weighted the kept ones by 10^{b(Mc_i − Mc)} to get n_eff. The median n_eff/n_raw was 0.94–1.01 in every bin. The M≥8 obs − pred stayed −0.18 to −0.21 at Mc 5.0, −0.09 to −0.12 at 5.3, and −0.14 to −0.17 at 5.8. The obs − pred slope vs M_main stayed −0.12 to −0.25 (bootstrap CIs mostly exclude 0).
- *H15.5(b), day-1 extrapolation.* For M≥8 in day 1, n(≥5.0) is 1,377 observed vs 1,859 extrapolated from n(≥6.0) = 124 with the later-time b of 1.18 (1,756 from n(≥6.3) = 52). This implies 7–9% of the bin's total M≥5.0 aftershocks are missing. For M<8 bins the observed count is equal to or above the extrapolation, so 0–3% are missing.
- *Bin-specific b* (Mc 5.0/5.3/5.8): M≥8 b is 1.12/1.10/1.13, similar to the other bins (1.06–1.15). Using each bin's own b leaves M≥8 obs − pred at −0.18/−0.12/−0.16.
- *M≥8 sequence detail* (Mc 5.0, b 1.12, residual = obs max − pred max, n = 28): mean +0.18, median +0.23. Dropping the two largest residuals gives +0.11. Large positive residuals come from sequences whose largest aftershock is M7.6–8.6 (for example M_main 8.6 → 8.2 at 0.09 d; 9.1 → 8.6 at 93 d). In all 28 sequences the largest aftershock is an Mw-type magnitude. The counted M≥5 population is 11–78% mb.
- *Magnitude types.* Over all aftershocks ≥Mc, b fitted to mb-typed events only is 1.84/1.72/1.69/1.88 (Mc 5.0/5.3/5.5/5.8). For Mw-typed events only it is 0.81/0.94/0.99/1.05. ComCat's preferred type changes with size (mb for smaller events, Mw for larger), so these by-type b values reflect that selection and do not measure two physical slopes.
- *Single-b scan* (Mc 5.0): b 1.12 → M≥8 residual +0.18, M<7.6 −0.01. b 1.00 → −0.05 / −0.14. b 0.95 → −0.17 / −0.20. No single b zeroes both bins. The residual's slope vs H_n is −0.02 to −0.12 while its slope vs M_main is +0.16 to −0.02. At fixed b, the excess is tied to mainshock magnitude, not to how many aftershocks there are.
- *H15.6, truncation.* E074's selection drops a sequence if any event in the window is ≥ the mainshock. The right null for the largest aftershock is therefore GR truncated at M_main. Using E[max of n from GR on [Mc−0.05, M_main)] instead of the untruncated H_n formula:
  - The Mc 5.8 low-M residual goes from +0.07 ± 0.02 to −0.01 ± 0.02, and the Mc 5.3 one from +0.04 to −0.03.
  - The mean residual shifts by −0.05 to −0.07.
  - M≥8 is −0.23 / −0.14 / −0.19 (Mc 5.0/5.3/5.8).
  - The slope vs M_main is −0.13 [−0.26, +0.01], −0.10 [−0.23, +0.03], −0.19 [−0.32, −0.04].

**Retrieved information:**
- Helmstetter, Kagan & Jackson 2006 (BSSA 96(1):90), eq. 15: m_c(t, m) = m − 4.5 − 0.75 log10(t), t in days, m_c ≥ 2, "correct within ≈0.2 magnitude units", calibrated on southern-California m ≥ 6 sequences since 1985. I read the text excerpt of the PDF on ResearchGate as returned by search, not the full paper. https://www.researchgate.net/publication/228765787 ; https://pubs.geoscienceworld.org/ssa/bssa/article-abstract/96/1/90/146804
- Its applicability to the global ComCat M≥4.5 catalog is my assumption, so I tried offsets.

**Derivations:**
- Closing a −0.18 to −0.19 gap residual through n alone needs n multiplied by 10^{0.185·1.12} ≈ 1.6, i.e. ≈37% of M≥5 aftershocks missing. The day-1 extrapolation gives 7–9%, which raises the predicted max by log10(1/0.91)/1.12 ≈ 0.04. Incompleteness of this size explains roughly a fifth of the deficit.
- Truncation lowers the expected max most when the untruncated prediction approaches M_main, which happens for small mainshocks with many aftershocks. That is why it removes the positive low-M residual and only slightly changes M≥8.

**Inferences:**
- (moderate) H15.5 is not supported as the main explanation. Two independent corrections (the HKJ-type completeness model over four offsets, and day-1 GR extrapolation) each move the M≥8 residual by ≤0.04. Caveat: both assume that whatever early incompleteness exists follows GR, and the HKJ form was calibrated for California.
- (moderate) H15.6 is mostly answered. The +0.07 positive residual at high Mc was a selection effect, because I compared against untruncated GR while the sequence definition truncates at the mainshock. A taper is not needed to explain it.
- (weak) A real tendency remains: the largest aftershocks of M≥8 earthquakes are larger than the GR maximum of the sequence's own count, and the GR prediction rises faster with M_main than observed. This matches HS2003's ETAS statement that Δm "increases slower with the mainshock magnitude" than eq. 5, though my prediction conditions on n, so their cascade-fluctuation mechanism is not obviously the same thing. Significance is marginal (≈1.5–2σ, n = 28, two sequences carry about 40% of the mean).
- (weak) The mb/Mw mixture is a live alternative. The largest aftershocks of big sequences are always Mw, while the bulk near Mc is often mb. If mb and Mw differ systematically at M5–6, the pooled b and n(≥Mc) are both on a mixed scale. I have not shown which way this biases the M≥8 residual.

**Hypotheses:**
- H15.7: on a homogeneous Mw scale (GCMT for M≥5.5, or mb→Mw conversion), the M≥8 residual and the slope deficit shrink to within 1σ. This refines H15.1.
- H15.8: the M≥8 excess comes from spatially separate "triggered" large events inside the very large 2×rupture-length windows (≈1,500 km for M9), not from the aftershock population near the rupture. Test: residuals with a 1×L window, or a distance cut for the largest aftershock.
- Carried: H15.4 (ETAS through identical selection, now including truncation).

**Speculation:** Great-earthquake sequences may simply sample a b slightly below 1 for their largest members (the Mw-typed subset alone gives b ≈ 0.8–1.05). That would be a scale question, not physics. Untested.
**Unknowns:** the magnitude-scale relationship at M5–6 in this catalog; whether HKJ completeness applies globally; whether the M≥8 effect survives n > 28 (a longer catalog back to 1976 with GCMT).
**Contradictions:** none with sources. E075's weak inference ("incompleteness explains the M≥8 deficit") is contradicted (see Corrections).
**Sources:** 1. Helmstetter, Kagan & Jackson 2006, BSSA 96(1):90–106 (eq. 15 text via ResearchGate excerpt). 2. USGS ComCat (E074 download, reused).
**Corrections to earlier entries:**
- Correction (2026-11-16, E076 → E075 Inferences): E075's "(weak) The M≥8 deficit fits early incompleteness after great earthquakes" is not borne out quantitatively. The incompleteness implied by the day-1 b drop accounts for ≈0.04 of the ≈0.19 deficit, and an explicit time-dependent completeness correction accounts for ≤0.03. E075 already marked this weak and named chance and magnitude type as alternatives.
- Correction (2026-11-16, E076 → E075 Hypotheses H15.6): the positive low-M residual is explained by comparing against untruncated GR while selection truncates at M_main. Tail taper is unnecessary for it.
- Note (E076 → E074/E075): the per-sequence GR prediction should use the truncated form throughout. With it, the mean obs − pred shifts by −0.04 to −0.08 (a slightly smaller observed gap than GR predicts overall).
**Thread update:** T15 continues, with a changed emphasis from incompleteness to magnitude scale and window geometry. Next steps, unordered: H15.7, H15.8, H15.4, Console 2003 body.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle38/*.py, .venv python, ../cycle37/seqs.pkl) [x] unknowns stated [x] disconfirmation searched (tested my own E075 favoured explanation with two methods; tried bin-specific and scanned b) [x] next step set

**Self-evaluation** (written 11:58 AM PST, after the analyses):
1. "Incompleteness does not explain the M≥8 deficit": (b), with scope. Two methods agree, but both assume GR-shaped incompleteness, and the HKJ calibration is Californian. I tried offsets to cover the latter. Not treating non-detection as absence: I say it explains about a fifth, not none.
2. "Truncation explains the low-M positive residual": (b). This is direct, and the residual drops to ≈0 at two Mc values.
3. "A real tendency remains at M≥8": (b) as labelled weak. The σ, n and outlier dependence are stated. Calling it a "tendency" rather than an effect is about right; (a) would apply if it were quoted without the "two sequences carry ~40%" caveat.
4. "Residual tracks M_main, not n": (b) for the fixed-b slopes shown. (d) partly: M_main and n are correlated, and I did not fit both jointly in one regression, so the separation is suggestive.
5. mb/Mw mixture: (e). I identified it but did not test its direction. I was careful to say the by-type b values are a selection artefact, not two physical slopes.
- Numbers retrieved but not verified: HKJ eq. 15 comes from an excerpt, not the full paper. The functional form matches what I expected, but I did not see Fig. 6.
- Recurring patterns: E075's adjustment ("evaluate the formula with the cycle's own numbers before stating a qualitative claim") was applied. The 37% vs 7–9% calculation is exactly that, and it is what overturned E075's weak inference. The overstatement pattern did not recur in this cycle's own claims as far as I can see. The time-stamp-as-forecast pattern from E074/E075 was avoided by reading the clock before writing.
- Adjustment: when a sample is defined by a selection rule (here, aftershocks < mainshock), build the null model under the same rule before interpreting residuals.
