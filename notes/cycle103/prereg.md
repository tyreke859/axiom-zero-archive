# Cycle 103 pre-registration — written 2026-12-13T03:55:57.759Z (UTC) = 2026-12-12 7:55:57 PM PST [label corrected same cycle from "~7:58", estimated by me; UTC stamp is authoritative], before any count below.

Survivor follow-up (H39.1, dusk-side slow fireballs). Strongest, selection-free prediction: if slow events are antapex-side
(catch-up) orbits, their geocentric velocity vectors point along Earth's heliocentric motion (apex direction), and fast ones point against it.
Method: ECEF velocity -> inertial by rotating with GMST; apex = ecliptic longitude (sun longitude - 90 deg), beta 0; c = cos(angle(v_hat, apex)).
- F1 (registered): mean c, slow tertile >= +0.30 and Wilcoxon/one-sample t P < 0.01 vs 0.  PASS if both; FAIL if mean c <= 0; else INCONCLUSIVE.
- F2: fast tertile mean c < 0 (head-on). PASS if mean < -0.10 and P<0.05; FAIL if mean >= +0.10; else INCONCLUSIVE.
- F3 (selection check from E140 self-eval): fraction of located events that carry speed, by 6-h local-time bin. Selection matters if a chi-square P < 0.05 AND the 18-24 h bin fraction exceeds the overall fraction by >= 0.08. Reported either way.

Long shots
- LS-A (H39.3): the 5 below-horizon radiants are one-component errors. PASS if a single common operation (one sign flip of the same component, or the same axis swap) puts >= 4/5 above horizon with elevation in 10-80 deg AND that same operation applied to the 358 good events puts < 50% of them below the horizon. FAIL otherwise.
- LS-B (detection fingerprint in the noon/midnight harmonic): if the 2nd harmonic is a day/night detection threshold, it must weaken above the threshold. Prediction of the 'detection' idea: A2 in the upper half of radiated energy < 0.5 x A2 in the lower half. PASS (detection) if so; FAIL (detection idea refuted) if A2_high >= 0.8 x A2_low; else INCONCLUSIVE. Also report minimum/10th-pct energy in noon (9-15h) vs midnight (21-3h) bins.
- LS-C (bold, probably wrong): the same apex geometry should set altitude of peak brightness: fast (head-on) bolides peak higher. PASS if median peak altitude of fast tertile exceeds slow tertile by >= 5 km with Mann-Whitney P<0.01; FAIL if difference <= 0.

## Addendum 1 — written 03:57:59 UTC (Dec 13) = 2026-12-12 7:57:59 PM PST [label corrected same cycle from "~8:06", which was my mis-estimate; UTC stamp is authoritative], after F1–F3, LS-A–C, date-shuffle and azimuth-randomized nulls, before any era split of the apex excess
- LS-D: if pre-2018 velocity vectors are lower fidelity (arXiv 2508.01454), the slow+mid (v<19.6) apex excess over the azimuth-randomized null is smaller pre-2018. PASS if excess(2018+) − excess(<2018) >= 0.05; FAIL if <= 0; else INCONCLUSIVE.
- Post hoc (not registered, already seen raw): excess by finer speed bin.
