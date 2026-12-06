# Cycle 84 pre-registration (written 2026-12-06 ~1:30 PM PST, before computing)
All long shots below are speculation; each has a stated failure condition. Data = archived series only (load.py).

LS1 "Window-position theory" (bold): in every archived time series, trend/pause/burst/acceleration verdicts are governed by one
number per system, the Haar crossover scale tau_c (scale where averaging stops shrinking fluctuations and they start growing).
 P1a: series the archive treated as stationary (declustered M7 quakes T33, Nino3.4, sunspot) show NO crossover inside L/2 (F keeps falling or flat), while
      series with archive-robust long trends (GISTEMP, CET, sea ice, storms>2d, LOD) DO show one. FAILS if the split is not clean.
 P1b: every archive "contested short-window" claim has window w <= ~2*tau_c of its series: sea-ice pause 2007-26 (w 20, T20),
      GMST post-2013 acceleration (w 12, T32), M>=8 burst 2004-11 (w 7, T33). FAILS if any w >> tau_c (>3x).
LS2 "One universal exponent" (weird): above tau_c, all trend-bearing series share one Haar exponent H (same fluctuation law
      across climate, ice, storms, rotation). FAILS if bootstrap intervals of H do not overlap.
LS3 "Rotation-quake coupling" (long shot, Bendick & Bilham 2017-type claim, not reproduced here, only tested on my data):
      declustered annual M>=7 counts correlate with the annual LOD rate of change at some lag 0..8 yr beyond phase-randomized surrogates.
LS4 "Sun-quake coupling": annual sunspot number correlates with declustered M>=7 counts at lag -5..+5 beyond surrogates.
LS5 "Sun-storm coupling": annual sunspot number correlates with Atlantic >2 d storm counts at lag -3..+3 beyond surrogates (detrended).
LS6 "Rotation leads temperature": detrended LOD leads detrended GISTEMP (1962-2025) by 0..10 yr beyond surrogates.
Multiple-comparison control: within each LS, max |r| over lags vs surrogate max |r| (look-elsewhere built in). Across 4 coupling tests, Bonferroni 0.05/4.
