# Cycle 92 pre-registration (written 2026-12-09 7:56 AM PST, before downloading HURDAT2 or computing any count)

## S1 — full follow-up of survivor H35.7 (cross-basin 0-1 d genesis deficit): office natural experiment
Fact used (E3, verified this cycle): EP forecasting/designation east of 140W was done by the Eastern Pacific Hurricane Center
(Redwood City, NWS San Francisco) 1970-1987 (US Navy Alameda before 1970) and folded into NHC Miami from the 1988 season
(Wikipedia EPHC citing Sheets 1990 Wea. Forecasting 5:185; NWS California history PDF). Atlantic: NHC throughout.
Data: NHC HURDAT2 Atlantic (hurdat2-1851-2025-092326.txt) and NE Pacific (hurdat2-nepac-1949-2025-092926.txt).
Genesis = first 00/06/12/18 UTC fix with wind >= 34 kt (any status). EP storms with genesis lon <= -140 (CPHC) excluded from
the main test. Statistic: NA-EP pairs, same calendar year, great-circle distance >= 1500 km, |dt| < 1 d.
Null: season swap within era (EP season y replaced by EP geneses of a random other season y' of the same era, re-dated by
(y-y')*365.2422 d), 2000 draws, seed 9201. What the null preserves: NA real times; EP seasonal cycle and per-season count
distribution. The statistic depends on same-year NA/EP timing, which is not preserved -> not degenerate.
Eras: pre = 1966-1987 (different offices); post = 1988-2025 (one office).
P-post (data-source replication, largely in-sample for 1988+): ratio <= 0.85 with P(<=) < 0.05.
Decisive: reading (a) designation (one office rarely designates two systems within a day) predicts pre-era ratio >= 0.95;
reading (b) physical predicts pre-era ratio <= 0.85. 0.85-0.95 = inconclusive. Also report 1-3 d, and NA vs CP (CPHC) pairs.

## LS-1 — bold: weekly cycle in tropical-cyclone genesis dates (human-process fingerprint)
Physical genesis has no 7-day cycle. Prediction: in at least one of {NHC NA+EP 1988-2025 (HURDAT2), JTWC WP 1981-2025 (usa def),
JTWC SH (SI+SP) 1981-2025 (usa def), RSMC Tokyo WP 1981-2025 (tok def)} the weekend (Sat+Sun UTC) share of geneses differs from
2/7 by >= 10% relative, with binomial two-sided p < 0.0125 (Bonferroni for 4). Fails otherwise. Expected to fail.
Also report chi-square for all 7 days (descriptive).

## LS-2 — bold: the deficit is office *load*, not rule
If (a) holds and is capacity-driven, the post-era NA-EP 0-1 d deficit is stronger in busy years: split post-era seasons by
NA+EP genesis count at the median; prediction: busy-half ratio <= quiet-half ratio - 0.15. Fails otherwise.
(Evaluated only descriptively if post-era count of observed pairs < 30 in either half.)

## Addendum 1 (~7:59 AM PST, after seeing s1.out and s2.out)
Results seen: post 0.71 (P 0.001); pre 0.86 (P 0.17) -> registered decisive test INCONCLUSIVE (0.85-0.95 band);
post-hoc lag-shape R pre 1.06 vs post 0.71. Confound noticed: the pre era also has poorer genesis timing (sparser
observations), which would blur any 0-1 d structure whatever its cause; office and data quality are confounded.
New test S2 (registered now, before computing): modern data, different offices. SH 1981-2025 from ib80.csv.
Regional genesis = first 6-h fix with REUNION_WIND, BOM_WIND, NADI_WIND or WELLINGTON_WIND >= 34 (first agency to reach it
= designating office). Cross pairs SI-SP (IBTrACS basin), >= 1500 km, |dt| < 1 d, season-swap null (SP season replaced),
1000 draws, seed 9203, separately for (i) pairs whose offices differ and (ii) same office (BOM-BOM).
Reading (a) predicts (i) ratio >= 0.95. Reading (b) predicts (i) <= 0.85. Also report JTWC-def ratio for the same storms.

## Addendum 2 (~8:03 AM PST, after seeing s3b.out; design flaw found in the null)
Real geneses lie on a 6-h grid, so real |dt| < 1 d takes 7 grid values (-0.75..0.75), while the season-swap null re-dates
by (y-y')*365.2422 d, which moves the other basin off-grid and lets the (-1,1) window hold 8 grid spacings. Expected bias of
the 0-1 d ratio = 7/8 = 0.875 (and 23/24 for |dt| < 3 d; none for [1,3) and [3,7)). This also affects E129 LS-2/2b/2c.
Fix: re-date by round(4*(y-y')*365.2422)/4 d (stays on grid). All S1/S2 numbers rerun with the fixed null (s1c.py, s3c.py);
the registered predictions are re-evaluated on the fixed numbers, and the biased ones are kept in s1.out/s3b.out.

## LS-3 (registered ~8:06 AM PST, before computing) — bold: weekly cycle in the M>=7 earthquake catalog
Same human-process idea as LS-1 applied to a different archive. USGS ComCat M>=7 1900-2026 (notes/cycle83/usgs_m7_1900_2026.csv),
all events and 1973-2025. Prediction: weekend (Sat+Sun UTC) share differs from 2/7 by >= 10% relative with two-sided
binomial p < 0.025 (2 tests) in at least one set. Fails otherwise. Expected to fail.
