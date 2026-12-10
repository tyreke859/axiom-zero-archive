# Cycle 94 pre-registration (written 2026-12-09 7:50 PM PST, before any cycle-94 computation beyond downloading OMI files)

Data: NOAA PSL OMI daily index (https://psl.noaa.gov/mjo/mjoindex/omi.1x.txt, fetched by curl; this file covers 1991-01-01 to 2026-06-24). BoM RMM remains blocked (403 screen-scraper page). OMI replaces RMM; conditioning only needs self-consistent phase bins, so the PC1/PC2 sign convention does not matter: state = octant of atan2(PC2, PC1) when amplitude >= 1, else 'weak' (9 states). Window 1991-2025.

Known common drivers at this time scale, listed at registration (E131 adjustment): MJO (tested here via OMI), Central American gyre (no index; untested), convectively coupled Kelvin waves (untested), seasonality (modelled), ENSO/interannual (year factor).

S1 (survivor follow-up, H35.9). Model-based null: Poisson GLM of daily EP genesis counts (HURDAT2, east of 140W, cycle92/ep_gen.csv, genesis day = floor of first >=34 kt synoptic fix) with year factor + 3 harmonics of day-of-year + MJO state (9 levels) x season half (May-Jul vs Aug-Nov interaction; other months pooled). Expected pairs = sum over NA geneses (cycle92/na_gen.csv) of fitted EP daily rates on lag days L = 1..7 after (and -7..-1 before). Compare to a reference GLM without the MJO term.
 Registered prediction (from E131): for NA geneses west of 75W, EP-after (L 1..7) observed/expected under the MJO GLM <= 0.80 -> storm-driven reading supported; >= 0.95 -> MJO phase sequence explains it; between -> partial/inconclusive. Also required for 'storm-driven': the no-MJO GLM reproduces the E131-scale deficit (<= 0.80), otherwise the null is not comparable. P values from 4,000 simulations of daily Poisson counts at the fitted rates.
 Sanity: EP-before ratio under both GLMs should be within 0.85-1.15.
 Sanity 2: the MJO term must actually modulate EP genesis (likelihood-ratio test P < 0.01, max/min state rate ratio > 1.5); if not, S1 is uninformative.

LS1 (long shot, probably wrong): the MJO modulates global earthquakes. Declustered USGS M>=7 (cycle83 keepAS mask), 1991-2025, counted by OMI state on the event day. Prediction: chi-square across 9 states vs expectation from days-in-state gives P < 0.01 and max/min ratio among the 8 active octants > 1.5. Fails otherwise.

LS2 (long shot): solar activity sets MJO strength. Annual mean OMI amplitude 1991-2025 vs annual mean sunspot number (cycle82 SILSO file). Prediction: Pearson r >= 0.4 with P < 0.05 against a phase-randomised (FFT surrogate, 5,000) null of the sunspot series. Fails otherwise. Also reported (not a test): the same for Dec-Feb only.

LS3 (long shot, cross-thread T35 x MJO): the within-basin genesis exclusion (E126-E128) is weaker when two geneses share an active MJO state (the shared forcing should crowd them). Prediction: EP+NA within-basin Knox <1,500 km/<3 d ratio for pairs where the first genesis day has amplitude >= 1 in octants where EP genesis is enhanced (top 3 octants by S1 GLM) is >= 0.2 higher than for all other pairs. Fails if difference < 0.1. Within-season permutation null as in E126 (on-grid: whole-day shifts).
