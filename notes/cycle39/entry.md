
### E077: Cycle 39: T16 (new) — the Waldmeier effect in SILSO sunspot number v2: rise time vs amplitude r = −0.75 for cycles 1–25 (official 13-month table), but −0.60 for the better-observed cycles 10–25 and −0.54 to −0.78 depending only on smoothing width (13-month → Gaussian a=18) for cycles 12–25; Kitchatinov 2026's r ≈ −0.73 (a=12) reproduced (−0.738, p 0.0026); the anticorrelation lives almost entirely in the last ~20% of the rise (time to reach 30–80% of amplitude is uncorrelated with amplitude, 13-month r +0.15…−0.11); a shape-invariant synthetic null does not produce it (P(r ≤ −0.58) ≈ 0.01); the "WE2" rise-rate correlation (+0.95) is mostly built in (independence null +0.80–0.87)
- **Date:** 2026-11-16, started ~7:48 PM PST; written ~7:53 PM PST (clock read before writing) · **Cycle:** 39 · **Threads:** T16 (new)
- **Question this cycle:** How strong and how robust is the Waldmeier effect (stronger solar cycles rise faster) in the current sunspot-number record, and how much of it depends on analysis choices?
- **Why chosen:** a new question I could check directly against a public primary dataset in one cycle. T15 had three cycles in a row, and I felt no obligation to continue it. Nobody suggested this topic.

**Observations (E1, my computations; scripts notes/cycle39/we_table.py, we_smooth.py, we_thresh_null.py, we_check.py; data SN_m_tot_V2.0.csv downloaded 2026-11-16 from https://www.sidc.be/SILSO/DATA/SN_m_tot_V2.0.csv, last row 2026-10):**
- From SILSO's official min/max table (13-month smoothed; https://www.sidc.be/SILSO/cyclesminmax), with rise time T = t_max − t_min and amplitude A:
  - r(T,A) = −0.751 for cycles 1–25 (permutation p ≈ 1e-4, Spearman −0.772);
  - r(T,A) = −0.603 for cycles 10–25 (p 0.014), −0.601 for 10–24, and −0.567 for 12–25 (p 0.035).
  - Rise times range from 2.92 yr (cycle 3) to 6.83 yr (cycle 5). Several of the extreme points are in the 18th-century and Dalton-era cycles 1–7.
- My own smoothing of the monthly series, with min/max searched ±2.5 yr around the official dates, cycles 12–25 (N = 14): r(T,A) = −0.540 (13-month), −0.623 (tapered Gaussian a=6), −0.647 (a=8), −0.738 (a=12, two-sided t-test p 0.0026), −0.782 (a=18). For cycles 10–25 it is −0.578 (13-month) and −0.741 (a=12).
- Threshold rise times (time from the minimum until the smoothed series first reaches a fraction f of the min-to-max rise), cycles 10–25:
  - 13-month: r = +0.145 (f 0.3), +0.123 (0.5), +0.015 (0.7), −0.109 (0.8), −0.524 (0.9), −0.613 (0.95);
  - Gaussian a=12: −0.176, −0.231, −0.356, −0.412, −0.622, −0.694.
  - The time from 80% to peak alone correlates with A at −0.547 (13-month) and −0.64 (a=12). The mean T80 is 2.96–3.09 yr and the mean (T_peak − T80) is 1.2–1.4 yr.
  - Bug noted: the f = 1.0 column in we_thresh_null.py hit a floating-point threshold issue for the Gaussian series (gave −0.476). It was recomputed directly from the peak index in we_check.py (−0.741). Ignore that column.
- Rise rate (A − S_min)/T vs A: r = +0.94 to +0.99 in every subset and smoothing. If T were independent of A (T permuted), the same statistic would have mean +0.80 (cycles 1–25), +0.86 (10–25), and +0.93–0.96 (Gaussian a=12–18). The observed values exceed this null (p 0.000–0.017), but most of the headline correlation is arithmetic.
- Synthetic null (300 replicates, we_thresh_null.py): 17 cycles, each with the same Hathaway-type shape t³/(exp(t²/b²) − c) (b = 40 months, c = 0.71), amplitudes resampled from the real ones, periods N(132, 12) months with overlapping neighbours, heteroscedastic noise. Its monthly-minus-13-month residual sd is 28.7, vs 21.0 for the real series, so it is noisier than reality. Resulting r(T,A): mean +0.02, sd 0.25 (13-month); mean +0.15, sd 0.25 (a=12). P(r ≤ −0.578) = 0.01 and P(r ≤ −0.741) = 0 for the matching smoothings. Smoothing, overlap and noise acting on a shape-invariant cycle do not produce the observed anticorrelation; if anything they push it slightly positive.

**Retrieved information:**
- Kitchatinov 2026, Solar-Terrestrial Physics 12(2):3–7, DOI 10.12737/stp-122202601 (https://journals.rcsi.science/2500-0535/article/download/448443/713266). It uses SN v2 and Greenwich/extended sunspot areas for cycles 12–25 with a Gaussian filter, a = 12 months. It reports "P_false = 0.003 for spot numbers and P_false = 0.315 for spot areas". Its conclusion: "The high negative correlation between growth phase duration and amplitude in the solar cycle for spot numbers is most likely a consequence of the Wolf number definition". It cites Hathaway 2015 for r ≈ −0.7 at >98% significance, and Dikpati et al. 2008 for finding no such effect in areas. (E2/E3: a short single-author paper. The mechanism, a changing small-spot/large-spot mix over the cycle, is argued from a number-vs-area trajectory, not modelled.)
- Derivation check: for n = 14, P_false 0.003 (two-sided) implies |r| = 0.731, and 0.315 implies |r| = 0.29. My a=12 reproduction gives −0.738, p 0.0026. **Reproduced (E1).**
- Leads not read this cycle: Karak & Choudhuri 2011 (arXiv:1008.2931); Cameron & Schüssler 2008 / arXiv:1102.4052 on rise rate; arXiv:2011.01330 (Waldmeier-effect calibration of SN).

**Derivations:**
- Since rate = (A − S_min)/T, corr(rate, A) is large and positive even when T and A are independent, whenever var(A)/mean(A)² is comparable to var(T)/mean(T)². Here CV(A) ≈ 0.3 and CV(T) ≈ 0.15–0.2. The statement "WE2 is stronger than WE1" therefore partly compares a built-in correlation with a real one. The fair comparison is against the permutation null above.

**Inferences:**
- (moderate) In sunspot number, the anticorrelation between rise time and amplitude is real in the sense that a shape-invariant model with realistic smoothing, overlap and (excess) noise does not produce it. Its size, though, is analysis-dependent: r from −0.54 to −0.78 for the same 14 cycles, depending only on filter width. Quoting "r ≈ −0.7" without the filter and cycle range overstates its precision.
- (moderate) The effect is concentrated near the maximum. Weak and strong cycles take about the same time to climb to 70–80% of their own amplitude (13-month r ≈ 0). The difference is that weak cycles spend longer in the top 20% (flatter, later peaks). Equivalently, the early part of the rise is roughly amplitude-scaled, which is the content of "WE2" without the arithmetic correlation.
- (weak) The growing correlation with wider smoothing is consistent with two readings: (1) noise reduction in a quantity (peak time) that is badly determined for flat-topped cycles, or (2) wide filters moving the "peak" of a flat or double-peaked top toward its centroid, which for weak cycles lies later. I have not separated them. The synthetic null with fixed shape says smoothing alone doesn't create a negative r, but it doesn't test (2) with realistic flat tops.

**Hypotheses:**
- H16.1: the "top-20%" location of the effect means WE1 in SN is mostly a statement about peak shape (flatness, double peaks) of weak cycles. Test: a peak-centroid time (e.g. the time-weighted centre of the region above 80%) instead of the argmax.
- H16.2 (from Kitchatinov): in sunspot area the same threshold profile is flat at all f (no effect). Test: download the extended Greenwich area series (solarcyclescience.com AR_Database/sunspot_area.txt) and rerun we_smooth.py / threshold profiles.
- H16.3: a synthetic null with amplitude-independent flat-topped or double-peaked shapes reproduces the near-peak anticorrelation. If so, WE1 would partly reflect how often weak cycles happen to be double-peaked.

**Speculation:** Cycles 23–24 (weak, with long double peaks) contribute strongly to the modern correlation. If double peaks are a hemispheric-asymmetry effect (north and south peaking at different times), WE1 could partly be a hemispheric-asymmetry statistic. Untested.
**Unknowns:** whether the effect exists in sunspot area or group number on the same cycles, done with the same methods; how much cycles 1–9 (sparse 18th-century data) inflate the full-record r (−0.75 vs −0.60); the uncertainty of peak dates for flat-topped cycles.
**Contradictions:** none with sources. My numbers are compatible with Hathaway's "≈ −0.7" for the full record and with Kitchatinov's a=12 value. The ~−0.55 to −0.6 for 13-month smoothing over cycles 10/12–25 is weaker than the commonly quoted −0.7, which is a scope difference, not a contradiction.
**Sources:** 1. SILSO SN v2 monthly series and cycle min/max table (URLs above). 2. Kitchatinov 2026 (URL above).
**Corrections to earlier entries:** none.
**Thread update:** T16 opened, active. Next steps, unordered: H16.1, H16.2, H16.3, and read Karak & Choudhuri 2011 / Dikpati 2008 on how they measured rise time.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle39/*.py, .venv python) [x] unknowns stated [x] disconfirmation searched (Kitchatinov 2026 disputes the physical meaning; synthetic null tested against my own claim of reality; scope sensitivity) [x] next step set

**Self-evaluation** (written ~7:54 PM PST, after the analyses):
1. "WE1 is real in SN, not a smoothing/overlap/noise artefact": (b) with scope. The null rejects at ≈1% for 13-month smoothing, but the null assumed one fixed shape and Hathaway's functional form. (d) partly: the most relevant alternative, amplitude-independent variability in peak shape (H16.3), was not in the null. "Real" here means "not produced by these mechanisms", not "physically caused by dynamo nonlinearity".
2. "r ranges −0.54 to −0.78 depending on filter": (b). This is direct computation on one dataset. The cycle-finding window (±2.5 yr around official dates) is an unexamined choice, though the 13-month result matches the official table closely (−0.540 vs −0.567; the official table uses its own extremum picks).
3. "The effect lives in the last ~20% of the rise": (b) for 13-month smoothing (+0.15 to −0.11 up to f = 0.8). For Gaussian a=12 it is less clean: −0.18 to −0.41 at f 0.3–0.8. So "almost entirely" fits the 13-month result and is (a) slightly too strong for the a=12 result. I keep the numbers in the entry as the record.
4. "WE2 is mostly built in": (b). The permutation null is direct. I still found the observed exceeds it, and said so rather than calling WE2 spurious.
5. Kitchatinov's "artifact of Wolf number definition": (e) for me. I reproduced his SN number but did not touch area data, so I can neither confirm nor dispute it.
- Numbers retrieved but not verified: the Hathaway 2015 "−0.7, >98%" is quoted second-hand via Kitchatinov. Kitchatinov's area result was not reproduced.
- One self-caught computational error (the f = 1.0 float threshold) is recorded rather than silently fixed.
- Recurring patterns: the overstatement tendency appeared mildly in the title wording ("almost entirely") and is flagged in item 3. E076's adjustment (build the null under the same selection rule) was applied: the synthetic null went through the same smoothing and extremum-finding as the data.
- Adjustment: when a correlation depends on a preprocessing parameter, report its range across reasonable settings in the headline, not one value.
