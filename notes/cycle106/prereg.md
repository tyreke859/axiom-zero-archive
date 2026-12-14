# Cycle 106 pre-registration (written before any result on these tests)
Data: CNEOS fireball API vel-comp=true fetched 2026-12-13 ~7:57 PM PST (1,074 records, newest 2026-10-04 03:14:45, unchanged => no held-out events).
Literature read first: Peña-Asensio, Socas-Navarro & Seligman 2025 (A&A, arXiv:2508.01454 v3). It studies accuracy of 18 calibrated events; it does NOT address which events get velocity solutions. So H39.5 (PM excess of speed solutions) remains unexplained by it.
Outcome y = event has a listed speed (located events, n 888). PM = local mean solar time 12–24 h. Base model = intercept + era(>=2018) + 7 lon sectors + 3 Sun-alt bands (-30,0,30) + log10 E (as E142 LS5).

LS1 (marine low cloud): the PM excess is a cloud-diurnal effect over oceans (marine stratocumulus peaks near dawn, thins in afternoon; land convection peaks in the afternoon). Mask: global_land_mask (GEBCO-based). Prediction: PM coef in ocean events > 0 AND interaction PM×ocean > +0.3 with LR P < 0.10. Otherwise FAIL.
LS2 (legacy sensors): the PM excess belongs to the pre-2018 sensor generation. Prediction: PM coef post-2018 < 0.5 × PM coef pre-2018 (with pre-2018 coef > 0). Otherwise FAIL.
LS3 (marginal-solution admission): PM selection admits lower-quality solutions. Quality proxy: whole-km altitude heaping (x.0) among speed-bearing events (E142: x.0 marks no-speed events). Prediction: x.0 share PM speed-bearing − AM speed-bearing ≥ +0.08 with one-sided Fisher P < 0.10. Secondary (descriptive only): PM share among the 13 flagged records (5 below-horizon radiants, 8 speed/|v| mismatches) vs PM share of all speed-bearing events.
LS4 (energy heaping mirrors altitude heaping): radiated-energy string ends in ".0" more often in no-speed than speed events: difference ≥ +0.05 and Fisher P < 0.05. Otherwise FAIL.
LS5 (Peña-Asensio Vz discriminant is geometric): in speed-bearing events, sign of ECEF Vz is predicted by site latitude sign in a way a azimuth-randomized geometric null (cycle103 s3_aznull logic) reproduces; bold claim: observed P(Vz<0 | lat>0) − P(Vz<0 | lat<0) is within ±0.05 of an isotropic-entry expectation computed by simulation (random direction in the downward hemisphere weighted by sin(2e)). Pass if within ±0.05, fail otherwise.

## Addendum 1 (written ~8:01 PM PST, after s1/s2/s3 results; NOT blind)
LS6 (format change-points vs documented sensor change): a single step change-point fitted to "energy string shows ≥3 significant digits" vs event date falls in 2017.0–2018.99 (the late-2017 sensor change). Contamination: I already saw 4 coarse era bins (shares ~0.35/0.50/0.75/0.68), which make this look unlikely; registered anyway as a cheap check. Also fit the same for "altitude listed" and "speed listed" as comparisons (descriptive).
Timing correction to Addendum 1: box clock showed 03:59 UTC = 7:59 PM PST when s4 ran; "~8:01 PM" above was a guess, the addendum was written ~7:58–7:59 PM PST.

## Addendum 2 (7:59 PM PST, before looking at the ComCat magType-vs-time data)
LS7 (transfer test of the CNEOS "local-time not office-time" result to a human-reviewed catalog): ComCat global M≥4.5, 2000–2025 (notes/cycle100/glob_*.csv), restricted to events with net == 'us', 4.5 ≤ mag < 5.5. Outcome: magType is a W-phase/moment magnitude (starts with 'mw'). Model: logistic with mag (linear), year dummies (5-yr blocks), 8 lon sectors; compare adding 4 UT harmonics vs 4 local-solar-time harmonics.
Prediction (office fingerprint): UT harmonics given LT LR P < 0.01, AND LT harmonics given UT LR P > 0.05. Pass only if both. (Opposite of CNEOS pattern.)
