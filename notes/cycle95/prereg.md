# Cycle 95 pre-registration (written 2026-12-10 07:56 AM PST, before any cycle-95 computation)

Data: cycle92 na_gen.csv / ep_gen.csv (HURDAT2 first >=34 kt fix, EP east of 140W); cycle89 genesis.csv (IBTrACS since 1980, def=usa, t = days since 1980-01-01); NOAA PSL OMI-ERA5 (omi.era5.1x.txt, 1940-01-02..2023-08-31) — a different MJO index realisation than E132's omi.1x.txt; NOAA interpolated daily OLR (olr.day.mean.nc) if it can be read in time.
Method (inherited from E132 s1_mjo.py): Poisson GLM of daily EP genesis counts ~ year dummies + 3 seasonal harmonics [+ MJO state x season-third]; MJO state = octant of atan2(PC2,PC1) if amp>=1 else weak. Lags L = 1..7 (after) and -7..-1 (before), integer days. Ratio = observed / expected summed over trigger geneses.

## S1 — survivor H35.9 full follow-up on held-out years
1966-1987 has never been used for the *directional* NA->EP test (E131: 1988-2025; E132: 1991-2025).
Prediction (storm-driven): EP-after (L1..7) ratio for NA geneses west of 75W, under the OMI-ERA5 MJO GLM, <= 0.80. FAIL if >= 0.95. 0.80-0.95 = inconclusive. Before-direction expected 0.85-1.15.
Index check (not a test of H35.9): OMI-ERA5 GLM on 1991-2023 should give an after-ratio within 0.05 of E132's 0.70.
Caveat known in advance: pre-1988 EP best track is of lower quality (E131: within-basin core shallower).

## S2 — H35.10 (deficit concentrated in weak MJO) held-out
In 1966-1987, after-ratio (MJO GLM) for W75 NA geneses on weak-MJO days (amp<1) is lower than for active days by >= 0.15. FAIL otherwise.

## S3 — Kelvin-wave conditioning (if OLR readable)
Kelvin-filtered OLR (FFT space-time filter on 15S-15N symmetric component; eastward zonal wavenumbers 1-14, periods 2.5-20 d, equivalent depth 8-90 m), averaged 0-10N at 100-90W. State: active (< -1 sd), suppressed (> +1 sd), neutral; enters GLM as state x season-third alongside MJO. Years 1979-2023.
Storm-driven: W75 after-ratio <= 0.80. Kelvin explanation: >= 0.90. Between = inconclusive.

## S4 — removal vs delay (1966-2023, OMI-ERA5 MJO GLM)
D = sum(obs-exp) over L1..7 (negative). E = sum(obs-exp) over L8..21. Delay predicts E >= +0.5|D|; removal predicts E <= +0.25|D|; between inconclusive.

## Long shots (bold; expected to fail)
LS1 Indochina land-bridge analogue ("downstream storm steals monsoon westerlies"): Bay of Bengal genesis (IBTrACS usa, basin NI, lon >= 78E) on L1..7 after a WP genesis west of 135E (usa), 1980-2024, GLM year+harmonics (no MJO). PASS if after-ratio <= 0.80 (and before-ratio > after-ratio); FAIL if >= 0.95.
LS2 Australian land-bridge analogue: SI genesis at 100-135E on L1..7 after an SP/Coral Sea genesis at 142-170E (usa), 1980-2024, same GLM (seasons by July-June year). PASS <= 0.80, FAIL >= 0.95.
LS3 Westward displacement ("moisture theft" speculation of E132): EP geneses that occur on L1..7 after a W75 NA genesis form farther west than other Jun-Oct EP geneses of the same years, by >= 3 deg mean longitude (1966-2025; permutation of window membership within years). FAIL if difference < 1 deg or eastward.
