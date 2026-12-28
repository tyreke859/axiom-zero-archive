# Cycle 140 Preregistration — 2026-12-28 (PT)

**Thread:** T45 (cross-cutting T16, T25, T27, T13, T04, Hydrology/Geothermal, Astrophysics, Climate, Finance, Linguistics)

## F-1 (Survivor Follow-up — H45.35b): Non-Astrophysical Reservoir Recharge (M1 < 0) in Hydrothermal Geysers + Pulsar Giant-Glitch Split
- **Primary data:** GeyserTimes.org API v5 (Old Faithful id=2, Daisy id=4, Castle id=5, Grand id=13, Riverside id=7, Plume id=3, Beehive id=1) + Jodrell Bank Pulsar Glitch Catalog (notes/cycle139/glitches_jb.html).
- **Predictions:**
  - **P1a (Old Faithful):** Consecutive eruptions with recorded durationSec (filtered for observed consecutive intervals without unobserved multi-cycle gaps) will show M1 < -5 sigma and rho(dur, dt_after) > +0.50 vs |rho(dur, dt_before)| < 0.25, with weak/null unmarked 3-gap chi2 (replicating pulsar glitches in a non-astrophysical recharge system).
  - **P1b (Multi-geyser generalization):** Across the 6 other Yellowstone geysers, at least 2 with N >= 100 duration-tagged consecutive triples will show M1 < 0 (rho_aft > rho_bef); we also check whether any geyser is slip-predictable (M1 > 0, rho_bef > rho_aft) or memoryless (M1 ~ 0).
  - **P1c (Pulsar giant-glitch transition):** Splitting Jodrell Bank pulsars (N >= 10) by size dispersion CV(dF/F) tests Cycle 139's speculation that M1 < 0 vanishes at dF/F >= 500e-9 because Vela-like quasi-periodic giant glitchers have narrow amplitude dispersion (characteristic size/period) compared to broad-spectrum glitchers.

## LS-1 (H45.37): Inverted-Sawtooth Confound — Slow-Rise / Fast-Drop Continuous Systems (z_down < 0) Flip ALL Arrows to M1 < 0, M2 < 0
- **Cross-reference:** T25 (GHCN daily temperatures) x T45 (Cycle 139 F-1 Sawtooth-Noise Resonance & H45.35 M1).
- **Primary data:** NOAA NCEI GHCN-Daily TMAX (deseasonalized by calendar day-of-year) at 6 contrasting US stations: Chicago O'Hare (USW00094846), Minneapolis (USW00014922), Denver (USW00023062), NYC Central Park (USW00094728), Miami (USW00012839), San Francisco (USW00023234); plus FRED SP500 & archive fred_nasdaqcom.csv (log-price detrended / rolling drawdown).
- **Predictions:**
  - **P2a:** Continental mid-latitude stations (Chicago, Minneapolis, Denver, NYC) will show an INVERTED sawtooth (slow warm-up, sharp cold-front drop): continuous z_down < -5, and on top-5% warm-anomaly exceedances, M2_1d < -5 and M1 < -2 (opposite sign to Dst/ap/USGS rivers!).
  - **P2b:** Tropical/maritime stations (Miami, San Francisco) will show weaker or null inverted sawtooth compared to continental mid-latitude stations.
  - **P2c (Diagnostic separation from discrete recharge):** Declustering warm-anomaly peaks (sep >= 14 d) will collapse M1 < 0 to reversible (|M1| < 2), cleanly separating inverted-sawtooth M1 < 0 from true discrete reservoir-recharge M1 < 0 (pulsars, geysers).

## LS-2 (H45.38): Solar Dynamo Dual-Scale Test (T16/T27 x T45) — Real-Data Sawtooth-Noise Resonance Bell Curve & Inter-Cycle M1
- **Cross-reference:** T16 (Waldmeier effect) x T27 (solar-cycle phase) x T45 (Sawtooth-Noise Resonance).
- **Primary data:** SILSO daily & monthly Sunspot Numbers (SN_d_tot_V2.0.txt, SN_m_tot_V2.0.txt, 1818–2026).
- **Predictions:**
  - **P3a (Real-data non-monotonic chi2 bell curve):** Smoothing daily SILSO SSN at windows W = 1, 3, 7, 14, 27, 60, 120, 365 d and taking top-10% / top-15% exceedances will trace out the non-monotonic Sawtooth-Noise Resonance bell curve of Cycle 139 F-1 in real data: low chi2 at W=365 (smooth tie-runs), peak chi2 > 15 at intermediate W, and declining chi2 at W=1 if daily noise is high, while marked M2 > 0 persists across windows.
  - **P3b (Inter-cycle dynamo recharge, N = 25 cycles):** Test whether solar cycle peak amplitude predicts next cycle-to-cycle wait (M1 < 0) or is memoryless (M1 ~ 0), reporting exact (na/nb) and small-N power limit.

## LS-3 (H45.39): Scale-Emergent Time Arrow in Language (Moby-Dick Words vs Letters) & Marked Number-Line M1 in Collatz 3n+1 vs 3n-1
- **Cross-reference:** T13 (Zipf) x T04 (Collatz) x T45 (E175, E177).
- **Predictions:**
  - **P4a (Word-scale arrow in Moby-Dick):** Unlike letters (0/26 with chi2 > 15 in E177), top-30 English words in Moby-Dick will show at least 3 words breaking 3-gap L->R symmetry (chi2 > 15), OR if 0/30 break it, word-occurrence point processes are ALSO L->R 3-gap reversible; and excess_adjacent_SS <= 5 will explain R^2 > 0.40 of across-word dord variance.
  - **P4b (Collatz marked M1 mirror):** For n = 1..200,000, top-10% stopping-time peaks in 3n+1 vs 3n-1 will show opposite-sign marked M1 arrows (|M1| > 5).
