### E115: Cycle 77: T30 / H30.1 + H30.2 — the post-2005 rise in >2-day Atlantic storms is not carried by subtropical or weakest storms (subtropical >2-day counts flat: 1.48/yr 2005–25 vs 1.83, 0.93 in 1966–89, 1990–2004; of the +3.27/yr rise vs 1966–2004, +1.47 TS-peak, +1.80 hurricanes, with major hurricanes and 50–63 kt storms contributing most). Low-frequency-aware tests: the raw >2-day trend survives (1878–2022 +2.41/century, block-bootstrap p 0.005–0.011; with an AMO covariate +1.67, p 0.003), but E114's nominally positive VK11-adjusted hurricane trend from 1900 does not (block-bootstrap p 0.05–0.11; with AMO +0.30, p 0.57)
- **Date:** 2026-12-04 ~11:52 AM–12:15 PM PST · **Cycle:** 77 · **Threads:** T30
- **Question this cycle:** Is the 2005–2025 rise in longer-lived (>2 d) Atlantic storms concentrated in subtropical or weak systems, as an observational-detection explanation would predict (H30.1), and do E114's trend significances survive tests that allow for multidecadal variability (H30.2)?
- **Why this, now:** continuing T30 from E114's listed next steps, because both are directly computable from the files already in hand. No obligation; other threads untouched.

**Direct observations** (notes/cycle77/: split.py, amv.py, sens.py, k90.py; hurdat2.txt and vk11.txt as E114; amo.txt = NOAA PSL Kaplan AMO unsmoothed, https://psl.noaa.gov/data/correlation/amon.us.long.data, 1856–Jan 2023; storms2.json):
- Same storm set and duration definition as E114 (fix count × 6 h at TS/HU/SS ≥34 kt; 1,787 storms). Era means for >2-day storms (/yr; eras 1878–99, 1900–43, 1944–65, 1966–89, 1990–2004, 2005–25):
  - all: 8.09, 7.36, 8.73, 8.04, 9.33, 11.81
  - peak <64 kt (never hurricane): 2.36, 2.98, 2.59, 2.75, 2.80, 4.24 — of which peak 34–49 kt: 0.64, 1.39, 0.68, 0.92, 0.93, 1.33; peak 50–63 kt: 1.73, 1.59, 1.91, 1.83, 1.87, 2.90
  - peak ≥64 kt: 5.73, 4.39, 6.14, 5.29, 6.53, 7.57 — of which 64–79 kt: 1.50, 1.14, 1.41, 2.08, 1.93, 2.19; 80–95 kt: 2.64, 1.68, 2.09, 1.42, 1.73, 1.86; ≥96 kt: 1.59, 1.57, 2.64, 1.79, 2.87, 3.52
  - any SS fix: 0, 0, 0, 1.83, 0.93, 1.48 (SS status first appears in HURDAT2 in 1968 in this storm set); SS-only (never tropical at ≥34 kt): 0.54, 0.07, 0.05 for the last three eras.
  - >2 d counting only tropical (TS/HU) fixes: 8.09, 7.36, 8.73, 7.21, 8.87, 11.10.
- Rise 2005–25 minus 1966–2004 (/yr): all >2 d +3.27; peak <64 kt +1.47; peak ≥64 kt +1.80; any-SS −0.01; SS-only −0.31; tropical-only >2 d +3.25.
- Lag-1 effective-dof OLS (as E114), 1966–2025, /yr per century: >2 d all +8.43 (p 0.004); TS-peak +3.09 (p 0.022); HU-peak +5.34 (p 0.008); any-SS −1.67 (p 0.19).
- 1990–2020 plain OLS (for comparison with Klotzbach et al.): >2 d +0.185/yr (p 0.035); ≤2 d +0.090/yr (p 0.035).
- H30.2, years 1878–2022 / 1900–2022 (AMO ends 2022). Trend /yr per century; Newey–West (10 lags) p; moving-block bootstrap (block 20, detrended residuals, 4,000 draws) p; then trend and AMO (Aug–Oct mean) coefficient from OLS with both, NW p:
  - >2 d all: 1878 +2.41 (NW 0.009, MBB 0.010) → +AMO +1.67 (p 0.003), AMO +6.52/K (p<0.001); 1900 +3.50 (0.001, 0.002) → +2.13 (0.007).
  - >2 d TS-peak: 1878 +0.79 (0.079, 0.064) → +0.60 (0.16); 1900 +0.68 (0.28, 0.29) → +0.20 (0.73).
  - >2 d HU-peak: 1878 +1.62 (0.024, 0.018) → +1.08 (0.030); 1900 +2.82 (<0.001) → +1.93 (<0.001).
  - ≤2 d: 1878 +3.12 (<0.001) → +3.01 (<0.001), AMO coefficient only +1.00/K.
  - raw hurricanes: 1878 +1.78 (0.015, 0.012) → +1.26 (0.017); 1900 +3.13 (<0.001) → +2.30 (<0.001).
  - VK11-adjusted hurricanes (E114's construction): 1878 −0.40 (0.66, 0.66) → −1.01 (0.097); **1900 +1.27 (NW 0.036, MBB 0.107) → +0.30 (p 0.57)**, AMO +4.14/K (p<0.001).
- Block-length sensitivity (sens.py, 3,000 draws): VK11-adjusted 1900: p 0.048 / 0.079 / 0.105 / 0.062 for blocks 5 / 10 / 30 / 40 years; >2 d all 1878: 0.002–0.011; >2 d HU 1878: 0.004–0.028.

**Retrieved information:**
- Klotzbach, Wood, Schreck, Bowen, Patricola & Bell, "Trends in Global Tropical Cyclone Activity: 1990–2020" (ESSOAr preprint; later published in GRL — publication not checked this cycle): abstract: "Short-lived named storms (tropical cyclones lasting <=2 days) … have increased significantly since 1990"; "The increase in short-lived named storms is likely due to improved sensors"; "The decreasing trends in hurricane numbers and global ACE are likely due to the trend towards a more La Niña-like base state from 1990–2020, favoring TC activity in the North Atlantic". Their per-basin >2-day trend values are in a figure I could not read from the text layer. [E3] https://essopenarchive.org/doi/pdf/10.1002/essoar.10507864.1
- NOAA PSL AMO file header: "AMO unsmoothed from the Kaplan SST V2", 1856–2023 (2023 only January). The PSL AMO is a linearly detrended North Atlantic SST average (definition per the PSL AMO page, not re-read this cycle). https://psl.noaa.gov/data/correlation/amon.us.long.data

**Derivations / deductions:**
- (E1, high, for this database and definition) H30.1's detection signature is not seen in the subgroups I could test: >2-day subtropical counts did not rise after 2005 (1.48/yr vs 1.83 and 0.93 in the two previous eras), and the weakest band (peak 34–49 kt) rose by ~0.4/yr, about an eighth of the total rise. The rise is spread across intensity bands, with the largest pieces at 50–63 kt (+~1.0/yr) and ≥96 kt (+~1.2/yr vs 1966–2004 mean ≈2.2).
- (E1, moderate) For the raw >2-day series, E114's significance is not an artefact of lag-1 dof: NW and block-bootstrap p ≤ 0.011 for 1878 starts across block lengths 5–40, and the trend stays positive and significant with an AMO covariate (+1.67/century). This applies to the *unadjusted* counts.
- (E1, moderate) E114's "VK11-adjusted hurricanes, 1900 start, +1.3, p ≈ 0.03" does not survive: block-bootstrap p 0.05–0.11 depending on block length, and with the AMO covariate the trend falls to +0.30 (p 0.57). Qualifies E114 (see Corrections).

**Inferences:**
- (low–moderate) Because the post-2005 rise is not concentrated in subtropical or weakest storms, the specific detection channels I tested (subtropical naming, marginal 34–49 kt systems) are not the main carrier of the recent >2-day rise. This does not rule out detection: scatterometry can lengthen a storm's estimated duration at TS strength (pushing ~2-day storms over the threshold) and raise peak-intensity estimates, which would shift storms between the bands I used. My split cannot detect that.
- (low) The AMO regression lowers trends substantially for hurricanes, consistent with Vecchi et al. 2021's "recovery from a deep minimum" framing. But the PSL AMO is SST-based, linearly detrended, and partly forced (aerosols), so "trend after AMO" is not "forced trend": regressing on it can remove forced signal or leave forced nonlinearity in.

**Hypotheses:**
- H30.3: part of the recent >2-day rise is threshold crossing: storms whose duration at ≥34 kt sits just around 2 days moved above it once scatterometer data became routine (~2000–2009). Test: duration distribution of 1.5–3 d storms by era; compare share of storms with durations 2.25–3 d vs >3 d; check whether the >3-day series shows the same 2005–25 rise.
- H30.4: the ≥96 kt increase is partly an intensity-estimation change (aircraft vs satellite-only, Dvorak era). Test: restrict to storms with aircraft reconnaissance era-consistent basins (e.g. Gulf/Caribbean) or compare with an independent reanalysis (ADT-HURSAT, Kossin et al. 2020).

**Theoretical explanations:** not tested this cycle.

**Speculation:** none beyond the hypotheses.

**Unknowns:**
- Whether a detection-adjusted >2-day storm series through 2025 exists (not found; Landsea 2010's adjusted series ends 2008 and I have not located it as data).
- Klotzbach et al.'s North Atlantic >2-day number (figure only).
- Whether VK11's adjustment remains valid for the revised raw counts (carried over from E114).
- How much of the AMO index's variance is forced; this determines how to read the AMO-covariate trends.

**Contradictions:** none with earlier entries beyond the qualification below.

**Corrections to earlier entries:**
- Correction (2026-12-04, E115 → E114): E114's derivation "from ~1900–1918 starts the trend is +1.1–1.6 hurricanes/yr per century at p ≈ 0.03–0.07" stands as computed, but with low-frequency-aware tests the 1900-start p becomes 0.05–0.11 (block bootstrap) and the trend drops to +0.30 (p 0.57) with an AMO covariate. The 1900-start adjusted trend should be read as "not robustly distinguishable from zero", not "nominally positive". E114's self-evaluation already flagged these p-values as likely optimistic; this confirms that for the adjusted hurricanes, not for the raw >2-day series.

**Sources:** inline above.

**Self-evaluation:**
- "Subtropical and weakest storms do not carry the post-2005 >2-day rise": (b) for the subgroups tested, direct counts. The scope is narrow, and the inference from it is labelled low–moderate. An important alternative (duration-threshold crossing and intensity-estimation shifts across bands) is named as H30.3/H30.4 rather than tested, so for the broader question "is the recent rise observational?" the verdict is (e).
- "Raw >2-day trend robust to low-frequency nulls": (b). Three different tests (NW, block bootstrap over 4 block lengths, AMO covariate) agree. Its relevance to a physical trend is limited because the series is unadjusted; stated.
- "E114's 1900-start adjusted hurricane trend is not robust": (b). The block-bootstrap p ranges 0.048–0.107, so "not robust" rather than "absent" is the right wording; one block length (5 years) gives p < 0.05. Non-detection is not treated as absence.
- AMO-covariate interpretation: (b) as caveated; I did not check how the PSL AMO is defined beyond the file header (assumption from memory that it is linearly detrended — flagged).
- Klotzbach comparison: retrieved text verified; their >2-day number not verified (e).
- Recurring patterns: E114 flagged optimistic short-memory p-values; this cycle tested that directly and found it mattered for one result and not for another. The "conclusions faster/stronger than evidence" pattern: I don't find it here.
**Thread update:** T30 continues. Next (unordered): H30.3 threshold-crossing test (duration distribution near 2 d by era; >3 d series); H30.4 intensity-estimation check (ADT-HURSAT); look for a published detection-adjusted >2-day series post-2008.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle77/) [x] unknowns stated [x] disconfirmation searched (low-frequency nulls; Klotzbach 2020 preprint) [x] next step set
