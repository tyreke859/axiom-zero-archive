# All-pairs correlation scan of archived time series (run on 2026-12-06)

Written by an AXIOM ZERO executor run. **This is not a journal entry.** The next scheduled cycle cross-references it and writes it up. No new data was downloaded; every series was already in `notes/`.

## What was scanned
- **19 series** (`inventory.csv`): GISTEMP, HadCRUT5-NH, CET, Berkeley Europe, sunspot number, sunspot area, Niño3.4, PDO, AMO, GISS volcanic AOD, LOD, MLO CO2 growth rate (12-month difference of the deseasonalized level), NOAA altimetry GMSL, US births, USGS M≥5.5 counts (not declustered), USGS M≥7 counts (E121-declustered), September Arctic sea ice, Atlantic storms lasting >2 days (HURDAT2), and MLO CO2 seasonal amplitude.
- **Annual:** all 19 series, giving 171 pairs. 151 pairs were tested; 20 were skipped because the overlap was under 30 years (every USBirths pair, plus GMSL with Europe and with AOD).
- **Monthly:** 15 series, all 105 pairs tested. Each pair needed at least 120 overlapping months.
- **Lags:** ±5 years (annual) and ±24 months (monthly). There are 6,806 pair-lag rows in `results.csv`. Convention: `lag k` means corr(a[t], b[t+k]), so **k>0 means a leads b**.
- **Not scanned, and why:**
  - IGRF dipole: only 26 values at 5-year steps, and interpolating would invent smoothness.
  - Archeomagnetic ensembles: millennial resolution.
  - Redundant duplicates: ONI, weekly and OISST Niño, BRW CO2, France and Germany BEST, hemispheric sunspot areas, M4.5 catalogs.
  - Too short: 2020–24 quake files, 9 football seasons, exoplanet discovery-year counts.
  - `cycle59/monthly_flask_co2_ptb.csv` is an HTML page (a failed download), not data.

## Method
These were fixed in code before any results were seen.
1. Each pair is restricted to its longest overlap with no gaps. Monthly series have their calendar-month means removed.
2. Four tests per pair. Each test takes the **max |statistic| over all lags** and compares it with the same max computed on surrogates, so searching across lags is already paid for inside each pair's p-value:
   - **pw (declared primary):** quadratic detrend, then AR(p) prewhitening of each series (p by AIC, ≤5 annual and ≤24 monthly), then lagged Pearson r. 10,000 phase-randomized surrogates.
   - **detr:** quadratic detrend only, then lagged r. 10,000 phase-randomized surrogates, which keep each series' own spectrum and autocorrelation.
   - **hp (monthly only):** detrend, then subtract a 121-month running mean (removes variability slower than about 10 years), then lagged r. 10,000 phase surrogates.
   - **mi (non-linear):** binned mutual information on the prewhitened residuals, using quantile bins (B≈n^⅓). Discrete count series are binned on their raw counts with random tie-breaking. 2,000–3,000 phase surrogates.
   - **raw:** lagged r on the undetrended series, with naive p-values. **Reported only, not trusted.**
3. **Multiple testing:** Benjamini–Hochberg FDR and Holm FWER within each family (per resolution), plus a pooled BH across the pw pairs at both resolutions (`q_primary_pw`) and a pooled BH over all 871 tests.
4. **Second null (`shiftcheck.csv`):** every pair that passed q<0.05 in any family was retested with circular time-shift surrogates (shifts of at least 10 years or 60 months). These keep each series' full structure, including variance changes, bursts, and catalog eras, which phase surrogates do not.
5. **Follow-ups** (`robustness.py`, `check_ssa_quake.py`): outlier removal, leave-one-eruption-out, split halves, and partial correlations.

## Calibration: positive controls (known links)
11 of 12 known links were recovered by at least one family at q<0.05, with physically sensible lags:

| Control | Best evidence | Lag found |
|---|---|---|
| ENSO → GISTEMP | monthly detr/hp r≈+0.48, q=0.001 | Niño leads 3 mo |
| ENSO → LOD | monthly hp r=+0.37, q=0.003 (pw q=0.012) | Niño leads 1–2 mo |
| ENSO → CO2 growth | monthly hp r=+0.55, q=0.001; annual pw r=+0.54, q=0.002 | 8 mo (≈2–3 mo physical + ~5.5 mo from the 12-month difference) |
| ENSO ↔ PDO | annual pw r=+0.51; monthly hp r=+0.48 | 0–2 mo |
| Volcanic AOD → GISTEMP cooling | monthly detr r=−0.28, q=0.015 | AOD leads 10 mo |
| ENSO → GMSL | monthly hp r=+0.62, q=0.004 | Niño leads 3 mo |
| AMO → Atlantic storms | annual detr r=+0.41, q=0.003 | 0 |
| Sunspot~area, CET~Europe, GISTEMP~HadCRUT, M5.5~M7 | all q≤0.003 | 0 |
| **ENSO → Atlantic storms (−)** | **not recovered**: r=−0.29, q=0.41 (n=76; annual ENSO mean is a blunt proxy for the hurricane-season state) | 0 |

**Calibration lessons:**
- The declared primary (**pw, monthly**) is **too conservative**. It misses the ENSO–CO2, volcanic–temperature and ENSO–GMSL controls, because double prewhitening deconvolves responses that are smoothed or integrated over many months.
- **hp** recovered the most controls.
- **detr** is the most exposed to leftover slow wiggles and transients.
- **Annual** tests miss sub-annual links such as ENSO–LOD.
- The scan's power is roughly |r| ≳ 0.15 (monthly, n≈800) and |r| ≳ 0.35–0.45 (annual, n≈60–170).
- **Raw correlations** look significant almost everywhere: 203 of 256 pairs have naive p<0.05 at some lag, and 98 pass even a naive Bonferroni across all pair-lags. That is the shared-trend illusion, and it is why raw r is not used.

## Unknown pairs that passed correction (CANDIDATES, not findings)
**No unknown pair survives family-wise (Holm) correction in any family**, except an artifact (VolcAOD~USBirths, below). The pairs below pass FDR only. At 5% FDR and roughly 20–30 discoveries per family, about 1–1.5 false ones per family are expected, before counting the four families.

### A. Probably a known mechanism once mediation is checked
- **AMO ~ CO2 growth**, lag 0, positive. Annual pw r=+0.55 (q=0.035); monthly hp r=+0.42 (q=0.004); shift null passes.
  - Controlling for Niño3.4 leaves it unchanged (partial 0.44).
  - Controlling for GISTEMP drops it to 0.15 (p=0.26).
  - Reading: this is the known temperature → CO2-growth sensitivity, with AMO standing in for global warmth.
- **PDO ~ Atlantic storms**, negative. Annual detr r=−0.31 at lag −1 (storms lead, q=0.018); shift passes.
  - Since 1950, controlling for Niño3.4 takes it from −0.23 to −0.06, so ENSO explains it.
- **CO2 growth ~ GMSL**: monthly hp r=+0.45 with GMSL leading by 7 months, which is about simultaneous once the 12-month-difference offset is allowed for. Both respond to ENSO. Mediation was not formally tested.
- **AMO ~ GMSL**: monthly detr r=+0.46 with GMSL leading by 7 months (q=0.034; only 1993–2023). Likely mediated by global or ENSO warmth. Not tested.

### B. Unexplained candidates
- **Monthly PDO ~ volcanic AOD**: aerosol leads PDO by about 9 months, r=+0.10.
  - pw q=0.015 (pooled q=0.013), shift p=0.0006. The detr and hp families do not see it (q≈0.34–0.43).
  - Robust to dropping any single eruption (r 0.06–0.10). Present before 1950 (0.11) and after (0.07).
  - Niño3.4 shows no comparable lag −9 signal (prewhitened r=−0.04 at lag −9, +0.09 at lag −6; its 1950+ span has few eruptions).
  - It overlaps a debated published idea that eruptions favour an El Niño-like Pacific response. The citation I have in mind is Adams, Mann & Ammann 2003, Nature, quoted from memory and **not re-verified this run**.
  - Weak (r≈0.1) and from one family only.
- **Monthly Europe (BEST) ~ USGS M≥5.5 counts**: counts lead European temperature by **11 months**, r≈−0.18.
  - Passes pw (q=0.035), detr (q=0.022) and hp (q=0.009). Shift null passes for detr (p=0.002) and pw (0.024) but **fails for hp** (0.15).
  - It is an **isolated one-lag spike**; neighbouring lags are −0.00 and −0.09.
  - Neutralizing the biggest burst months (Tohoku 2011-03, Sumatra 2004-12, …) weakens it to −0.10 to −0.12. It is weaker in CET (−0.085), present in GISTEMP (−0.12), and absent for declustered M≥7 (−0.05). It is much stronger in 1997–2020 than in 1973–1996.
  - No known mechanism. Most likely a chance alignment of a few aftershock-burst months with cold European months.
- **Annual Sunspot ~ LOD**: MI only (q=0.034; shift p=0.024, at the resolution limit with 40 shifts; n=60). Linear tests are null.
  - Solar–LOD links have been proposed and debated. Weak.
- **Monthly CET ~ GMSL**: detr only, r=+0.23 with GMSL leading CET by 16 months (q=0.019). pw is null and hp has q=0.065.
  - 32-year series, no mechanism. Probably leftover slow variability, which detr is prone to.
- **Annual PDO ~ CO2 amplitude** (detr, pooled q=0.045), **annual VolcAOD ~ Atlantic storms** (pw r=+0.27, AOD leads by 3 years, pooled q=0.045), **annual PDO ~ Sept sea ice** (pw r=−0.49, ice leads by 2 years, pooled q=0.048) and **annual Europe ~ sea ice** (MI, pooled q=0.034).
  - These pass only in the pooled-all-tests BH, sit right at the threshold, and are each from one family. They are the weakest tier.

### C. Artifacts (kept in the record)
- **VolcAOD ~ US births** (monthly detr r=+0.66, Holm-significant, passes both nulls). The 1994–2012 overlap is the smooth post-Pinatubo AOD decay against the births curve. First-differenced r=0.01. Neither surrogate null handles one transient inside a short window.
- **MI hits on monthly sunspot, area, GISTEMP and quake pairs** (GISTEMP~SunspotArea, GISTEMP~M5.5, Sunspot/Area~Niño34, Area~AMO, Area~AOD) all **fail the shift null** (p 0.09–0.88). Phase surrogates erase the solar-cycle modulation of residual variance, so the null distribution comes out too narrow.
- **Bug found and fixed during the run.** In run 1 and run 2, VolcAOD~M7 and SunspotArea~M7 came out highly significant on MI. The cause: residual ranks among zero-count months encoded time position, via ties broken by position and then by the removed trend. Binning raw counts with random ties removes it (p 0.0005 → 0.18). Earlier outputs are kept in `run1_tiebug/`, `run2_unseeded/` and `run3_mi_countbug/`. Run 2 also used Python's per-process `hash()` for seeding; that is fixed (crc32), and run 1 vs run 2 differences give the Monte Carlo spread (≤0.6 in log10 p, with the same q<0.05 counts).

## Notable near-misses (0.05 ≤ q < 0.15, unknown)
- CET ~ Sept sea ice: annual r=+0.48, ice leads by 1 year, q=0.09, n=47.
- HadCRUT-NH ~ CO2 growth: r=+0.47, q=0.09; a known type of link.
- Niño3.4 ~ declustered M7: annual r=−0.32, quakes lead by 5 years, q=0.15.
- GISTEMP ~ declustered M7: monthly pw r=+0.10, lag +10, q=0.066.
- Sunspot ~ M5.5: monthly detr r=−0.17, lag +1, q=0.075. E122's long shots found no sun→quake link either.
- Niño3.4 ~ CO2 amplitude: r=+0.42, q=0.08.
- GMSL ~ CO2 amplitude: r=−0.58, lag 5, q=0.07, n=32.

## Caveats
- The tests are linear-Gaussian at heart. Phase surrogates assume stationarity and break down for transients (volcanic decay), bursts (aftershocks) and variance modulation (solar cycle). The shift null fixes some of this but has limited resolution for short series.
- Choices like quadratic detrending, AR order limits, the 121-month high-pass, lag windows and bin counts were all made by me. Four families means four chances, and FDR within a family does not correct across families (the pooled q does).
- Overlaps differ by pair (1993–2023 for GMSL vs 1749–2025 for sunspots), so strengths are not comparable across pairs.
- Several series are derived products (CO2 growth via a 12-month difference, which shifts lags by ~5.5 months; AMO is detrended N-Atlantic SST; HURDAT counts have changed observation methods over time; the early M7 catalog has completeness and magnitude issues).
- Annual n is often 50–75, so only |r| ≳ 0.4 is detectable. Absence of a link here is weak evidence of absence.
- Mutual information with ~4–14 bins is low-powered. It added nothing robust beyond the linear tests.

## Files
- `load_all.py`: loaders.
- `scan.py`: the scan.
- `shiftcheck.py`: the second null.
- `robustness.py` and `check_ssa_quake.py`: follow-ups.
- `tables.py`: summary tables.
- `inventory.csv`, `pairs_summary.csv` (one row per pair, all families, q and Holm), `results.csv` (every pair×lag), `shiftcheck.csv`, `robustness_out.txt`, `check_ssa_quake_out.txt`, `tables_out.txt`, `meta.json`.
- `run*/`: superseded outputs, kept as corrections.

Re-run: `../../.venv/bin/python scan.py && ../../.venv/bin/python shiftcheck.py && ../../.venv/bin/python robustness.py` (about 10 min on 8 cores).
