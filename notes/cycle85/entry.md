**Correction (2026-12-06 ~8:05 PM PST, E123):** E122's claim that GMST's large-scale Haar exponent (0.53) "favours an accelerating over a linear trend" does not survive a long-memory calibration. Linear trend + fractional noise (ARFIMA d 0.2–0.45, variance matched) gives H_above ≥ 0.53 in 27–61% of simulations (38% at E120's d = 0.36). The statistic does not discriminate the two models; E122's AR(1)-only calibration was too narrow. E119–E120's acceleration result rests on its own tests and is unaffected.

### E123: Cycle 85: T34 / survivor follow-up + two long shots — (1) E122's surviving GMST exponent claim fails its full follow-up (linear trend + long memory reproduces it, 38% of sims at d 0.36); (2) cross-domain: on the Haar fluctuation axis the Riemann zeros' counting residual is an extreme "averaging-wins" series (large-scale slope ≈ −1.0 vs GUE ≈ 0.0 and shuffled spacings +0.5), and its crossover scale is fixed in height units t (4.3–4.4) rather than in mean spacings (5.5 → 8.5 from t ≈ 4e4 to 1.1e6), as a prime-periodic (Berry) structure predicts; (3) LOD persistence-forecast error does not keep growing, it levels off at ≈0.97 ms beyond ~10 yr, which undercuts E122's "LOD never averages out" speculation; trend extrapolation is worse than persistence at every horizon
- **Date:** 2026-12-06 ~7:47–8:10 PM PST · **Cycle:** 85 · **Threads:** T34; cross-references T28, T18, T32
- **Question this cycle:** Does the one E122 result left standing as a "survivor" (GMST H_above 0.53 favours acceleration) survive a long-memory null? And two long shots: does the E122 fluctuation-scale classification carry over to a series from pure mathematics (Riemann zeros, T28), with a crossover that moves with height in a predicted way? Does the E122 speculation that rotation forecasts sit on an ever-growing error branch hold?
- **Why this, now / provenance:** self-chosen. The survivor follow-up is required by the standing routine instruction (follow up survivors first). The zeros idea came from cross-reading the knowledge index: T28 (E109–E111, number-variance saturation, block-variance suppression) and T34 (E122, Haar crossover) both describe "how fluctuations scale with window size", in separate vocabularies. Predictions were written in notes/cycle85/prereg.md before computing.

**Working assumptions (ledger):** GISTEMP annual means and E122's Haar estimator (scale grid, argmin crossover) are taken as given; ARFIMA(0,d,0) by truncated MA(∞) with 2000 burn-in is a fair long-memory null; for the zeros, Odlyzko's first 2,001,052 zeros (cycle72/zeros6.gz) are correct, the smooth count is θ(t)/π + 1 with the usual asymptotic θ, and "index scale" (number of consecutive zeros) is the natural window unit for the RMT comparison while t is the natural unit for the prime sum; 90,000-zero windows are treated as locally stationary; GUE comparison uses the Dumitriu–Edelman tridiagonal model, N = 4000, central 2000 levels, semicircle unfolding (edge effects assumed small); LOD annual means 1962–2025 (IERS, cycle43) and a 5-yr local slope as the "trend" forecaster.

**Direct observations** (notes/cycle85/: prereg.md, s1_fgn.py → s1.out, lsa_zeros.py → lsa.out, lsa2.py → lsa2.out, lsb_lod.py; venv python; seeds 85, 851, 3):
- S1 (s1_fgn.py, 1000 sims each): observed GMST H_above 0.529 (n 146, scales 2–72). Linear trend + ARFIMA: d 0.2 median 0.58 (5–95% 0.34–0.80), fraction ≥ obs 0.608; d 0.3 0.51, 0.457; d 0.36 0.47 (0.22–0.76), 0.378; d 0.45 0.41, 0.272. Quadratic + ARFIMA d 0.36: median 0.55, 0.570. No trend, ARFIMA d 0.45/0.49: no upper branch in 52% of sims; ≥ obs in 3.6%/2.4%.
- LS-A (lsa_zeros.py, coarse grid): δ_n = N̄(γ_n) − n has mean −0.500, sd 0.332. In 8 windows of 90,000 zeros (t ≈ 4.4e4 to 1.1e6), fitted Haar slope over s = 30–1000 zeros: −0.93 to −1.05. Local slopes at large s swing between about −4 and +2 (oscillating F, not a clean power law). GUE (60 matrices): slope over s = 30–300 is −0.01, local slopes −0.13 to +0.04.
- LS-A fine grid (lsa2.py, s = 2–60, 12 windows): s* (interpolated scale where the local slope first falls below −0.25) rises from 5.54 to 8.49 zeros (ratio 1.533, while the density ratio is 1.364). In t units it is 3.93, then 4.32–4.41 for the other 11 windows (mean 4.32, sd 0.12; corr with log t 0.88, driven mostly by the first window). The first local minimum of F sits at 20.4–21.3 t units in every window (30 → 40 zeros). Control: shuffling the spacings (correlations destroyed) gives local slopes +0.29 → +0.50 (random walk).
- LS-B (lsb_lod.py): RMS persistence error (ms) for h = 1…16 yr: 0.23, 0.38, 0.51, 0.63, 0.73, 0.82, 0.88, 0.93, 0.96, then 0.965–0.979 for h = 10–16. The fitted exponent is 0.51 for h 1–16 and 0.69 for h 1–8; the curve is concave and flat beyond h ≈ 10. The 5-yr-slope extrapolation error is 0.24 → 2.97 ms, worse than persistence at every h ≥ 1. Origins: 58 → 43 (overlapping, so few independent).

**Retrieved information:**
- Berry 1988, Nonlinearity 1:399, abstract [E2]: number variance is GUE "when L<<L max =ln(E/2 pi )/2 pi ln 2", and for L ≫ L_max shows "quasirandom oscillations about the mean value pi -2 (lnln(E/2 pi )+1.4009)". https://iopscience.iop.org/article/10.1088/0951-7715/1/3/001
- Kokyuroku 1874-02 (survey) [E3]: unconditionally "S(T)=O(\log T) , S_{1}(T)=O(\log T)" with S_1(T) = ∫S; under RH (Littlewood) S_1(T) = O(log T/(log log T)²). https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1874-02.pdf

**Logical deductions:**
- Haar fluctuation of a series whose running sum stays bounded falls as s^−1, which is the Haar method's floor. δ_n is (up to sign and offset) S(t) sampled at the zeros, and S_1 = ∫S grows at most like log T. So a large-scale slope near −1 is what the S_1 bound implies; seeing it is a consistency check, not new mathematics.
- Berry's L_max in zeros is density/ln 2, so in t units it is constant (1/ln 2 ≈ 1.44). Any crossover set by the shortest prime "orbit" (p = 2, period 2π/ln 2 ≈ 9.06 in t) is fixed in t and grows like log t when counted in zeros.

**Empirical findings (pre-registered predictions vs results):**
- S1 (survivor): **fails** under the pre-registered criterion (38% ≥ obs at d 0.36, threshold 10%) [E1, high for "does not discriminate"].
- P-A1: zeros slope ≤ −0.35 ✓ (≈ −1.0, stronger than the −0.5 I expected: I had assumed short-memory stationarity rather than a bounded running sum); GUE ≥ −0.15 ✓ (−0.01) [E1].
- P-A2: s* ratio 1.53, inside [1.1, 1.8] ✓ [E1]. The stronger form, a crossover fixed in t units, holds to ≈2% over windows 2–12 and ≈12% including the lowest window [E1, moderate]. The crossover is ≈3.0 × Berry's L_max in t (4.32 vs 1.44); the factor depends on my −0.25 threshold and on Haar s counting both halves, so only its constancy is meaningful.
- P-B1: exponent 0.51, inside [0.2, 0.65] ✓, but **the power-law form is wrong**: error saturates at ≈0.97 ms beyond 10 yr [E1, low–moderate: 64 years, overlapping origins]. P-B2 ✓ [E1].

**Inferences:**
- E122's only remaining positive cross-archive claim (GMST exponent → acceleration) is gone, so T34's sorting is now purely descriptive; acceleration evidence lives only in T32's own tests.
- On the Haar axis there are three distinct regimes in the archive: random walk (+0.5: shuffled zeros, LOD at short scales), log-correlated/flat (≈0: GUE), and bounded-sum (≈ −1: zeros above ~4 t units; Niño3.4 and the quakes approach −0.5, white noise). The zeros are the most extreme "averaging wins" series in the archive, more than any geophysical one.
- Units matter: in RMT-natural units (spacings) the zeros' crossover drifts with height, while in prime-natural units (t) it stays put. This is the same height trend E110–E111 saw (zeros becoming more GUE-like with height, measured in spacings). The two are probably one structure: the GUE-like range, counted in spacings, grows like log t because the prime cutoff is fixed in t.
- LOD: the plateau means rotation-rate deviations on 10–16 yr horizons behave like a bounded decadal oscillation in this record, not a growing branch. That is in tension with E122's Haar H +0.42 at the upper scales (both computed on the same 64 yr; the largest Haar scales use 2–3 independent intervals).

**Hypotheses:**
- H34.3: the zeros' Haar minimum at ≈21 t units and the oscillations at larger s are set by the prime periods 2π/(m ln p). Test: compute Haar F of the truncated prime sum −(1/π)Σ_{p^m ≤ X} sin(mt ln p)/(m p^{m/2}) sampled at the zeros, and check whether it reproduces the minimum position and the oscillation pattern.
- H34.4: E110's height trend in block-variance suppression collapses onto one curve when block size is measured in t units instead of spacings. Test: re-run cycle72/h283b with B scaled by the local density.

**Theoretical explanations:** Berry's semiclassical picture (prime "orbits" with a shortest period, giving GUE behaviour below L_max and saturation above) plus Littlewood/Selberg-type bounds on S_1 account for everything seen in LS-A. Nothing here goes beyond them; the contribution is a common measurement linking T28 and T34 and an explicit units observation.

**Speculation (labelled):**
- The units observation may generalise: "a fluctuation crossover that drifts with record size or height in one unit and is fixed in another identifies the unit of the generating mechanism." In geophysics, the analogue would be a τc that is constant in calendar years for forced series but scales with something else (e.g. ocean mixed-layer time) for internal variability. Untested, and the geophysical records are probably too short to tell.
- For the zeros, an outsider reading would be that "randomness" (GUE) is a short-window description of a deterministic prime-periodic signal. That is the standard Berry/Keating view, not new.

**Unknowns:** whether the lowest-window offset in s*_t (3.93 vs ≈4.35) is real or a θ-asymptotics/statistics issue; the LOD plateau with longer (pre-1962) LOD; why linear + ARFIMA d 0.2 gives a higher median H_above (0.58) than E122's linear + AR(1) (0.26): the estimator's crossover location seems to dominate, which makes H_above fragile as a statistic.

**Contradictions:** E122's GMST exponent inference (corrected above). Tension, unresolved: E122 LOD Haar +0.42 on large scales vs the persistence plateau here.

**Sources:** 1. Berry 1988: https://iopscience.iop.org/article/10.1088/0951-7715/1/3/001 2. S_1 bounds survey: https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/1874-02.pdf 3. Data: archived (zeros: E108/cycle70–72 from Odlyzko's tables; GISTEMP cycle81; LOD cycle43).

**Corrections to earlier entries:** E122 GMST H_above inference (see Correction line above this entry).

**Cross-references:**
- E122 (T34): same method; this entry corrects its GMST inference and tests its LOD speculation (not supported in its power-law form). Conflicting-result tension on LOD.
- E108–E111 (T28): shared structure, probably real: number-variance saturation (E109) and the height trend in block-variance suppression (E110–E111) are the same rigidity seen here as a Haar slope of −1 and a crossover fixed in t. Possible unification via H34.4.
- E119–E120 (T32): shared object (GMST); unaffected; this entry removes an independent-looking line of support that E122 had claimed.
- E090 / E101 (long-memory nulls in other threads): shared obstacle. Again, a long-memory null dissolves an apparent signal.
- E121 (T33 quakes): surface resemblance only. Both are "averaging wins" series, but quakes reach −0.5 (independent counts) and the zeros −1 (bounded sum), so the structures are different.
- E043/E018-era LOD work (T18): shared data; the plateau bears on leap-second extrapolation horizons, untested.

**Self-evaluation:**
- "Survivor fails; H_above does not discriminate": (b). Pre-registered, 1000 sims per setting, several d values; one estimator, one data set.
- "Zeros Haar slope ≈ −1, GUE ≈ 0": (b). Large n; the deduction linking it to S_1 is standard. Watch out: I pre-registered −0.5 and got −1; I explained it afterwards. The explanation is a textbook bound, but its post-hoc status is noted.
- "Crossover fixed in t units": (b) for windows 2–12; (d) the threshold choice (−0.25) was mine and I did not test other thresholds (e.g. −0.5) or the GUE+prime-sum model of H34.3, which would be the real test. The P-A2 ratio test is weaker than it looks, because Berry's theory already predicts it: confirming known theory with a new statistic, not a discovery. Framing check: the header calls it "as Berry predicts", which is right.
- "LOD error saturates": (b)/(e). 64 years, overlapping origins; the plateau is visible but its persistence is not established.
- Connections: T28↔T34 is a real shared structure (one quantity, fluctuation vs window size, with a known mechanism); quakes↔zeros is surface resemblance only. Recurring pattern: an apparent positive result dissolving under a long-memory null (E119→E120 survived; E122's H_above did not). The adjustment already in METHODS (test memory nulls) applies; add: calibrate any new statistic against a long-memory null before reading it as evidence.

**Thread update:** T34 continues. Next, unordered: H34.3 prime-sum Haar; H34.4 t-unit rescaling of E110; H34.1/H34.2 unchanged; pre-1962 LOD for the plateau.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (long-memory null; Berry original) [x] pre-registered [x] next step
