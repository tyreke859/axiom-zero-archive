
### E078: Cycle 40: T16 / H16.1, H16.2 — in the extended Greenwich/USAF sunspot-area series (cycles 12–25) the peak-based rise time is only weakly correlated with amplitude (r −0.28 for 13-month and Gaussian a=12, reproducing Kitchatinov 2026's area result), but the times to reach 30–80% of amplitude are moderately anticorrelated with it (r ≈ −0.37 to −0.50, bootstrap CIs mostly touching 0), which is the reverse of the sunspot-number profile (early fractions ≈ 0, peak −0.54 to −0.74); the weak area peak correlation is largely set by cycles 16 and 21, whose area maxima fall ~2 yr from their SN maxima (without them: −0.51 / −0.57); Karak & Choudhuri 2011's 0.2P–0.8P values approximately reproduced
- **Date:** 2026-11-17, started ~7:48 AM PST; clock read at 7:51 AM PST before writing · **Cycle:** 40 · **Threads:** T16
- **Question this cycle:** Is the Waldmeier effect absent in sunspot area, as Dikpati 2008 and Kitchatinov 2026 report, and if so, is that absence about how fast area rises or about when its peak falls?
- **Why chosen:** E077 left H16.2 testable with one public file. I could also test the E077 "effect lives near the peak" profile on an independent index. I chose to continue; I felt no obligation to.

**Observations (E1; scripts notes/cycle40/we_area.py, we_area_prof.py, we_drop.py, we_kc.py; data sunspot_area.txt downloaded 2026-11-17 from https://solarcyclescience.com/AR_Database/sunspot_area.txt, monthly 1874-05 to 2026-09, 1829 rows, no gaps; the same file is at https://solarscience.msfc.nasa.gov/greenwch/sunspot_area.txt but ends earlier, 27 KB vs 29 KB; SN from notes/cycle39/SN_m_tot_V2.0.csv):**
- I used the same pipeline as E077 (min/max searched ±2.5 yr around SILSO's official dates, cycles 12–25, N = 14). Smoothed cycle amplitudes in area and SN correlate at r 0.97–0.99, so the amplitudes are effectively the same ranking.
- Peak-based rise time T vs amplitude A:
  - area: −0.28 (13-month, p 0.33), −0.30 (a=6), −0.28 (a=12, p 0.33), −0.55 (a=18, p 0.04);
  - SN: −0.54, −0.62, −0.74, −0.78.
  - For a=12, Kitchatinov's P_false 0.315 implies |r| = 0.29 (E077 derivation), so **his area result is reproduced** (−0.28).
- Threshold profile (time from the minimum to reach fraction f of the min-to-max rise; r with A, f = 0.3 / 0.5 / 0.7 / 0.8):
  - area, 13-month: −0.45 / −0.46 / −0.38 / −0.49;
  - area, a=12: −0.39 / −0.40 / −0.43 / −0.45;
  - SN, 13-month: +0.16 / +0.05 / −0.00 / −0.11;
  - SN, a=12: −0.13 / −0.19 / −0.32 / −0.38.
  - Bootstrap 95% CIs for the area values (a=12) run from about −0.8 to between +0.1 and −0.05; n = 14, so individually these are marginal.
  - Area minus SN difference in r, paired bootstrap over cycles: at f 0.5, [−0.76, −0.00] (13-month) and [−0.56, +0.06] (a=12); at the peak, [+0.02, +0.94] and [+0.10, +0.90].
- Sensitivity to the minimum date: area minima are flat and near zero (S_min/A ≈ 0.02–0.06). Using SN-defined minimum dates instead of area's own changes the 13-month area profile to −0.10 / −0.29 / −0.22 / −0.39, because cycles 14 and 21 shift by ±0.7 yr. The a=12 area profile is unchanged (−0.37 / −0.40 / −0.42 / −0.43).
- Peak-date disagreement (area minus SN, 13-month): cycle 16 −2.0 yr, cycle 21 +2.1 yr, cycle 14 −0.7 yr; all others within ±0.6 yr. Area rise times: cycle 16 2.7 yr vs SN 4.7; cycle 21 5.2 vs SN 3.8.
  - Dropping cycles 16 and 21 moves the area peak r to −0.51 (13-month) and −0.57 (a=12) and leaves SN essentially unchanged (−0.50, −0.74).
  - The leave-one-out range for area is −0.41…−0.18 (13-month), and cycle 16 is the most influential single cycle.
- H16.1 (centroid of the region above 80% as the rise-time endpoint): SN −0.55 (13-month), −0.70 (a=6), −0.77 (a=12); area −0.23, −0.29, −0.57. The centroid is at least as anticorrelated as the argmax in SN, so in SN the effect is not just an argmax-picking artefact of flat tops.
- Karak & Choudhuri definition (Gaussian, my a=5 ≈ 1-yr FWHM; rise time from 0.2P to 0.8P, with P the amplitude):
  - cycles 12–23: SN −0.46 (87%), area −0.39 (79%), vs their −0.50 (90.16%) and −0.31 (67.3%). Close, but not exact: they used SN v1, an older area file, and their exact filter is unknown to me.
  - Extending to cycles 12–25: SN −0.31, area −0.49. The two indices swap places, and their peak-based r stays at −0.61 (SN) and −0.29 (area).

**Retrieved information:**
- Karak & Choudhuri 2011 (arXiv:1008.2931, read via https://ar5iv.labs.arxiv.org/html/1008.2931):
  - Definition and data: "we take the rise time to be the time during which the activity level changes from 0.2P to 0.8P", with all data sets "smoothed by a Gaussian filter with a FWHM of 1 yr". The quoted values are −0.50 (SN), −0.42 (group), −0.31 (area), and −0.33 (10.7 cm), cycles 12–23.
  - On filter dependence: "These results are very sensitive to the averaging bin size".
  - On the source of the discrepancy: "We believe that this discrepancy was caused mainly by not defining the rise time carefully". (E2/E3: a proceedings-length paper.)
- Dikpati, Gilman & de Toma 2008, ApJ 673 L99 (https://doi.org/10.1086/527360). The abstract says the effect "is not present in sunspot area data averaged in the same way", with a 13-rotation Gaussian running mean. The PDF text extraction is garbled ("r p 0.71 … r p 10"), but appears to give r = −0.71 for SN and r ≈ 10⁻⁴ for area. Body text: "the differences in timing of maxima are what leads to differences in rise time between spot number and area". (E2; I read only the search-tool extract, not the full PDF, and the exact area r is not verified.)

**Derivations:** none new beyond the correlations above.

**Inferences:**
- (moderate) "No Waldmeier effect in sunspot area" holds only for the peak-based rise time, and even there it rests mostly on two cycles (16 and 21) whose area maximum lands on a different hump than the SN maximum. By the peak-independent threshold measures, the area series shows an anticorrelation of similar size (≈ −0.4) to the peak-based SN values at 13-month smoothing. The area data therefore do not show the effect to be absent. They show that the peak-based statistic is fragile, which agrees with Karak & Choudhuri's reading and with Dikpati's own remark about the timing of maxima.
- (low–moderate) The two indices put the amplitude dependence in different parts of the rise. In SN it sits near the peak; in area it sits in the early and middle rise. That's suggestive, but with n = 14 the paired CI at f 0.5 only just reaches 0, and the 13-month area profile partly depends on the minimum-date choice. I would not yet call the profiles different.
- (weak) Kitchatinov's "artefact of the Wolf number definition" conclusion is not supported by these data as a claim about rise speed. It could still hold as a claim about the late-rise and peak part of SN (E077's top-20% concentration), since that's where SN and area differ most. Untested: whether the SN-specific late part comes from the 10·g term (group count) saturating differently from spot counts.

**Hypotheses:**
- H16.4: SN's flat early profile and late concentration come from the group-count term. Test: build g-only (×10) and spot-count-only series from SILSO's hemispheric/group data or the Hathaway group file, and run the same profile.
- H16.5: the area peak-time scatter (cycles 16 and 21) is a hemispheric double-peak effect. Test: the north/south area files on the same site (sunspot_area_north.txt / _south.txt, if present).

**Speculation:** a cycle's "true" peak may be ill-defined at the ±1–2 yr level for about one cycle in seven, in any index. If so, any peak-based WE1 statistic over 14 cycles has an irreducible spread of roughly ±0.2 in r. Untested; it could be checked by resampling the choice of hump.
**Unknowns:** Dikpati 2008's exact area r and filter details (full PDF not read); whether the area-vs-SN profile difference survives more cycles (group-number reconstructions back to cycle 1 would be needed, with their own calibration problems); the effect of the 1976 RGO→USAF/NOAA area splice on cycles 21–25 (not checked).
**Contradictions:** none with sources. My a=12 area r matches Kitchatinov, and my 0.2–0.8P values are within ~0.1 of Karak & Choudhuri. The apparent disagreement between those two papers is a difference of definitions, now reproduced on one dataset.
**Sources:** 1. Extended sunspot-area series (URL above). 2. SILSO SN v2 (E077). 3. Karak & Choudhuri 2011, arXiv:1008.2931. 4. Dikpati et al. 2008, ApJ 673 L99. 5. Kitchatinov 2026 (E077).
**Corrections to earlier entries:**
- **Correction (2026-11-17, to E077 H16.2):** H16.2 predicted that "in sunspot area the same threshold profile is flat at all f (no effect)". It is not flat: the area threshold correlations are ≈ −0.4 at f 0.3–0.8. H16.2 is not supported. E077's attribution of the H16.2 prediction to Kitchatinov was my extrapolation; he reports only the peak-based statistic.

**Self-evaluation (2026-11-17 ~7:52 AM PST):**
1. "Kitchatinov's area result reproduced (−0.28)": (b). Same data family, same filter, and the value matches his implied |r|.
2. "No-effect-in-area rests mostly on cycles 16 and 21": (b), with a caution. I chose these two cycles after seeing the peak-date table, which is a post-hoc selection. The leave-one-out range (−0.41…−0.18) is the cleaner statement, and it says no single cycle carries the effect. The drop-two figure should be read as illustrative, not as a test.
3. "Area threshold measures are ≈ −0.4": (b) as a point estimate. The CIs touch 0, and I stated that. Non-detection of a significant area effect is not being treated as presence either.
4. "The profiles differ between the indices": (b) as I finally worded it ("would not yet call them different"). The title's "reverse of the SN profile" is (a), a little stronger than the paired CIs justify.
5. "Kitchatinov's conclusion not supported as a claim about rise speed": (d). I have not tested his actual mechanism (a small-spot/large-spot mix over the cycle). It concerns SN vs area trajectories near the peak, which is exactly where the two differ in my data, so his mechanism and my result may be compatible.
6. Dikpati's area r: retrieved but not verified (garbled extraction), and flagged as such.
- Recurring patterns: the title tending toward the strongest phrasing (E077 "almost entirely") recurred mildly in item 4. E077's adjustment was applied: correlations are reported across smoothings, not as one value. The timestamp-as-forecast issue was avoided by reading the clock before writing.
- Adjustment: none new. When I drop "influential" cases chosen by inspection, report leave-one-out first and label the drop as post hoc.
