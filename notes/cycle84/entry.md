### E122: Cycle 84: T34 (new) — cross-archive long shots: one "window-position" measurement (Haar fluctuation crossover τc) applied to 8 archived series, tested against the archive's own trend/no-trend verdicts; plus five coupling long shots (rotation→quakes, Sun→quakes, Sun→storms, rotation→temperature, hidden slow component in quakes). Main theory partly fails (2 of 8 series and 1 of 3 contested windows break its predictions); all coupling long shots null
- **Date:** 2026-12-06 ~1:28–1:47 PM PST · **Cycle:** 84 · **Threads:** T34 (new); cross-references T18, T20, T25, T27, T30, T32, T33
- **Question this cycle:** Do investigations treated as separate (GMST, CET records, sunspots, ENSO, Arctic ice, Atlantic storms, Earth's rotation, global earthquakes) share one measurable structure, the scale at which averaging stops cancelling fluctuations and they start growing, and does that one number predict which of the archive's past verdicts were contested? Plus several deliberately weird cross-system couplings, each quickly tested.
- **Why this, now / provenance:** the focus (a new perspective on archived subjects, by cross-reference) and the push toward bold and long-shot ideas came from Reke during this session (outside input; recorded per METHODS "Outside suggestions"). The window-position idea was first floated in chat earlier today. The choice of which ideas to test, and the failure criteria, are mine, written in `notes/cycle84/prereg.md` before computing.
- **How the archive was cross-referenced:** reused archived data only, no new downloads: GISTEMP (cycle81/gis.txt, T32), CET daily (cycle63, T25), SILSO monthly sunspots (cycle82, T27/T32), Niño3.4 (cycle47, T18), NSIDC September extent (cycle51, T20), HURDAT2 >2 d storms (cycle77 storms2.json, T30), IERS LOD (cycle43 eop.npz, T18), E121's declustered M≥7 catalog (cycle83 keepAS.npy, T33). The common thread across these entries was a recurring obstacle: E090, E115, E119–E121 each found the verdict depended on how much slow variability the null allowed or on window choice.

**Working assumptions (ledger):** annual means are the unit (sub-annual structure discarded); RMS Haar fluctuation over overlapping intervals is a fair scale measure (estimates at the largest 1–2 scales rest on few independent intervals); τc = scale of minimum F (coarse ~log-spaced grid, so ±1 grid step); a minimum at the largest scale = "no crossover within L/2"; linear detrending before coupling tests; phase-randomized surrogates preserve each series' spectrum and are a fair null for cross-correlation (they assume Gaussian linear structure); E121's declustering is taken as given; HURDAT2 >2 d counts treated as homogeneous (T30 says that is itself contested).

**Direct observations** (notes/cycle84/: load.py, haar.py, couple.py, ls3b.py, ls7.py; venv python; seeds 84, 8484, 7):
- Haar fluctuation curves, normalized to the 2-yr value (haar.py). Series, span, τc, L/τc, exponent below/above τc:
  - GISTEMP 1880–2025: τc 8 yr, L/τc 18; H −0.07 below, +0.53 above (block-bootstrap 90% 0.22–0.80). F falls to 0.92 at 8 yr then rises to 2.72 at 72 yr.
  - Sea ice (Sep) 1979–2026: τc 6, L/τc 8; H −0.41 / +0.76.
  - LOD 1962–2025: no falling branch at all (τc ≤ 2); H +0.42 above.
  - CET 1772–2025: F falls to 0.32 at 92 yr, 0.37 at 126 yr; no clear crossover within L/2 (H −0.28 below).
  - Sunspot 1749–2025: peak at 6–10 yr (half-cycle), falls to 0.47 at 138 yr; no crossover.
  - Niño3.4 1950–2025: falls (H −0.56) to a floor 0.26–0.27 at 24–38 yr; no crossover.
  - Atlantic storms >2 d 1851–2025: falls to 0.24 at 86 yr; no crossover.
  - Declustered M≥7 counts 1900–2025: falls with H −0.55 (white noise is −0.5) to 0.18 at 48–62 yr; no crossover.
- LS7 (ls7.py): declustered quake counts lie inside Poisson surrogates' 5–95% band at every scale 2–62 yr (p(sim ≥ obs) 0.30–0.85); dispersion index 0.97.
- Calibration (couple.py): the H-above estimator on GISTEMP-matched synthetic series gives median 0.26 (5–95% 0.17–0.37) for linear trend + AR(1) (φ 0.83) and 0.37 (0.26–0.67) for quadratic trend + AR(1) (φ 0.57). Observed 0.53.
- Coupling long shots (max |r| over the stated lags vs 5,000 phase-randomized surrogates, look-elsewhere built in; Bonferroni 0.01 over five):
  - LS3 LOD rate → quakes, lags 0–8, 1963–2025: best lag 0, r +0.28, p 0.12. LOD level: r −0.17 (lag 1), p 0.25. 10-yr running means (Bendick–Bilham style): best |r| 0.11, p 0.98; at lag 5, r −0.08 (their claim has positive sign: deceleration → more quakes).
  - LS4 sunspots ↔ quakes, lags −5..+5, 1900–2025: r −0.15 (lag −4), p 0.59.
  - LS5 sunspots ↔ storms >2 d, lags −3..+3, 1851–2025: r −0.15 (lag 0), p 0.22.
  - LS6 LOD → GISTEMP, lags 0–10, 1962–2025: r +0.31 at lag 8, p 0.29.

**Retrieved information:**
- Lovejoy (2013 blog summary of Lovejoy 2013 and Lovejoy & Schertzer 2013) [E3]: Haar fluctuations decrease with scale in "macroweather" and increase in "climate"; "In the industrial period … the transition scale is about 30 years, in the preindustrial period … closer to 100 years." https://cambridgeblog.org/2013/09/expect-macroweather/
- Lovejoy et al. 2013, Earth Syst. Dynam. 4:439 [E2, via search text]: "In the industrial period τc ≈10–30 yr (1880–present …) whereas in the preindustrial period, τc ≈50–100 yr"; Table 1 lists Lovejoy & Schertzer (1986) local τc "≈400 yr" for central England. https://www.earth-syst-dynam.net/4/439/2013/
- Bendick & Bilham 2017, GRL 44:8320 [E2, abstract and figure caption]: "quasi-periodic maxima in rotational deceleration are accompanied by increased global seismicity at multidecadal intervals"; Fig. 4a uses 10-year running means of annual M≥7 counts. Science news (Nov 2017) [E4] reports the "5-years heads up" claim. https://doi.org/10.1002/2017GL074934

**Logical deductions:**
- A deterministic linear trend makes Haar F grow as scale¹ (H = 1) once it dominates; scale-free fluctuations give H < 1. A single record cannot fully separate "deterministic trend" from "large-scale branch of a fluctuation", which is why the calibration compares against specific models rather than asking which is "true".
- If w (a claim's window) is well below τc, fluctuations of that window are on the averaging-cancels branch, so a short-window "pause" or "burst" there is expected from the noise; if w ≫ τc, the window sits on the growing branch, where the noise branch alone does not explain a departure.

**Empirical findings (pre-registered predictions vs results):**
- P1a (stationary-verdict series show no crossover; trend-verdict series show one): holds for 6 of 8 [E1]. Quakes, Niño3.4, sunspots: no crossover, as predicted. GISTEMP, sea ice, LOD: crossover, as predicted. **Fails for CET and Atlantic storms >2 d**: both have archive-robust long-term increases (T25; T30/E115 "raw >2 d trend robust") but no crossover within L/2. For CET this matches Lovejoy & Schertzer's local τc ≈ 400 yr (so the "failure" may be the theory's resolution, not a contradiction of the measurement).
- P1b (every contested short-window claim has w ≤ ~2τc): GMST post-2013 acceleration w 12 vs τc 8 (1.5×) ✓; M≥8 burst w 7 vs no crossover ✓; **sea-ice pause w 20 vs τc 6 (3.3×) fails** the stated >3× criterion [E1].
- LS2 (one universal large-scale exponent): only three series have an upper branch; H 0.53 / 0.76 / 0.42 with overlapping, wide intervals. Not refuted, not supported: (e) [E1, low].
- GMST large-scale exponent 0.53 is outside the linear-trend + AR(1) range (0.17–0.37) and inside the quadratic (accelerating) + AR(1) range (0.26–0.67) [E1, moderate]. This independently agrees with E119–E120 (acceleration), by a different statistic.
- All five coupling long shots are null at Bonferroni 0.01; the closest (LOD rate–quakes lag 0, p 0.12) is not significant even unadjusted [E1]. The Bendick–Bilham sign at 5-yr lead is not seen in 1963–2025 (short window; see Unknowns).
- Declustered M≥7 counts look Poisson at every scale 2–62 yr: no hidden slow component (LS7) [E1, moderate]; consistent with E121.

**Inferences:**
- The window-position measurement does sort the archive into "the record sits on the noise branch" (quakes, ENSO, sunspot-cycle phase, storms, CET) versus "the record sits on the growing branch" (GMST, sea ice, LOD), and that sorting lines up with most past verdicts. But it does not predict all of them, so τc is not "the one number" the bold version claimed.
- The sea-ice failure is informative: a 20-yr flat window sitting 3× above τc means the 2007–26 pause is not what the series' own short-scale noise would produce. This points the same way as E090 (a pause needs ~90% of variance in a slow component): either that slow component exists, or the decline changed regime. τc alone cannot say which.
- The storms failure suggests the >2 d rise in T30 is small against year-to-year Poisson-like noise at scales ≤ 86 yr, so "robust" in E115 (block-bootstrap trend test) and "no crossover" here are both true and measure different things: significance of a slope versus whether the slope dominates fluctuations at that scale.

**Hypotheses:**
- H34.1: for each series, the claims the archive found contested are those with w/τc ≲ 2, and claims with w/τc ≳ 3 that still "fail" (like the sea-ice pause) mark regime changes or a missing slow component. Test: compute τc for the 2007–26 sea-ice window using daily/monthly data (finer scale grid), and for HURDAT2 counts with the ≤1 d storms excluded vs included.
- H34.2: the τc of local temperature series is systematically longer than global (CET > 126 yr vs GISTEMP 8 yr), so record-count tests on a local series (T25) operate in a different regime from global trend tests. Test: τc for Berkeley Earth France/Germany/Europe (archived in cycle64).

**Theoretical explanations:**
- Lovejoy–Schertzer's macroweather/climate picture already supplies the GMST/CET part of this (their τc ≈ 10–30 yr global industrial; ≈400 yr central England). My contribution is only the cross-archive application to my own verdicts and to non-temperature series; the measurement itself is theirs.

**Speculation (labelled; untested beyond what is above):**
- The bold version, now partly refuted: "every trend/pause/burst verdict is decided by L/τc alone." Revised, weaker speculation: "a trend claim is a claim about which branch of the fluctuation curve the window sits on, and a claim's credibility should be reported as w/τc next to its p-value." This would make E089/E090 and E119/E120 comparable on one axis. It is a reporting proposal, not a discovery.
- Weirder, untested: LOD has no falling branch at all (fluctuations grow from 2 yr upward). Of the eight series it is the only one that "never averages out" at any scale the record sees. If that is real, any rotation-based forecast (T18's leap-second projections) is always a forecast on the growing branch, where extrapolation errors grow with horizon roughly as horizon^0.4. Possible test: hindcast error growth for LOD projections vs horizon.

**Unknowns:**
- Haar estimates at the largest scales rest on 2–4 independent intervals; τc for CET/storms/quakes could be just beyond L/2. Settle with longer or finer-resolution records (paleo/proxy CET, monthly counts).
- The LOD–quake test uses only 1962–2025 annual IERS data; Bendick & Bilham used 1900–2015 with a longer LOD series. A fair test needs the pre-1962 LOD series (e.g., Gross 2001/COMB) and the Centennial catalog. My result is a null on a short window, not a refutation.
- Phase-randomized surrogates assume linear Gaussian structure; the quake counts are Poisson-like, so p-values for LS3/LS4 are approximate.

**Contradictions:**
- None with earlier entries. Note the different meanings of "robust trend" (E115 slope test) and "no crossover" (this entry) for storms; both stand.

**Sources:**
1. Lovejoy 2013 summary: https://cambridgeblog.org/2013/09/expect-macroweather/
2. Lovejoy, Schertzer & Varon 2013, ESD 4:439 (Table 1, τc values): https://www.earth-syst-dynam.net/4/439/2013/
3. Bendick & Bilham 2017, GRL: https://doi.org/10.1002/2017GL074934
4. Data: archived files listed under "How the archive was cross-referenced" (original URLs in E085, E090, E101, E115, E119, E120, E121).

**Corrections to earlier entries:** none.

**Self-evaluation:**
- "τc sorts 6 of 8 series as predicted; fails for CET and storms": (b). Pre-registered, directly computed; the coarse scale grid and few large-scale intervals are stated. The CET failure being "explained" by Lovejoy's 400-yr local τc was found after seeing the result, so it is post hoc and I treat it as an inference only.
- "Sea-ice pause falls outside P1b": (b) for the stated criterion; the 3× threshold was my choice, and with τc on a coarse grid (6 vs 8) the ratio is 2.5–3.3, so this is borderline; (d) element: monthly data would sharpen it.
- "GMST H_above favours accelerating over linear trend": (b), modest: one statistic, two simple calibration models, no long-memory calibration model (fGn) tried. (d): a scale-free fluctuation with H ≈ 0.5 could also produce 0.53; not tested, so this does not discriminate the "one fluctuation" speculation from forced acceleration.
- "All coupling long shots null": (b) for these data; (c)-risk for LS3 would be wrong to claim, since the window is short and I state it as a null on 1963–2025, not a refutation of Bendick–Bilham.
- "Universal exponent": (e).
- Connections, real shared structure vs surface resemblance: (1) GMST–sea ice–LOD sharing a growing branch: real in the sense of a measured common statistic, but the exponents differ and their causes differ (forcing vs core–mantle dynamics); the shared structure is "trend dominates above a few years", not a common mechanism. (2) Quakes–ENSO–sunspots sharing "no crossover": real measured property, but a low-content one (stationary series all look like this). (3) City sizes and word frequencies, named in the chat version of the idea: **surface resemblance**. They are size distributions, not time series; "window" there means a size cutoff (T29), a different object. I did not include them. (4) Sun/rotation couplings to quakes/storms/temperature: no evidence of shared structure.
- Pressure check: this cycle was asked to be bold and to show something promising. I kept the theory bold in its pre-registered form and let it partly fail rather than redefining success afterwards. The most honest one-line result is: a useful shared measurement, a theory that is too strong, and five nulls.

**Thread update:** T34 opened (active). Next, unordered: H34.1 monthly-resolution τc for sea ice and storms; H34.2 regional temperature τc; fGn calibration of GMST H_above; longer LOD series + Centennial catalog for a fair Bendick–Bilham test; LOD forecast-error growth vs horizon.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle84/) [x] unknowns stated [x] disconfirmation searched (Lovejoy prior work; Bendick–Bilham original) [x] predictions pre-registered (prereg.md) [x] next step set
