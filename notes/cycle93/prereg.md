# Cycle 93 pre-registration (written 2026-12-09 11:50 AM PST, before any cycle-93 computation)

Context: E130 found a grid-resolution bias in a continuous re-dating null. This cycle: (A) audit of older nulls for the same flaw, (B) H35.8 test, (C) a new long shot on directional lag structure, (D) the E130 confound (pre-1988 EP timing quality).

A. Audit (cross-thread). Code grep (done before registering) found continuous jitter nulls on 6-h-grid genesis times in E126 notes/cycle88/ls1.py, ls3.py, ls3b.py, ls4.py (rng.uniform(-3,3)). Deduction: |dt| < 3 d pair counts in those nulls are inflated by 24/23 relative to an on-grid null (bias factor 0.958 on obs/exp); one-sided successive-gap fractions [0,3) are not biased except via same-fix ties.
 Prediction A1: rerunning ls3.py's pair counts with the jitter rounded to the 6-h grid lowers null expected <3 d pair counts by 3-6%, and no E126 verdict (P<0.05 deficit at <1,500 km/3 d in AT and EP under pooled null) flips. Fails if any expected count moves by >8% or a verdict flips.
 (T25 records: checked by reading code; records.py jitters all values by U(-0.05,0.05) within the 0.1 C rounding cell for both data and nulls, so it is not affected. Recorded as an audit result, no test.)

B. H35.8 (registered in E130): cross-basin 1-3 d genesis deficit at >= 1,500 km replicates with RSMC Tokyo WP genesis vs NHC NA and vs NHC EP (east of 140W), 1980-2025, season-swap null re-dated by a whole number of days. Prediction: pooled WP-NA + WP-EP 1-3 d ratio <= 0.90 with P < 0.05. Fails if ratio > 0.90 or P >= 0.05. Also reported (no prediction): each pair separately, 0-1 d and 3-7 d.

C. Long shot (new, probably wrong): "tropical-wave relay". Easterly waves that spawn an Atlantic (Caribbean/Gulf) TC continue west and seed EP genesis several days later, while the 1-3 d deficit is the time a wave needs to cross. Prediction (NHC NA vs EP, 1988-2025, all distances, on-grid season-swap null): ratio for pairs where EP genesis FOLLOWS NA genesis by 3-7 d >= 1.10 AND exceeds the reverse order (EP before NA by 3-7 d) by >= 0.15. Fails otherwise. Secondary (no pass/fail): restrict NA geneses to west of 75W.

D. E130 confound check. If pre-1988 EP genesis timing were too poor to show 1-day structure, the within-basin EP Knox core (<750 km, <3 d, within-season permutation) should be weaker pre-1988. Prediction of "blur" reading: pre 1966-1987 ratio >= post 1988-2025 ratio + 0.15. "No blur" reading: difference < 0.15. Also the same-day (<1 d) core: blur predicts pre-era same-day pairs present (ratio >= 0.3) while post is ~0.


## Addendum 1 (11:54 AM PST, after B and C results; C failed with the opposite sign: EP genesis AFTER NA genesis is depleted 1-14 d, strongest for NA west of 75W)
Post-hoc lead, two readings: (i) "wave exhaustion": an easterly wave that became an Atlantic TC is less likely to seed EP genesis when it arrives later; (ii) "remote suppression": a live Atlantic TC near Central America suppresses EP genesis while it lives (no wave-transit lag).
C2 (registered before computing): for NA geneses EAST of 60W (main development region, far upstream), exhaustion predicts the EP-after deficit appears at the wave-transit lag, 7-14 d ratio <= 0.85; suppression/none predicts 7-14 d ratio >= 0.95. Between: inconclusive.
C3 (robustness, registered): EP-after-NA 1-7 d ratio (all NA) is < 0.90 in both halves 1988-2006 and 2007-2025.

