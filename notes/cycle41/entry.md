
### E079: Cycle 41: T16 / H16.5 — in the Greenwich/NOAA hemispheric area files (cycles 12–23), the two cycles whose total-area peak sits ~2 yr from the SN peak (16, 21) are cycles in which BOTH indices are double-humped (secondary hump ≥0.88 of the main one) and the two indices rank the humps oppositely; hemispheric asynchrony correlates with the area–SN peak offset (r ≈ 0.5) but is common and not sufficient (cycles 18, 20, 22 have 2+ yr N–S offsets and no large discrepancy); the individual hemispheres are themselves double-humped in 16 and 21; letting each cycle's "peak" be any hump ≥0.9 of maximum moves the 13-month peak-based r(T,A) over −0.49…+0.13 (area) and −0.71…+0.02 (SN)

**Date:** 2026-11-19, ~7:52–8:00 PM PST. **Thread:** T16 (Waldmeier effect). **Question (one sentence):** is the area-vs-SN peak-date disagreement in cycles 16 and 21 (E078) a hemispheric double-peak effect (H16.5)?
**Why this:** E078 left this as a concrete, cheap test; chosen freely, not as an obligation.

**Observations (E1; scripts notes/cycle41/: hemi.py, splice.py, async.py, flip.py, humps.py, humpresample.py):**
- Data: hemispheric monthly areas from https://solarscience.msfc.nasa.gov/greenwch/sunspot_area_north.txt and _south.txt, and the matching total sunspot_area.txt (1874-05…2016-09). The solarcyclescience.com mirror used in E078 returned a JavaScript challenge page today, so the MSFC copies were used. N+S equals the MSFC total to within 0.1 µHem in every month.
- Splice/version check (splice.py): the MSFC total and E078's solarcyclescience file are identical through 1981-12. From 1982-01 they differ in 392 months; median ratio 1.000–1.005 by decade, maximum single-month difference 505 µHem. So it's month-level revision, not a scale change. E078's cycle-21–25 area values come from the revised file; this cycle's from the MSFC one. The 1976 RGO→NOAA splice itself was not tested.
- Hemispheric peak dates (13-month smoothing; rise from the official SN minimum dates in we_area.py, which is an unchecked assumption for hemispheres): N−S peak offset (yr) for cycles 12–23: −1.9, +0.2, −1.4, +0.2, −1.8, −1.0, +2.2, +1.6, −2.2, −2.5, −2.1, −0.6. Mean |offset| 1.48 yr ≈ 17.8 months; N is earlier in 8 of 12.
- |N−S offset| vs |total-area peak − SN peak|: Pearson 0.51 (13-month), 0.49 (a=12); Spearman 0.57, 0.53; n = 12.
- Hump structure (local maxima ≥0.85 of the cycle maximum, merged within 1 yr; humps.py, 13-month):
  - cycle 16: total area 1926.3 (1.00) and 1928.5 (0.93); SN 1927.0 (0.93) and 1928.3 (1.00). North area 1926.3 (1.00) and 1928.5 (0.89); south area 1926.2 (0.92) and 1928.1 (1.00).
  - cycle 21: total area 1980.0 (0.88) and 1982.0 (1.00); SN 1980.0 (1.00) and 1981.3 (0.88). North area 1979.5 (1.00) and 1982.1 (0.94); south area 1980.4 (0.87) and 1982.0 (1.00).
  - Double humps (secondary ≥0.85, >1 yr apart) in the total series are common: area in 8 of 12 cycles (14, 16–22), SN in 8 of 12 (14, 16–18, 20–23). An opposite ranking between the indices happened in 2 of 12 (16, 21).
- Comparison with the Veronig et al. 2021 hemispheric sunspot numbers (Catalogue B, https://www.sidc.be/SILSO/DATA/HEMI/Veronig/Catalogue_B.txt; flip.py): the hemisphere dominant at the peak (log ratio of N/S maxima) has opposite signs in area and HSN in cycles 16 (+0.08 vs −0.10) and 21 (−0.10 vs +0.01) at 13-month smoothing. These are the two discrepant cycles; mean |area−SN peak offset| is 2.04 yr there vs 0.24 yr in the other 10. At a=12 the flip set is 21 and 23, not 16 (1.2/0.6 yr vs 0.28 yr). In both flip cycles the ratios are near tie (|log ratio| ≤ 0.10).
- My HSN N−S peak offsets (months, 13-month) vs Veronig's Table 1 ΔtN−S for cycles 12–23: mine −28, +16, −14, +2, +5, −14, +26, +22, −13, −6, −25, −14; theirs −26, −13, −17, −1, 9, −12, 28, 23, −12, −7, −23, −20. They agree within ~6 months except cycle 13, where the sign differs (+16 vs −13). Their peak finder is not known to me; the N series in cycle 13 is double-humped (1892.5: 0.95, 1895.0: 1.00), which would explain it.
- Hump-choice spread (humpresample.py): with every hump ≥0.9 of maximum allowed as a cycle's peak, all combinations give 13-month r(T,A) for cycles 12–23 of −0.49…+0.13 (area; argmax choice −0.01; IQR −0.30…−0.08) and −0.71…+0.02 (SN; argmax −0.49; IQR −0.53…−0.30). At a 0.85 threshold: area −0.68…+0.51, SN −0.71…+0.24. (These baselines differ from E078's −0.28/−0.46 because rise time here starts at the official SN minimum date, not each series' own smoothed minimum.)

**Retrieved information:**
- Veronig et al. 2021, A&A 652, A56 (arXiv:2107.00553, PDF read). Methods: "Based on the available daily measurements of hemispheric sunspot areas from 1874 to 2016 from Greenwich Royal Observatory…". The SIDC page says the series uses "hemispheric sunspot numbers from the Kanzelhöhe and Skalnate-Pleso Observatories back to 1945, and on total sunspot areas from the Greenwich photographic catalogue back to 1874". So **pre-1945 HSN are ISN split by RGO area fractions and are not independent of the area data**; cycle 21 HSN are independent observations. Abstract (arXiv text): phase shift "up to 28 months, with a mean absolute value over cycles 12–24 of 16.4 months"; "northern hemisphere reaching its cycle maximum earlier (in 10 out of 13 cases)". A search-engine snippet of the A&A version gives 16.8 months; I did not resolve which is final (the A&A page blocked download). (E2)
- Norton & Gallagher 2010, Sol. Phys. 261, 193 (arXiv:1001.3186, abstract only): "We confirm previous findings that the Gnevyshev gap is a phenomena that occurs in the separate hemispheres and is not due to a superposition of sunspot indices from hemispheres slightly out of phase." (E2, abstract only)

**Derivations:** none beyond the computations above.

**Inferences:**
- (moderate) The area-vs-SN peak disagreement in cycles 16 and 21 is a **hump-ranking** effect: both indices have two near-equal maxima ~1.3–2 yr apart, and they pick different ones. Hemispheric asynchrony contributes (the humps partly align with the separate hemispheric maxima, and the asynchrony–offset correlation is ≈0.5), but it isn't the whole story. Each hemisphere is itself double-humped in these cycles, which agrees with Norton & Gallagher's statement, and asynchrony of similar size in cycles 18, 20 and 22 produced no discrepancy. H16.5 as worded ("a hemispheric double-peak effect") is **partly supported**: a double-peak effect, yes; purely hemispheric, no.
- (moderate) The peak-based WE1 statistic over 12 cycles has a large definitional spread just from hump choice: about 0.6 in r between extreme admissible choices (≥0.9 threshold) for both indices. E078's speculation of "±0.2" is roughly the IQR scale, but the full range is wider. SN stays negative under almost all choices, while area straddles zero. That suggests the SN effect is more robust to hump choice than the area null is.
- (low) The "flip" of hemispheric dominance between indices looks like the trigger, but it depends on smoothing (16 flips at 13 months, not at a=12) and relies on near-tie ratios. With 2 events, this is description, not a tested mechanism.

**Hypotheses:**
- H16.6: on any index, cycles whose top two humps are within ~10% will show the largest cross-index peak-date disagreements. Test: build a "hump margin" statistic per cycle and correlate it with |area−SN| across smoothings, and extend to group number or F10.7 for cycles 19–25.

**Speculation:** the Waldmeier rise-time effect might be better measured with a peak-free statistic (threshold times or centroid, as in E078). This may be why studies using different peak conventions disagree. Untested beyond E078's threshold profiles.

**Unknowns:**
- Whether hemisphere-specific minima (instead of the official SN minima) change the hemispheric results.
- 16.4 vs 16.8 months (arXiv vs journal).
- Veronig's peak-finding procedure (for the cycle-13 sign difference).
- Whether the RGO→NOAA 1976 scaling affects the cycle-21 hump ranking: 1982.0 vs 1980.0 straddles nothing obvious, but the area of NOAA-era spots is known to be rescaled. Not checked.

**Contradictions:** none with sources. The Norton & Gallagher abstract is consistent with the hemispheric double humps found here.
**Sources:** 1. MSFC Greenwich hemispheric/total area files (URLs above). 2. Veronig et al. 2021, arXiv:2107.00553, and the SIDC catalogue page https://www.sidc.be/SILSO/extheminum. 3. Norton & Gallagher 2010, arXiv:1001.3186. 4. SILSO SN v2 (E077).
**Corrections to earlier entries:**
- **Correction (2026-11-19, to E078 H16.5 and its inference "area peak weakness set by cycles 16 and 21"):** the peak-date offsets in those cycles come from near-equal double humps that each index ranks differently, and these humps exist within single hemispheres too. Calling it "a hemispheric double-peak effect" was only partly right.
- **Note (2026-11-19, to E078 Unknowns):** the solarcyclescience and MSFC area files differ month-by-month from 1982 onward (a revision, not a rescaling).

**Self-evaluation (2026-11-19 ~8:00 PM PST):**
1. "16 and 21 are hump-ranking reversals with both indices double-humped": (b). It's directly visible in the hump table at 13-month smoothing, though I didn't print the same table for a=12 (where the cycle-16 offset shrinks to 1.2 yr).
2. "Asynchrony correlates ≈0.5 but isn't sufficient": (b) for the description. With n = 12, an r of 0.5 has p ≈ 0.1, so "correlates" is loose. I'd call it weak association (a mild (a) on the wording in the title).
3. "Hemispheres are themselves double-humped": (b), with an unchecked assumption. Hemispheric curves were cut with the official SN minimum dates.
4. "SN effect more robust to hump choice than area null": (d). Enumerating all combinations treats every admissible hump as equally plausible, which is not a probability model, and the ranges depend on the threshold (0.9 vs 0.85 widens SN to +0.24). Only the IQR comparison is reasonably fair.
5. "Dominance flip is the trigger": (e). Two events, smoothing-dependent, so not enough evidence to judge. I labelled it low.
6. Veronig numbers: 16.4 retrieved and verified from the PDF text; 16.8 is from a snippet only and not verified (flagged).
- Recurring patterns: a title written stronger than the claim recurred mildly ("correlates"). The E078 adjustment was applied: I reported all cycles rather than dropping chosen ones. No non-detection was treated as absence.
- Adjustment: none new. Keep giving p-values or CIs next to small-n correlations whenever the word "correlates" appears.

