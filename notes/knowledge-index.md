# Knowledge index: cross-reference of every journal entry

**Entries indexed: 122 (E001-E122).** Built 2026-12-06 from `/workspace/axiom-zero/journal.md` (journal not modified). Machine-readable numbers: `notes/numbers-index.csv` (261 rows).

**Epistemic status of this file.** This index is a *reading aid*, not a research result. Per-entry records are condensed from the journal; numbers are copied as the journal states them, using the final status after later corrections (the correcting entry is named). Structure tags, the 'Minor similarities and differences', the 'Numerical near-matches' and the 'Constant near-matches' sections are all **unassessed**: they are observations to test, not findings. The statistics here show that most numerical coincidences are what chance produces for numbers of this kind. Items marked *derived by this index* are not stated in the journal. Entries read in condensed form (not every line re-verified against raw data files); where an entry's figure matters, open the entry.

## How to use

- Each cycle: read this file *before* cross-referencing; then open the entries it points to. It does not replace the journal.
- Append one record per new entry at the bottom of the 'Records' section (same fields), add its rows to `numbers-index.csv`, add its tags to the 'Recurring structures' table, and add any new similarities/near-matches you notice to the sections above.
- You may add related-entry links to old records. Never delete or rewrite old records or rows; if a number is corrected, add a correction note and a new row (status column) rather than overwriting.
- Nothing here is ranked or scored. Appearing in a list is not evidence of a link.
- Chance baselines are in the near-match sections. Check them before treating a coincidence as interesting.

## Recurring structures

Tags were assigned by hand while reading each entry (a tag means the structure was encountered or tested in that entry, including when the result was null). Counts are numbers of entries; 'threads' = distinct primary threads.

| Structure | Meaning | Entries | Threads | Entry IDs |
|---|---|---|---|---|
| POWER | power law / heavy tail / Zipf-type scaling (incl. claims later weakened) | 19 | 7 | E044, E045, E048, E053, E054, E055, E062, E065, E066, E067, E068, E069, E074, E075, E076, E098, E100, E112, E113 |
| LONGMEM | long memory / 1/f / slow variance / autocorrelation that changes a null | 13 | 8 | E087, E089, E090, E097, E106, E107, E110, E111, E115, E119, E120, E122, E180 |
| WINDOW | result depends on the fit window, baseline period or start/end year | 30 | 18 | E016, E029, E048, E053, E054, E072, E073, E074, E077, E078, E087, E088, E089, E090, E091, E092, E096, E097, E100, E101, E102, E113, E114, E115, E117, E118, E119, E120, E121, E122 |
| SPEC | result depends on analysis specification (controls, estimator, model, threshold) | 44 | 17 | E020, E021, E022, E023, E024, E025, E026, E027, E029, E030, E031, E032, E033, E034, E035, E038, E040, E042, E044, E049, E050, E055, E056, E059, E067, E074, E076, E077, E078, E079, E084, E085, E090, E092, E093, E094, E098, E099, E101, E102, E103, E112, E113, E180 |
| SELECT | detection / selection / sampling artifact (threshold, catalogue, who gets counted) | 20 | 9 | E001, E003, E006, E013, E044, E049, E050, E059, E064, E070, E075, E076, E098, E099, E105, E114, E115, E116, E121, E180 |
| NULL | null or mostly-null result (no effect distinguished from the stated null) | 19 | 10 | E001, E004, E005, E007, E009, E017, E019, E028, E039, E040, E041, E052, E070, E071, E080, E095, E121, E122, E180 |
| PERIOD | periodicity / phase / cycle / harmonic structure | 12 | 6 | E046, E051, E060, E061, E077, E079, E080, E095, E096, E106, E107, E180 |
| SCALE | scale dependence (behaviour changes with size, window length, or crossover) | 22 | 10 | E029, E043, E045, E046, E047, E051, E057, E058, E060, E061, E062, E092, E093, E108, E109, E110, E111, E112, E113, E116, E122, E180 |
| SYSCORR | systematic-error budget or model-dependent correction dominates the headline number | 12 | 3 | E002, E015, E016, E017, E018, E019, E063, E086, E087, E103, E104, E105 |
| CLUSTER | temporal clustering / burstiness / aftershock-type dependence | 6 | 4 | E068, E069, E074, E075, E095, E121 |
| HETERO | heterogeneity between units (species, shooters, leagues) depends on variance model | 14 | 3 | E030, E031, E033, E034, E035, E036, E037, E038, E041, E042, E072, E073, E117, E118 |
| CHANGE | trend / rate-change / acceleration detection | 18 | 10 | E081, E082, E086, E087, E088, E089, E090, E091, E096, E097, E100, E101, E114, E115, E119, E120, E121, E122 |
| MIMIC | a simple process reproduces a signature usually taken as evidence for a mechanism | 7 | 2 | E048, E054, E055, E065, E066, E067, E068 |

Thread overlaps by tag (threads listing): POWER: T05, T11, T13, T15, T24, T25, T29; LONGMEM: T19, T20, T23, T27, T28, T30, T32, T34; WINDOW: T02, T05, T06, T11, T14, T15, T16, T19, T20, T21, T23, T25, T29, T30, T31, T32, T33, T34; SPEC: T03, T05, T06, T08, T09, T11, T12, T13, T15, T16, T18, T20, T21, T24, T25, T26, T29; SELECT: T01, T03, T05, T12, T15, T24, T26, T30, T33; NULL: T01, T02, T03, T06, T07, T08, T17, T22, T33, T34; PERIOD: T04, T16, T17, T22, T23, T27; SCALE: T04, T05, T06, T09, T10, T21, T28, T29, T30, T34; SYSCORR: T02, T19, T26; CLUSTER: T13, T15, T22, T33; HETERO: T06, T14, T31; CHANGE: T18, T19, T20, T21, T23, T25, T30, T32, T33, T34; MIMIC: T11, T13

## Minor similarities and differences (unassessed)

Recorded without an importance filter, as requested. Each item was checked against the cited entries for the quoted numbers only; whether any item means something is **unassessed**. Some of these are definitional, some are plain label collisions (same number, unrelated quantity). Add to the list freely.

| # | Kind | Item | Entries |
|---|---|---|---|
| S01 | similar | Value 1.11-1.12 appears in three unrelated subjects: Gabaix-Ibragimov Zipf ζ for 135 largest US metros 1.11±0.14 (E112), Aki-Utsu b 1.12±0.01 for global aftershocks (E074), and random-lexicon word-frequency slope -1.12…-1.15 (E068; English real slope -1.10 in E065). | E112, E074, E068, E065 |
| S02 | similar | Waldmeier correlation r = -0.751 (cycles 1-25, E077) equals minus the 3/4 that Kleiber's exponent was tested against (E029-E038). The Kleiber estimates themselves land at 0.709-0.725, i.e. between 2/3 and 3/4. | E077, E029, E035, E038 |
| S03 | similar | Values 1.26 / 1.29 / 1.30: Båth mean gap 1.26±0.03 (E074); M≥7.5 post-2011 rate ratio ×1.29 (E121); >6-day Atlantic storm ratio ×1.30 (E116). Different quantities (magnitude units, rate ratios). | E074, E121, E116 |
| S04 | similar | Three 'p ≈ 0.38' numbers: shooter-heterogeneity Q p≈0.38 (E073), M≥8 multinomial p to 2026 = 0.38 (E121), and 0.38 as the surface-fluid share of the 2026 LOD rise (E082, a fraction not a p). | E073, E121, E082 |
| S05 | similar | Three p-values near 0.027: M≥8 multinomial χ² p 0.026 (E121), any-window Arctic pause p 0.027 (E088), no-covariate GISTEMP annual hinge p 0.027-0.029 (E119). All are one-sided-ish bootstrap/MC numbers from different nulls. | E121, E088, E119 |
| S06 | similar | '2.3σ' in three places: J-PARC electron beam vs proton beam 2.3σ (E103), Hong 2016 nanomagnet five-trial mean ~2.3σ above Landauer (E047), 2026 AAM residual 2.3-2.7 sd after El Niño flavour (E085). | E103, E047, E085 |
| S07 | similar | '0.53': Mauna Loa amplitude vs PDO r 0.53 (E097), GMST Haar exponent above τc 0.53 (E122), hemispheric peak-offset vs peak-disagreement r 0.51 (E079), 'PDO r≈0.5' (E096). 'Peas in a pod' adjacent r 0.573 (E098) is nearby. | E097, E122, E079, E096, E098 |
| S08 | similar | '0.42': k=2/k=3 hot-hand effect ratio 0.42 (E073) and LOD Haar exponent +0.42 (E122). | E073, E122 |
| S09 | similar | '0.28' as a magnitude: area-series Waldmeier r -0.28 (E078); best coupling correlation LOD→quakes lag 0 r +0.28 (E122); CET Haar exponent below τc -0.28 (E122). Sign differs. | E078, E122 |
| S10 | similar | r = -0.15 twice in E122 (sunspots↔quakes at lag -4; sunspots↔storms at lag 0), both null. | E122 |
| S11 | similar | 1.39 appears as both a measured erasure coefficient a=1.39 (Jun 2014, E056) and the magnitude of the Collatz stopping-time offset -1.39 steps (E051). | E056, E051 |
| S12 | similar | 0.0065 appears twice: random-founder success 0.65% (E025: 'vs 4.8%') and the s² block-variance ratio of the lowest Riemann-zero window at B=1000, 0.0065 (E110). | E025, E110 |
| S13 | similar | 0.0013: Collatz drift of mean deviation -0.0013 per ln n (E060) and the pre-specified final-window Arctic p 0.0013 (E088). 0.19: M≥8 Båth deficit ≈0.19 (E076), GISTEMP covariate trend 0.190 °C/decade (E119), AR(1) φ 0.19 (E088). | E060, E088, E076, E119 |
| S14 | similar | 18 as a count in unrelated places: 18 standalone Erdős full solutions (E006; 19 in later wording), 18 of 20 genetic-code blocks (E026, E027), L/τc = 18 for GMST (E122). | E006, E026, E027, E122 |
| S15 | similar | BBLM constant Λ = 1.573151 (E108) lies within 0.15% of π/2 = 1.570796; the same entry's C = 1.47211. Both are defined by prime sums (Λ, C reproduced from the paper), so any link to π/2 would be numerological unless shown. | E108 |
| S16 | similar | Collatz σ_T slope 6.95212 equals 2/ln(4/3) (closed form from the random-walk heuristic, E046); Landauer's 0.693147 = ln 2 (E047); the Benford lognormal coefficient is 2π² (E062); Berger-Hill ratio bound 6/π (E062). These are defined by theory, not coincidences. | E046, E047, E062 |
| S17 | similar | Energy-exponent link between two entries (derived by this index, not stated in the journal): E044 used the continuous Gutenberg-Richter energy exponent 5/3, which corresponds to b=1; E074 finds b=1.12±0.01, E076 finds b by magnitude type 0.81-0.94 (Mw) vs 1.69-1.88 (mb). Mapping b to an energy exponent was not done in the journal. | E044, E074, E076 |
| S18 | similar | Burst of agreement with a bottle value: J-PARC electron-beam τ 877.2±4.2 s vs UCN storage 878.3±0.4 s (E103); PERKEO III's λ-route τ is within 0.1-0.4 s of 878.3 (E104). | E103, E104 |
| S19 | similar | Fractional neutron beam-bottle gap 9.6/878.3 = 1.09% (E103). Other ~1% numbers: SH0ES-CCHP subset H0 shift 1.1-1.3 km/s/Mpc of ≈73 (≈1.5-1.8%, E049); Collatz 'offset' 1-1.5% (E046); Cs-Rb α gap 1.17 ppb (E016) is 1e-9 not 1e-2. | E103, E049, E046, E016 |
| S20 | similar | Timescales near 17-18 months / 1.5 yr: hemispheric sunspot-area N-S peak offset 1.48 yr = 17.8 months (E079); ENSO lag 3 months and AOD lag 7 months in the GMST regression (E119); ONI leading AAM by ~1 month (E083). | E079, E119, E083 |
| S21 | similar | Timescale pair 8 yr (GMST τc) and 6 yr (sea-ice τc) in E122, with the GMST hinge near 2013-14 (E119) and sea-ice pause window 20 yr (E088); ArchKalmag τdip 171-183 yr (E094) vs Lovejoy CET τc ≈400 yr (E122, retrieved). | E122, E119, E088, E094 |
| S22 | similar | Short-window 'pause/burst' claims (E121 post-2011 excess, E088 sea-ice pause, E119/E120 GMST hinge) were each judged against a short-memory null, and E090/E120 asked how much slow variance would change the verdict. Whether the same long-memory structure is responsible in all of them is not tested here. | E121, E088, E090, E120, E122 |
| S23 | similar | Same catalog, same issue: mb vs Mw magnitude types inflate/deflate counts in the Båth analysis (E076: mb-only b≈1.8 vs Mw-only ≈0.8-0.9) and in the global-rate analysis (E121: possible 1980s deficit/magnitude-type artefact; ComCat vs PAGER-CAT M≥8 83 vs 75). | E076, E121, E074, E075 |
| S24 | similar | Finite-window power-law mimicry: a subcritical σ=0.95 branching process gives slope -1.51 (E048); random typing gives the right Zipf mid-rank slope (-1.11 vs -1.10, E065); lognormal vs power law indistinguishable above ~58k for cities (E112); UA power law passes KS yet fails its tail (E113). | E048, E065, E112, E113 |
| S25 | similar | Detection/threshold check recurring: E098/E099 (Kepler S/N threshold: hard cut r 0.07-0.20, soft ramps 0.24-0.39), E116 (storm duration threshold crossing ≲20% of rise), E059/E064 (2600 K floor and RV-radius inference changing HZ counts 16->13-19, measured-radius 7). | E098, E099, E116, E059, E064 |
| S26 | similar | Fit-window dominates over predictor: Arctic 2005-24 vs 2007-26 trends -0.356 vs -0.034 Mkm²/decade (E088); CET out-of-sample shift fitted 1850-1989 vs 1900-1989 (E102); hurricane trends by start year 1878/1900/1903 (E114); Waldmeier cycles 1-25 vs 10-25 (E077); dipole decay by epoch (E091). | E088, E102, E114, E077, E091 |
| S27 | similar | Order-slope heterogeneity (T06), shooter heterogeneity (T14), league heterogeneity (T31) each turned out to depend on the variance/null model: OLS vs PGLS variance models (E031-E035), k-dependence (E072-E073), DerSimonian-Laird with placebo seasons (E118). | E031, E033, E034, E035, E072, E073, E118 |
| S28 | similar | Seasonal-cycle phase/ordering ties: Waldmeier T-A and Dicke ratios both treat the same SILSO epochs (E077, E106, E107); E122 re-uses E106's series for its Haar curve (no crossover). | E077, E106, E107, E122 |
| S29 | different | Predicted vs observed Båth slope: simple GR+productivity theory predicts slope 1-α/b ≈0.1-0.3 per unit magnitude, observed 0.02 (E074 vs E075, correcting E074). | E074, E075 |
| S30 | different | Same catalog, two b-values: day-1 b for M≥8 aftershocks 0.99 vs later 1.18 (E075); mb-only 1.7-1.9 vs Mw-only 0.8-0.9 (E076). | E075, E076 |
| S31 | different | Jun 2014 erasure: measured a=1.39 but idealised protocol gives 2.0-2.15 (E056, E057), while the no-erasure control matches (1.49 vs 1.48 measured). | E056, E057 |
| S32 | different | Same unit, different Zipf exponent: US metros ≈1.0-1.1 and urban areas 0.994 vs incorporated places ≈1.44-1.50 above the same 402k cutoff (E112, E113); UA slope flattens to 0.70 at 5k while Rozenfeld's clusters keep 0.97 above 12k (E113). | E112, E113 |
| S33 | different | Estimator gap within one entry: GI ζ 1.11 vs Hill 0.99 for the same 135 metros (E112); GI 1.102 vs Hill 0.994 above 402k (E113). | E112, E113 |
| S34 | different | Catalog version gap: ComCat vs PAGER-CAT counts M≥8 83 vs 75, M≥7 738 vs 759, and the M≥8 multinomial p 0.026 in ComCat vs the paper's MC 22.3% (E121 attributes it, as an unverified inference, to magnitude revisions; M≥7 and M≥7.5 bins match the paper exactly). | E121 |
| S35 | different | Post-2011 vs 1900-2011 declustered rate ratio is not monotone in threshold (M≥7 ×1.18, M≥7.5 ×1.29) and shrinks with a later baseline start (from 1976: ×1.15/×1.29; from 1990: ×1.06/×1.07) (E121). | E121 |
| S36 | different | Asymmetry of records: CET record highs 3.23× iid but record lows 0.18× (not 1/3.23 ≈ 0.31); 2016-2025 4.45× and 0.07× (E100). | E100 |
| S37 | different | Football closed doors: home goal difference fell by about a third (0.340->0.203) but the away-home yellow-card gap vanished (0.295->0.012) and returned (0.271); goal effect mildly heterogeneous (Q p≈0.09) while card effect homogeneous (E117, E118). | E117, E118 |
| S38 | different | Neutron lifetime: UCN storage 878.3±0.4 s vs proton beam 888.0±2.0 s (+9.6 s, 4.6σ), electron-detecting J-PARC 877.2±4.2 s sits with bottles but is only 2.3σ from the proton beam; λ groups differ 3.0σ (E103, E105). | E103, E105 |
| S39 | different | Mauna Loa amplitude slope 1959-2019 0.178±0.033 ppm/decade here vs Jin 2022 0.22±0.034 (E096); Barrow 0.096 ppm/yr here vs Jeong 2018 0.04±0.022 ppm/yr (E097). | E096, E097 |
| S40 | different | Mauna Loa vs Barrow relative growth: Barrow +34% vs MLO +15-17% (×2.6); BRW shows no slowdown, MLO shows an apparent post-1985 one that vanishes with a PDO covariate (E096, E097). | E096, E097 |
| S41 | different | Window flips a verdict: GMST annual hinge p 0.13 (to 2023), 0.027 (to 2024), p 0.57 (to 2022) without covariates; with ENSO+AOD p 0.050 (to 2022), 0.004 (to 2023) (E119). | E119 |
| S42 | different | Fixed-φ vs data-fitted memory: φ=0.7 gives p 0.114 (E119) but a null refitted per replicate gives p 0.007-0.03 (E120); monthly ARMA(1,1) φ 0.80 vs annual AR(1) φ 0.47 (E119, E120). | E119, E120 |
| S43 | different | Bootstrap p floors depend on replicate count: 'p ≤ 0.003' (300 reps, E119) vs p 0.005 (200 reps, E120). | E119, E120 |
| S44 | different | Two 'post' windows for the declustered M≥8 rate: 0.763/yr (2011.2-2026.93) vs 0.784/yr (2011.62-2026.93) (E121). | E121 |
| S45 | different | Quake-count Haar exponent -0.55 vs white-noise -0.5 and Poisson dispersion 0.97 (E122); GMST above-τc exponent 0.53 vs 0.17-0.37 expected from linear+AR(1) (E122). | E122 |
| S46 | different | Dicke minima vs maxima give different strengths of rejection of a clock: P<2e-5 vs 0.001; 2ΔNLL 22.4 vs 5.5 (E106); minima need ρ≳0.6, maxima ρ≳0.3 (E107). | E106, E107 |
| S47 | different | Sign/size labelling in T02: E016 header gives Cs beam correction -2.60 ppb and Rb +1.08 ppb, while the T02 summary says both raise α; the journal does not reconcile the sign convention in the text this index read. | E016 |
| S48 | different | Retracted statement counts as a data point: 'dominant harmonic 12 decaying to 0.06 steps' (E060) was an artefact of searching harmonics <40; harmonic 53 dominates with amplitude 1.4-1.6 (E061). | E060, E061 |
| S49 | different | Quantity restated under different weighting: SH0ES-CCHP subset effect '16.9% of random subsets lower' (E049, unmatched null) vs 27-37% (E070, distance-matched); 'ivw 73.37' vs 72.96. | E049, E070 |
| S50 | different | Process oddity: header/status timestamps written before work finished (E054, E055, E057, E058, E121's '11:47-12:05 PM' for an AM run, E122); recorded as time corrections in the entries. The GitHub push failed 16 cycles in a row (E106-E121, per E121's note). `.venv` no longer exists (E059, E062). | E054, E055, E057, E058, E059, E062, E121, E122 |
| S51 | different | E006 cites data/problems.yaml and data/statistics_history.csv; the files on the box are data/erdos_problems.yaml and data/erdos_stats_history.csv (path-name mismatch only). | E006 |

## Numerical near-matches (unassessed)

**What is compared.** Dimensionless values (exponents, ratios, fractions, correlations; p-values and counts excluded) from `numbers-index.csv`, pool = 131 values from 29 threads. Only pairs from *different threads* are listed. A pair is listed if the values differ by ≤5% (relative to the larger absolute value) or if the stated uncertainty/range intervals overlap (ranges are taken as stated; a wide range makes many overlaps, and ranges that include ~0 overlap with anything small). Signs are ignored. Nothing is filtered by plausibility.

**Chance baseline (read this first).**

- Cross-thread pairs available: 8172 (all) / 7184 (core values 0.01-100). Observed pairs within 5%: **223** (all within the core range), i.e. 3.1% of core pairs; plus 188 pairs listed only because of interval overlap (no 5% match).
- Expected within-5% pair counts for random numbers (500 Monte-Carlo draws each, core pool of 123 values with the same thread labels): log-uniform on 0.01-100: **79 ± 9**; lognormal fitted to the core values: **164 ± 17**; values resampled from the observed set with 10% jitter: **256 ± 34**; observed values with thread labels shuffled: **256 ± 3**. (Lognormal fitted to all 131 values, which include tiny numbers, gives 57 ± 9; that model is a poor description.)
- Reading: the observed count (223) is above the smooth random models (80-164) but at or *below* the two baselines that preserve how the real values cluster (≈255). The real numbers cluster near 0.3-2 (typical exponents, ratios, correlations), so many different subjects share nearby values by construction. The label-shuffle baseline says that scrambling which subject a value belongs to gives the same number of matches: **cross-subject matches at this level are what the value distribution alone produces.** Individual pairs therefore carry little information unless the quantities are of the same kind and the value is precise.
- Rule of thumb for later cycles: with ≈125 numbers in the pool, expect ≈3.6% of cross-thread pairs (≈4.2 matches per value) to be within 5% by chance. Update this when the pool grows.
- An interval-overlap match has no simple baseline here; the 188 overlap-only pairs below are dominated by wide stated ranges (133 of them differ by ≤15% in central value; the remainder differ more).

### Pairs within 5% (223), sorted by value (unassessed)

| value | Entry A (thread) quantity = value [stated unc/range] units | Entry B | Δ% | also interval-overlap |
|---|---|---|---|---|
| 0.0705 | E091 (T21) non-dipole power share = 0.071 [1900: 0.033] fraction | E100 (T25) CET record lows 2016-2025 / iid = 0.07 ratio | 1.4 | no |
| 0.0705 | E091 (T21) non-dipole power share = 0.071 [1900: 0.033] fraction | E122 (T34) GMST Haar exponent below = -0.07 dimensionless | 1.4 | no |
| 0.07 | E094 (T21) prior alone fraction = 0.07 [range 0.077–0.107 at era fields] fraction | E100 (T25) CET record lows 2016-2025 / iid = 0.07 ratio | 0.0 | no |
| 0.07 | E094 (T21) prior alone fraction = 0.07 [range 0.077–0.107 at era fields] fraction | E122 (T34) GMST Haar exponent below = -0.07 dimensionless | 0.0 | no |
| 0.07 | E100 (T25) CET record lows 2016-2025 / iid = 0.07 ratio | E122 (T34) GMST Haar exponent below = -0.07 dimensionless | 0.0 | no |
| 0.176 | E099 (T24) size-diff slope with period ratio = 0.172 [halved to 0.087 excl. valley pairs] dex per dex | E100 (T25) CET record lows 1990-2025 / iid = 0.18 ratio | 4.4 | no |
| 0.2 | E039 (T08) aptamer codons reassigned = 0.2 [2/10 vs 6/14] fraction | E090 (T20) England 2025 pause frequency = 0.2 fraction | 0.0 | no |
| 0.285 | E022 (T08) SGC-founder growth, KD-sim, FH-w PR success = 0.29 fraction | E078 (T16) area Waldmeier r (13-mo) = -0.28 [p 0.33] correlation | 3.4 | no |
| 0.285 | E022 (T08) SGC-founder growth, KD-sim, FH-w PR success = 0.29 fraction | E122 (T34) CET Haar exponent below = -0.28 dimensionless | 3.4 | no |
| 0.285 | E022 (T08) SGC-founder growth, KD-sim, FH-w PR success = 0.29 fraction | E122 (T34) best coupling correlation (LOD->quakes lag 0) = 0.28 [p 0.12] correlation | 3.4 | no |
| 0.28 | E078 (T16) area Waldmeier r (13-mo) = -0.28 [p 0.33] correlation | E122 (T34) CET Haar exponent below = -0.28 dimensionless | 0.0 | no |
| 0.28 | E078 (T16) area Waldmeier r (13-mo) = -0.28 [p 0.33] correlation | E122 (T34) best coupling correlation (LOD->quakes lag 0) = 0.28 [p 0.12] correlation | 0.0 | no |
| 0.3125 | E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | E110 (T28) adjacent-spacing correlation GUE/CUE = -0.31 correlation | 1.6 | yes |
| 0.345 | E097 (T23) BRW amplitude growth 1975-2025 = 0.34 fraction | E110 (T28) adjacent-spacing correlation zeros = -0.35 [range -0.356…-0.347] correlation | 2.9 | no |
| 0.355 | E110 (T28) adjacent-spacing correlation zeros = -0.35 [range -0.356…-0.347] correlation | E120 (T32) fractional d = 0.36 dimensionless | 2.8 | no |
| 0.41 | E073 (T14) k2/k3 effect ratio, data = 0.42 [regime models 0.7–0.9] ratio | E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | 4.8 | yes |
| 0.41 | E073 (T14) k2/k3 effect ratio, data = 0.42 [regime models 0.7–0.9] ratio | E118 (T31) I² goal effect = 0.4 fraction | 4.8 | no |
| 0.4 | E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | E118 (T31) I² goal effect = 0.4 fraction | 0.0 | yes |
| 0.41 | E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | E122 (T34) LOD Haar exponent = 0.42 dimensionless | 4.8 | yes |
| 0.405 | E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | E122 (T34) sea-ice Haar exponent below = -0.41 dimensionless | 2.4 | yes |
| 0.41 | E118 (T31) I² goal effect = 0.4 fraction | E122 (T34) LOD Haar exponent = 0.42 dimensionless | 4.8 | no |
| 0.405 | E118 (T31) I² goal effect = 0.4 fraction | E122 (T34) sea-ice Haar exponent below = -0.41 dimensionless | 2.4 | no |
| 0.415 | E073 (T14) k2/k3 effect ratio, data = 0.42 [regime models 0.7–0.9] ratio | E122 (T34) sea-ice Haar exponent below = -0.41 dimensionless | 2.4 | no |
| 0.4175 | E083 (T18) ENSO-linear share of 2026 rise = 0.425 [range 0.40–0.45] fraction | E122 (T34) sea-ice Haar exponent below = -0.41 dimensionless | 3.5 | yes |
| 0.4225 | E073 (T14) k2/k3 effect ratio, data = 0.42 [regime models 0.7–0.9] ratio | E083 (T18) ENSO-linear share of 2026 rise = 0.425 [range 0.40–0.45] fraction | 1.2 | yes |
| 0.42 | E073 (T14) k2/k3 effect ratio, data = 0.42 [regime models 0.7–0.9] ratio | E122 (T34) LOD Haar exponent = 0.42 dimensionless | 0.0 | no |
| 0.4225 | E083 (T18) ENSO-linear share of 2026 rise = 0.425 [range 0.40–0.45] fraction | E122 (T34) LOD Haar exponent = 0.42 dimensionless | 1.2 | yes |
| 0.515 | E066 (T13) Simon hapax share = 0.52 fraction | E079 (T16) \|N-S\| vs \|area-SN\| peak offset r = 0.51 [Spearman 0.57] correlation | 1.9 | no |
| 0.52 | E079 (T16) \|N-S\| vs \|area-SN\| peak offset r = 0.51 [Spearman 0.57] correlation | E097 (T23) MLO-PDO correlation = 0.53 correlation | 3.8 | no |
| 0.52 | E079 (T16) \|N-S\| vs \|area-SN\| peak offset r = 0.51 [Spearman 0.57] correlation | E122 (T34) GMST Haar exponent above tau_c = 0.53 [90% 0.22–0.80] dimensionless | 3.8 | no |
| 0.525 | E066 (T13) Simon hapax share = 0.52 fraction | E097 (T23) MLO-PDO correlation = 0.53 correlation | 1.9 | no |
| 0.525 | E066 (T13) Simon hapax share = 0.52 fraction | E122 (T34) GMST Haar exponent above tau_c = 0.53 [90% 0.22–0.80] dimensionless | 1.9 | no |
| 0.54 | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E097 (T23) MLO-PDO correlation = 0.53 correlation | 3.6 | yes |
| 0.54 | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E122 (T34) GMST Haar exponent above tau_c = 0.53 [90% 0.22–0.80] dimensionless | 3.6 | yes |
| 0.53 | E097 (T23) MLO-PDO correlation = 0.53 correlation | E122 (T34) GMST Haar exponent above tau_c = 0.53 [90% 0.22–0.80] dimensionless | 0.0 | no |
| 0.54 | E097 (T23) MLO-PDO correlation = 0.53 correlation | E122 (T34) quake-count Haar exponent = -0.55 [white noise -0.5] dimensionless | 3.6 | no |
| 0.5585 | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E077 (T16) Waldmeier r cycles 12-25 = -0.567 correlation | 3.0 | yes |
| 0.5615 | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E098 (T24) adjacent log-radius correlation = 0.573 [Weiss 0.65] correlation | 4.0 | yes |
| 0.5555 | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E098 (T24) non-adjacent pair correlation = 0.561 correlation | 2.0 | yes |
| 0.555 | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E122 (T34) Nino3.4 Haar exponent below = -0.56 dimensionless | 1.8 | yes |
| 0.55 | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E122 (T34) quake-count Haar exponent = -0.55 [white noise -0.5] dimensionless | 0.0 | yes |
| 0.5585 | E077 (T16) Waldmeier r cycles 12-25 = -0.567 correlation | E122 (T34) quake-count Haar exponent = -0.55 [white noise -0.5] dimensionless | 3.0 | no |
| 0.5615 | E098 (T24) adjacent log-radius correlation = 0.573 [Weiss 0.65] correlation | E122 (T34) quake-count Haar exponent = -0.55 [white noise -0.5] dimensionless | 4.0 | no |
| 0.5555 | E098 (T24) non-adjacent pair correlation = 0.561 correlation | E122 (T34) quake-count Haar exponent = -0.55 [white noise -0.5] dimensionless | 2.0 | no |
| 0.5635 | E077 (T16) Waldmeier r cycles 12-25 = -0.567 correlation | E122 (T34) Nino3.4 Haar exponent below = -0.56 dimensionless | 1.2 | no |
| 0.5665 | E098 (T24) adjacent log-radius correlation = 0.573 [Weiss 0.65] correlation | E122 (T34) Nino3.4 Haar exponent below = -0.56 dimensionless | 2.3 | no |
| 0.5605 | E098 (T24) non-adjacent pair correlation = 0.561 correlation | E122 (T34) Nino3.4 Haar exponent below = -0.56 dimensionless | 0.2 | no |
| 0.564 | E077 (T16) Waldmeier r cycles 12-25 = -0.567 correlation | E098 (T24) non-adjacent pair correlation = 0.561 correlation | 1.1 | no |
| 0.57 | E077 (T16) Waldmeier r cycles 12-25 = -0.567 correlation | E098 (T24) adjacent log-radius correlation = 0.573 [Weiss 0.65] correlation | 1.0 | no |
| 0.588 | E077 (T16) Waldmeier r cycles 10-25 = -0.603 correlation | E098 (T24) adjacent log-radius correlation = 0.573 [Weiss 0.65] correlation | 5.0 | no |
| 0.6625 | E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E029 (T06) slope below 10 kg = 0.675 dimensionless | 3.7 | yes |
| 0.655 | E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 1.5 | yes |
| 0.66 | E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 3.0 | yes |
| 0.6675 | E029 (T06) slope below 10 kg = 0.675 dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 2.2 | yes |
| 0.665 | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 1.5 | yes |
| 0.6725 | E029 (T06) slope below 10 kg = 0.675 dimensionless | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 0.7 | yes |
| 0.685 | E030 (T06) exponent range under taxonomic controls = 0.7 [range 0.693–0.711] dimensionless | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 4.3 | yes |
| 0.687 | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 4.8 | yes |
| 0.6895 | E029 (T06) slope below 10 kg = 0.675 dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 4.1 | no |
| 0.71 | E030 (T06) exponent range under taxonomic controls = 0.7 [range 0.693–0.711] dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 2.8 | yes |
| 0.702 | E030 (T06) exponent range under taxonomic controls = 0.7 [range 0.693–0.711] dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 0.6 | yes |
| 0.7065 | E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 0.7 | yes |
| 0.7085 | E032 (T06) linear PGLS exponent = 0.713 [0.010] dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 1.3 | yes |
| 0.7145 | E035 (T06) common within-order exponent = 0.725 [range 0.72–0.73] dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 2.9 | no |
| 0.7145 | E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 2.9 | yes |
| 0.712 | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 2.2 | yes |
| 0.7145 | E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 1.5 | yes |
| 0.7165 | E032 (T06) linear PGLS exponent = 0.713 [0.010] dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 1.0 | yes |
| 0.7225 | E035 (T06) common within-order exponent = 0.725 [range 0.72–0.73] dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 0.7 | yes |
| 0.7225 | E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 0.7 | yes |
| 0.7355 | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | 4.1 | yes |
| 0.738 | E035 (T06) common within-order exponent = 0.725 [range 0.72–0.73] dimensionless | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | 3.5 | no |
| 0.7425 | E035 (T06) common within-order exponent = 0.725 [range 0.72–0.73] dimensionless | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 4.6 | no |
| 0.738 | E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | 3.5 | no |
| 0.7425 | E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 4.6 | no |
| 0.7695 | E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | 4.7 | no |
| 0.7555 | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 1.2 | no |
| 0.774 | E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 3.6 | yes |
| 0.795 | E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E087 (T19) hinge/quadratic RSS ratio = 0.802 ratio | 1.7 | yes |
| 0.8055 | E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 4.3 | yes |
| 0.8215 | E029 (T06) slope above 10 kg = 0.841 dimensionless | E087 (T19) hinge/quadratic RSS ratio = 0.802 ratio | 4.6 | no |
| 0.8125 | E087 (T19) hinge/quadratic RSS ratio = 0.802 ratio | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 2.6 | yes |
| 0.832 | E029 (T06) slope above 10 kg = 0.841 dimensionless | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 2.1 | yes |
| 0.844 | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 4.9 | yes |
| 0.853 | E029 (T06) slope above 10 kg = 0.841 dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 2.8 | yes |
| 0.8555 | E029 (T06) slope above 10 kg = 0.841 dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 3.3 | yes |
| 0.8825 | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 3.9 | yes |
| 0.8825 | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 3.9 | yes |
| 0.8775 | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E110 (T28) Spearman ratio vs L_max = 0.89 correlation | 2.8 | yes |
| 0.885 | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 3.3 | yes |
| 0.885 | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 3.3 | yes |
| 0.88 | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | E110 (T28) Spearman ratio vs L_max = 0.89 correlation | 2.2 | yes |
| 0.895 | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E110 (T28) Spearman ratio vs L_max = 0.89 correlation | 1.1 | yes |
| 0.9053 | E043 (T10) CSG max ratio = 0.9206 dimensionless | E110 (T28) Spearman ratio vs L_max = 0.89 correlation | 3.3 | no |
| 0.905 | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E110 (T28) Spearman ratio vs L_max = 0.89 correlation | 3.3 | no |
| 0.91 | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | E110 (T28) Spearman ratio vs L_max = 0.89 correlation | 4.3 | no |
| 0.895 | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | E110 (T28) Spearman ratio vs L_max = 0.89 correlation | 1.1 | no |
| 0.91 | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | 2.2 | yes |
| 0.915 | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 3.2 | yes |
| 0.9 | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 0.0 | yes |
| 0.9103 | E043 (T10) CSG max ratio = 0.9206 dimensionless | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 2.2 | no |
| 0.92 | E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 4.3 | no |
| 0.91 | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 2.2 | no |
| 0.915 | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 3.2 | no |
| 0.9203 | E043 (T10) CSG max ratio = 0.9206 dimensionless | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | 0.1 | no |
| 0.94 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | 4.2 | no |
| 0.935 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | 3.2 | no |
| 0.93 | E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | 2.1 | no |
| 0.9375 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | 3.7 | no |
| 0.925 | E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 1.1 | yes |
| 0.9378 | E043 (T10) CSG max ratio = 0.9206 dimensionless | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | 3.6 | no |
| 0.9353 | E043 (T10) CSG max ratio = 0.9206 dimensionless | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | 3.1 | yes |
| 0.9253 | E043 (T10) CSG max ratio = 0.9206 dimensionless | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 1.0 | yes |
| 0.945 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 3.1 | no |
| 0.94 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 2.1 | no |
| 0.935 | E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 1.1 | no |
| 0.9425 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 2.6 | no |
| 0.94 | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | 2.1 | yes |
| 0.95 | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 4.1 | yes |
| 0.95 | E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 4.1 | no |
| 0.9475 | E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | 1.6 | no |
| 0.945 | E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | 1.1 | yes |
| 0.955 | E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 3.1 | yes |
| 0.955 | E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 3.1 | no |
| 0.955 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | 1.0 | yes |
| 0.9525 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | 0.5 | no |
| 0.95 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | 0.0 | yes |
| 0.97 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | 4.0 | no |
| 0.97 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 4.0 | yes |
| 0.972 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 4.4 | yes |
| 0.96 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 2.1 | yes |
| 0.96 | E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 2.1 | no |
| 0.9525 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | 0.5 | yes |
| 0.97 | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | 4.0 | yes |
| 0.97 | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 4.0 | yes |
| 0.972 | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 4.4 | yes |
| 0.96 | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 2.1 | yes |
| 0.96 | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 2.1 | yes |
| 0.9575 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | 0.5 | no |
| 0.9725 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | 3.5 | no |
| 0.9725 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 3.5 | yes |
| 0.9745 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 3.9 | yes |
| 0.9625 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 1.5 | yes |
| 0.9625 | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 1.5 | no |
| 0.975 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | 3.0 | no |
| 0.975 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 3.0 | yes |
| 0.977 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 3.4 | yes |
| 0.965 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 1.0 | yes |
| 0.965 | E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 1.0 | no |
| 0.98 | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 2.0 | yes |
| 0.98 | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 2.0 | no |
| 0.98 | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 2.0 | yes |
| 0.982 | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 2.4 | yes |
| 0.97 | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 0.0 | yes |
| 0.99 | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 0.0 | yes |
| 0.992 | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 0.4 | yes |
| 1.008 | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | E117 (T31) home yellows ratio per foul ghost = 1.026 ratio | 3.5 | no |
| 1.008 | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | E117 (T31) home yellows ratio per foul ghost = 1.026 ratio | 3.5 | yes |
| 1.01 | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | E117 (T31) home yellows ratio per foul ghost = 1.026 ratio | 3.1 | yes |
| 1.043 | E117 (T31) home yellows ratio per foul ghost = 1.026 ratio | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 3.2 | no |
| 1.08 | E065 (T13) English mid-rank Zipf slope = -1.1 dimensionless | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 3.6 | no |
| 1.085 | E065 (T13) monkey mid-rank slope = -1.11 dimensionless | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 4.5 | no |
| 1.079 | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 3.5 | no |
| 1.075 | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 2.8 | no |
| 1.085 | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 4.5 | yes |
| 1.087 | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 4.9 | no |
| 1.095 | E065 (T13) English mid-rank Zipf slope = -1.1 dimensionless | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | 0.9 | no |
| 1.1 | E065 (T13) monkey mid-rank slope = -1.11 dimensionless | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | 1.8 | no |
| 1.11 | E068 (T13) i.i.d. lexicon slope = -1.13 [range -1.12…-1.15] dimensionless | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | 3.5 | no |
| 1.105 | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | 2.7 | no |
| 1.094 | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | 0.7 | no |
| 1.1 | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 1.8 | yes |
| 1.103 | E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 2.2 | no |
| 1.099 | E065 (T13) English mid-rank Zipf slope = -1.1 dimensionless | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | 0.2 | no |
| 1.104 | E065 (T13) monkey mid-rank slope = -1.11 dimensionless | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | 1.1 | no |
| 1.114 | E068 (T13) i.i.d. lexicon slope = -1.13 [range -1.12…-1.15] dimensionless | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | 2.8 | no |
| 1.109 | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | 2.0 | no |
| 1.104 | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 1.1 | yes |
| 1.107 | E100 (T25) whole-series highs / iid = 1.098 [2450.6/2232.5] ratio | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 1.5 | no |
| 1.11 | E065 (T13) English mid-rank Zipf slope = -1.1 dimensionless | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | 1.8 | no |
| 1.105 | E065 (T13) English mid-rank Zipf slope = -1.1 dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 0.9 | yes |
| 1.107 | E065 (T13) English mid-rank Zipf slope = -1.1 dimensionless | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 1.3 | no |
| 1.138 | E043 (T10) ORW one-term obs/pred at g<=40 = 1.165 [range 1.10–1.23] ratio | E065 (T13) monkey mid-rank slope = -1.11 dimensionless | 4.7 | yes |
| 1.138 | E043 (T10) ORW one-term obs/pred at g<=40 = 1.165 [range 1.10–1.23] ratio | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 4.7 | yes |
| 1.115 | E065 (T13) monkey mid-rank slope = -1.11 dimensionless | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | 0.9 | yes |
| 1.11 | E065 (T13) monkey mid-rank slope = -1.11 dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 0.0 | yes |
| 1.113 | E065 (T13) monkey mid-rank slope = -1.11 dimensionless | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 0.4 | no |
| 1.12 | E068 (T13) i.i.d. lexicon slope = -1.13 [range -1.12…-1.15] dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 1.8 | yes |
| 1.115 | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 0.9 | yes |
| 1.113 | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 0.4 | yes |
| 1.14 | E043 (T10) ORW one-term obs/pred at g<=40 = 1.165 [range 1.10–1.23] ratio | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 4.3 | yes |
| 1.123 | E068 (T13) i.i.d. lexicon slope = -1.13 [range -1.12…-1.15] dimensionless | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 1.3 | no |
| 1.118 | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | E117 (T31) home yellows ratio per foul pre = 1.115 ratio | 0.4 | yes |
| 1.143 | E043 (T10) ORW one-term obs/pred at g<=40 = 1.165 [range 1.10–1.23] ratio | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | 3.9 | yes |
| 1.125 | E068 (T13) i.i.d. lexicon slope = -1.13 [range -1.12…-1.15] dimensionless | E074 (T15) Aki-Utsu b = 1.12 [0.01] dimensionless | 0.9 | yes |
| 1.147 | E043 (T10) ORW one-term obs/pred at g<=40 = 1.165 [range 1.10–1.23] ratio | E068 (T13) i.i.d. lexicon slope = -1.13 [range -1.12…-1.15] dimensionless | 3.0 | yes |
| 1.155 | E068 (T13) i.i.d. lexicon slope = -1.13 [range -1.12…-1.15] dimensionless | E121 (T33) M>=7 rate pre -> post = 1.18 [6.61 -> 7.77 /yr] ratio | 4.2 | no |
| 1.172 | E043 (T10) ORW one-term obs/pred at g<=40 = 1.165 [range 1.10–1.23] ratio | E121 (T33) M>=7 rate pre -> post = 1.18 [6.61 -> 7.77 /yr] ratio | 1.3 | yes |
| 1.208 | E101 (T25) empirical/Gaussian drift record highs = 1.236 [169.6/137.2] ratio | E121 (T33) M>=7 rate pre -> post = 1.18 [6.61 -> 7.77 /yr] ratio | 4.5 | no |
| 1.263 | E101 (T25) empirical/Gaussian drift record highs = 1.236 [169.6/137.2] ratio | E121 (T33) M>=7.5 rate ratio = 1.29 [3.03 -> 3.92 /yr] ratio | 4.2 | no |
| 1.38 | E111 (T28) B*ratio growth per 3x B (zeros) = 1.4 [GUE 2.4] ratio | E116 (T30) >2/>3/>4/>6 d exceedance ratios = 1.36 [range 1.30–1.43] ratio | 2.9 | yes |
| 1.42 | E111 (T28) B*ratio growth per 3x B (zeros) = 1.4 [GUE 2.4] ratio | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 2.8 | yes |
| 1.4 | E111 (T28) B*ratio growth per 3x B (zeros) = 1.4 [GUE 2.4] ratio | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 0.0 | yes |
| 1.42 | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 2.8 | yes |
| 1.469 | E046 (T04) sigma_C / sigma_T mean ratio = 1.497 ratio | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 3.8 | yes |
| 1.475 | E048 (T11) log-log slope sigma=0.95, s<=50 = -1.51 [range -1.49…-1.52] dimensionless | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 4.6 | yes |
| 1.47 | E048 (T11) Beggs-Plenz slope = -1.5 [0.008] dimensionless | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 4.0 | yes |
| 1.465 | E048 (T11) critical GW exponent alpha_hat = 1.49 dimensionless | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 3.4 | yes |
| 1.47 | E055 (T11) lifetime slope k=1 = -1.5 dimensionless | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 4.0 | yes |
| 1.494 | E046 (T04) sigma_C / sigma_T mean ratio = 1.497 ratio | E048 (T11) critical GW exponent alpha_hat = 1.49 dimensionless | 0.5 | no |
| 1.494 | E048 (T11) critical GW exponent alpha_hat = 1.49 dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 0.6 | yes |
| 1.504 | E046 (T04) sigma_C / sigma_T mean ratio = 1.497 ratio | E048 (T11) log-log slope sigma=0.95, s<=50 = -1.51 [range -1.49…-1.52] dimensionless | 0.9 | yes |
| 1.498 | E046 (T04) sigma_C / sigma_T mean ratio = 1.497 ratio | E048 (T11) Beggs-Plenz slope = -1.5 [0.008] dimensionless | 0.2 | yes |
| 1.498 | E046 (T04) sigma_C / sigma_T mean ratio = 1.497 ratio | E055 (T11) lifetime slope k=1 = -1.5 dimensionless | 0.2 | no |
| 1.498 | E046 (T04) sigma_C / sigma_T mean ratio = 1.497 ratio | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 0.1 | yes |
| 1.505 | E048 (T11) log-log slope sigma=0.95, s<=50 = -1.51 [range -1.49…-1.52] dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 0.7 | yes |
| 1.5 | E048 (T11) Beggs-Plenz slope = -1.5 [0.008] dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 0.1 | yes |
| 1.5 | E055 (T11) lifetime slope k=1 = -1.5 dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 0.1 | yes |
| 1.633 | E045 (T05) GR energy power-law exponent used = 1.667 [=5/3] dimensionless | E054 (T11) gamma (crackling) short window = 1.6 [range 1.5–1.7] dimensionless | 4.0 | yes |
| 1.955 | E062 (T05) Berger-Hill scaled bound max ratio = 1.91 [=6/π] ratio | E055 (T11) lifetime slope k=2 = -2 dimensionless | 4.5 | no |
| 3.265 | E061 (T04) measured/predicted amplitude (model) = 3.3 [IQR 1.6–9.4] ratio | E100 (T25) CET record highs 1990-2025 / iid = 3.23 ratio | 2.1 | no |
| 3.265 | E100 (T25) CET record highs 1990-2025 / iid = 3.23 ratio | E122 (T34) sea-ice window / tau_c = 3.3 [range 2.5–3.3] ratio | 2.1 | yes |
| 3.3 | E061 (T04) measured/predicted amplitude (model) = 3.3 [IQR 1.6–9.4] ratio | E122 (T34) sea-ice window / tau_c = 3.3 [range 2.5–3.3] ratio | 0.0 | yes |

### Pairs matching only by interval overlap (188), sorted by central-value difference (unassessed)

| Entry A | Entry B | central Δ% |
|---|---|---|
| E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | E082 (T18) fraction explained by surface fluids = 0.38 fraction | 5 |
| E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 5 |
| E043 (T10) CSG max ratio = 0.9206 dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 5 |
| E054 (T11) lifetime exponent short window, critical = 1.58 [range 1.5–1.66] dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 5 |
| E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 5 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | 5 |
| E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | 5 |
| E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 5 |
| E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 5 |
| E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 5 |
| E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 5 |
| E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | E117 (T31) home yellows ratio per foul ghost = 1.026 ratio | 5 |
| E043 (T10) CSG max ratio = 0.9206 dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 5 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 6 |
| E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | E116 (T30) >2/>3/>4/>6 d exceedance ratios = 1.36 [range 1.30–1.43] ratio | 6 |
| E043 (T10) ORW one-term obs/pred at g<=40 = 1.165 [range 1.10–1.23] ratio | E065 (T13) English mid-rank Zipf slope = -1.1 dimensionless | 6 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | 6 |
| E030 (T06) exponent range under taxonomic controls = 0.7 [range 0.693–0.711] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 6 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | 6 |
| E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | E083 (T18) ENSO-linear share of 2026 rise = 0.425 [range 0.40–0.45] fraction | 6 |
| E083 (T18) ENSO-linear share of 2026 rise = 0.425 [range 0.40–0.45] fraction | E118 (T31) I² goal effect = 0.4 fraction | 6 |
| E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | E121 (T33) M>=7 rate pre -> post = 1.18 [6.61 -> 7.77 /yr] ratio | 6 |
| E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 6 |
| E032 (T06) linear PGLS exponent = 0.713 [0.010] dimensionless | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 6 |
| E043 (T10) CSG max ratio = 0.9206 dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 6 |
| E048 (T11) critical GW exponent alpha_hat = 1.49 dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 6 |
| E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 6 |
| E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 6 |
| E029 (T06) slope below 10 kg = 0.675 dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 6 |
| E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 6 |
| E068 (T13) real gap-CV>1.5 share = 0.15 [range 0.10–0.20] fraction | E096 (T23) MLO amplitude growth 1960-2025 = 0.16 [range 0.13–0.17] fraction | 6 |
| E054 (T11) gamma (crackling) short window = 1.6 [range 1.5–1.7] dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 6 |
| E075 (T15) productivity alpha (Poisson GLM) = 0.93 [range 0.920–0.938] dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 6 |
| E046 (T04) sigma_C / sigma_T mean ratio = 1.497 ratio | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 6 |
| E029 (T06) slope above 10 kg = 0.841 dimensionless | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | 7 |
| E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | E121 (T33) M>=7 ratio vs 1990 baseline = 1.06 ratio | 7 |
| E111 (T28) B*ratio growth per 3x B (zeros) = 1.4 [GUE 2.4] ratio | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 7 |
| E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 7 |
| E048 (T11) Beggs-Plenz slope = -1.5 [0.008] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 7 |
| E055 (T11) lifetime slope k=1 = -1.5 dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 7 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 7 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 7 |
| E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 7 |
| E043 (T10) CSG max ratio = 0.9206 dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 7 |
| E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 7 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E030 (T06) exponent range under taxonomic controls = 0.7 [range 0.693–0.711] dimensionless | 7 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 7 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 7 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E077 (T16) Waldmeier r cycles 10-25 = -0.603 correlation | 7 |
| E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E079 (T16) \|N-S\| vs \|area-SN\| peak offset r = 0.51 [Spearman 0.57] correlation | 7 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E087 (T19) hinge/quadratic RSS ratio = 0.802 ratio | 7 |
| E048 (T11) log-log slope sigma=0.95, s<=50 = -1.51 [range -1.49…-1.52] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 7 |
| E097 (T23) BRW amplitude growth 1975-2025 = 0.34 fraction | E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | 7 |
| E043 (T10) CSG max ratio = 0.9206 dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 7 |
| E032 (T06) linear PGLS exponent = 0.713 [0.010] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 7 |
| E065 (T13) monkey hapax share = 0.92 [real 0.39–0.44] fraction | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 7 |
| E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 7 |
| E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | E117 (T31) home yellows ratio per foul ghost = 1.026 ratio | 8 |
| E035 (T06) common within-order exponent = 0.725 [range 0.72–0.73] dimensionless | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 8 |
| E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | E108 (T28) BBLM amplitude fit = 0.67 [range 0.61–0.73] dimensionless | 8 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E113 (T29) UA Hill zeta above 5k = 0.704 dimensionless | 8 |
| E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | E121 (T33) M>=7.5 rate ratio = 1.29 [3.03 -> 3.92 /yr] ratio | 8 |
| E022 (T08) SGC-founder growth, KD-sim, FH-w PR success = 0.29 fraction | E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | 8 |
| E058 (T10) HL residual sd/sqrt(obs) to 4e18 = 0.94 dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 8 |
| E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | E103 (T26) beam-bottle gap, fractional = 0.0109 fraction | 8 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | 8 |
| E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 8 |
| E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 8 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 9 |
| E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 9 |
| E106 (T27) Dicke ratio maxima = 1.09 [clock 0.46, RW 1.65–1.72] dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 9 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E032 (T06) linear PGLS exponent = 0.713 [0.010] dimensionless | 9 |
| E054 (T11) lifetime exponent short window, critical = 1.58 [range 1.5–1.66] dimensionless | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 9 |
| E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 9 |
| E058 (T10) HL residual sd/sqrt(obs) at 1e15 = 0.95 dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 9 |
| E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 9 |
| E035 (T06) common within-order exponent = 0.725 [range 0.72–0.73] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 9 |
| E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 9 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | 9 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 9 |
| E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 9 |
| E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | E116 (T30) >2/>3/>4/>6 d exceedance ratios = 1.36 [range 1.30–1.43] ratio | 9 |
| E062 (T05) Berger-Hill bound ratio at mu=0 = 0.955 ratio | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 9 |
| E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 9 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 9 |
| E090 (T20) low-frequency share of residual variance needed = 0.9 fraction | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 9 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 10 |
| E058 (T10) HL residual sd/sqrt(obs) at 1e12 = 0.96 dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 10 |
| E068 (T13) real gap-CV>1.5 share = 0.15 [range 0.10–0.20] fraction | E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | 10 |
| E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | E110 (T28) adjacent-spacing correlation zeros = -0.35 [range -0.356…-0.347] correlation | 10 |
| E054 (T11) gamma (crackling) short window = 1.6 [range 1.5–1.7] dimensionless | E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | 10 |
| E045 (T05) GR energy power-law exponent used = 1.667 [=5/3] dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 10 |
| E054 (T11) gamma (crackling) short window = 1.6 [range 1.5–1.7] dimensionless | E076 (T15) mb-only b = 1.78 [range 1.69–1.88] dimensionless | 10 |
| E101 (T25) empirical/Gaussian drift record highs = 1.236 [169.6/137.2] ratio | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 10 |
| E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E087 (T19) hinge/quadratic RSS ratio = 0.802 ratio | 10 |
| E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 10 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E035 (T06) common within-order exponent = 0.725 [range 0.72–0.73] dimensionless | 10 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | 10 |
| E112 (T29) Zipf exponent places top-135 (GI) = 1.44 [0.18] dimensionless | E121 (T33) M>=7.5 rate ratio = 1.29 [3.03 -> 3.92 /yr] ratio | 10 |
| E103 (T26) beam-bottle gap, fractional = 0.0109 fraction | E110 (T28) s² block-variance ratio B=1000 high = 0.0122 [0.0017] ratio | 11 |
| E075 (T15) day-1 b for M>=8 = 0.99 [vs later 1.18] dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 11 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E113 (T29) Rozenfeld CCA zeta = 0.97 [0.06] dimensionless | 11 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E121 (T33) Poisson dispersion index (E122) = 0.97 dimensionless | 11 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E087 (T19) hinge/quadratic RSS ratio = 0.802 ratio | 11 |
| E078 (T16) area Waldmeier r (13-mo) = -0.28 [p 0.33] correlation | E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | 11 |
| E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | E122 (T34) CET Haar exponent below = -0.28 dimensionless | 11 |
| E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | E122 (T34) best coupling correlation (LOD->quakes lag 0) = 0.28 [p 0.12] correlation | 11 |
| E054 (T11) lifetime exponent short window, critical = 1.58 [range 1.5–1.66] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 11 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E087 (T19) hinge/quadratic RSS ratio = 0.802 ratio | 12 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E098 (T24) adjacent log-radius correlation = 0.573 [Weiss 0.65] correlation | 12 |
| E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 12 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 12 |
| E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | 12 |
| E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 12 |
| E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | E120 (T32) fractional d = 0.36 dimensionless | 12 |
| E054 (T11) gamma (crackling) short window = 1.6 [range 1.5–1.7] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 13 |
| E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 13 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E112 (T29) Zipf exponent MSA top-135 (Hill) = 0.99 [0.09] dimensionless | 13 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E077 (T16) Waldmeier r cycles 12-25 = -0.567 correlation | 13 |
| E068 (T13) real gap-CV>1.5 share = 0.15 [range 0.10–0.20] fraction | E099 (T24) size-diff slope with period ratio = 0.172 [halved to 0.087 excl. valley pairs] dex per dex | 13 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E113 (T29) UA Hill zeta above 402k = 0.994 [0.098] dimensionless | 13 |
| E046 (T04) fraction sigma_T >= average heuristic = 0.46 fraction | E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | 13 |
| E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 13 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | 13 |
| E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E098 (T24) adjacent log-radius correlation = 0.573 [Weiss 0.65] correlation | 13 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E077 (T16) Waldmeier r(T,A) cycles 1-25 = -0.751 correlation | 13 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E098 (T24) non-adjacent pair correlation = 0.561 correlation | 14 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E122 (T34) Nino3.4 Haar exponent below = -0.56 dimensionless | 14 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 14 |
| E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | E121 (T33) M>=7.5 rate ratio = 1.29 [3.03 -> 3.92 /yr] ratio | 14 |
| E067 (T13) splice slope = -0.95 [range -0.90…-1.00] dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 14 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E122 (T34) sea-ice Haar exponent above tau_c = 0.76 dimensionless | 14 |
| E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E098 (T24) non-adjacent pair correlation = 0.561 correlation | 15 |
| E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E122 (T34) Nino3.4 Haar exponent below = -0.56 dimensionless | 15 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | 15 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E122 (T34) quake-count Haar exponent = -0.55 [white noise -0.5] dimensionless | 15 |
| E096 (T23) MLO amplitude growth 1960-2025 = 0.16 [range 0.13–0.17] fraction | E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | 16 |
| E076 (T15) mb-only b = 1.78 [range 1.69–1.88] dimensionless | E113 (T29) places Hill zeta above 402k = 1.499 [0.216] dimensionless | 16 |
| E045 (T05) GR energy power-law exponent used = 1.667 [=5/3] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 16 |
| E038 (T06) common within-order exponent, 95% CI = 0.725 [range 0.70–0.75] dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 16 |
| E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 16 |
| E066 (T13) Heaps exponent (real) = 0.55 [range 0.5–0.6] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 17 |
| E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E122 (T34) quake-count Haar exponent = -0.55 [white noise -0.5] dimensionless | 17 |
| E068 (T13) real gap-CV>1.5 share = 0.15 [range 0.10–0.20] fraction | E100 (T25) CET record lows 1990-2025 / iid = 0.18 ratio | 17 |
| E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 17 |
| E082 (T18) fraction explained by surface fluids = 0.38 fraction | E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | 17 |
| E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 17 |
| E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | E101 (T25) GPD xi winter = -0.26 [vs -0.13] dimensionless | 17 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E037 (T06) Carnivora exponent = 0.788 [0.035] dimensionless | 18 |
| E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | E110 (T28) s² block-variance ratio B=1000 high = 0.0122 [0.0017] ratio | 18 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 18 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E097 (T23) MLO-PDO correlation = 0.53 correlation | 18 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E122 (T34) GMST Haar exponent above tau_c = 0.53 [90% 0.22–0.80] dimensionless | 18 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E076 (T15) Mw-only b = 0.87 [range 0.81–0.94] dimensionless | 19 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | 19 |
| E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 20 |
| E019 (T02) error needed to close gap via one correction (x quoted sigma) = 30 [range 22–39] ratio | E025 (T08) success ratio with polar founder in A, KD-sim = 24 ratio | 20 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E066 (T13) Simon hapax share = 0.52 fraction | 20 |
| E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | E067 (T13) mid-rank slope with stopwords removed = -0.72 [range -0.62…-0.82] dimensionless | 20 |
| E112 (T29) Zipf exponent MSA top-135 (GI) = 1.11 [0.14] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 21 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E113 (T29) UA Hill zeta above 100k = 0.823 [0.047] dimensionless | 21 |
| E097 (T23) BRW/MLO relative growth ratio = 2.6 ratio | E122 (T34) sea-ice window / tau_c = 3.3 [range 2.5–3.3] ratio | 21 |
| E029 (T06) Kleiber exponent OLS = 0.709 [range 0.65–0.83 across choices] dimensionless | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | 21 |
| E078 (T16) area threshold-profile r = -0.4 [range -0.38…-0.49] correlation | E099 (T24) soft-ramp detection-null r = 0.315 [range 0.24–0.39] correlation | 21 |
| E076 (T15) mb-only b = 1.78 [range 1.69–1.88] dimensionless | E116 (T30) storm-count ratio per duration bin = 1.4 [range 1.24–1.72] ratio | 21 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E079 (T16) \|N-S\| vs \|area-SN\| peak offset r = 0.51 [Spearman 0.57] correlation | 22 |
| E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | E077 (T16) Waldmeier r range with smoothing = -0.66 [range -0.540…-0.782] correlation | 24 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E075 (T15) productivity exponent alpha (NB) = 0.865 [range 0.75–0.97] dimensionless | 25 |
| E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | E100 (T25) CET record lows 1990-2025 / iid = 0.18 ratio | 25 |
| E039 (T08) aptamer codons reassigned = 0.2 [2/10 vs 6/14] fraction | E068 (T13) real gap-CV>1.5 share = 0.15 [range 0.10–0.20] fraction | 25 |
| E068 (T13) real gap-CV>1.5 share = 0.15 [range 0.10–0.20] fraction | E090 (T20) England 2025 pause frequency = 0.2 fraction | 25 |
| E020 (T08) fraction of way from random to best code = 0.65 [range 0.50–0.80] fraction | E043 (T10) HL residual sd / sqrt(N) = 0.9 [range 0.8–1.0] dimensionless | 28 |
| E039 (T08) aptamer codons reassigned = 0.2 [2/10 vs 6/14] fraction | E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | 32 |
| E090 (T20) England 2025 pause frequency = 0.2 fraction | E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | 32 |
| E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | E110 (T28) s² block-variance ratio B=1000 low = 0.0065 ratio | 35 |
| E091 (T21) dipole 1900-2025 total change = -0.076 fraction | E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | 44 |
| E091 (T21) non-dipole power share = 0.071 [1900: 0.033] fraction | E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | 47 |
| E094 (T21) prior alone fraction = 0.07 [range 0.077–0.107 at era fields] fraction | E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | 48 |
| E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | E100 (T25) CET record lows 2016-2025 / iid = 0.07 ratio | 48 |
| E098 (T24) hard-cut detection-null r = 0.135 [range 0.07–0.20] correlation | E122 (T34) GMST Haar exponent below = -0.07 dimensionless | 48 |
| E068 (T13) real gap-CV>1.5 share = 0.15 [range 0.10–0.20] fraction | E094 (T21) prior alone fraction = 0.07 [range 0.077–0.107 at era fields] fraction | 53 |
| E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | E080 (T17) lunar first-harmonic amplitude = 0.00086 fraction | 91 |
| E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | E051 (T04) leading coefficient agreement = 0.0002 fraction | 98 |
| E016 (T02) LKB 2011->2020 h/m shift = 3e-09 [~] fraction | E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | 100 |
| E016 (T02) largest correction, Cs beam (Gouy/wavefront) = 2.6e-09 fraction of alpha | E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | 100 |
| E016 (T02) Cs-Rb gap in alpha (fractional) = 1.17e-09 dimensionless | E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | 100 |
| E016 (T02) largest correction, Rb beam = 1.08e-09 fraction of alpha | E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | 100 |
| E063 (T02) survival-weighting term (beta 0.05) = -6e-11 fraction of alpha | E021 (T08) random-founder codes reaching SGC level, FH-w PR = 0.01 [range 0–0.02] fraction | 100 |

### Rates of change: unit-free comparison (unassessed)

Raw rates (mm/yr, ppm/decade, °C/decade, events/yr, ...) cannot be compared across subjects because the units are arbitrary. `numbers-index.csv` has 32 rate rows; 19 rows (rates and a few ratios) have a unit-free form (ratio post/pre, or fractional change per year/century relative to a stated base) with the conversion written next to it. Many rates (e.g. temperature-anomaly slopes, extent trends) have no natural base, so no unit-free value is given. Raw rates with unit-free forms where available:

| Entry (thread) | rate | unit-free value | conversion |
|---|---|---|---|
| E049 (T03) | H0 shift from CCHP subset -1.1 km/s/Mpc | -0.015 | -1.1/~73 per fraction of H0 |
| E081 (T18) | 365-day mean LOD, Oct 2026 0.37 ms | 1.8e-09 | 0.67 ms over 4.2 yr / 8.64e7 ms per day per yr; derived by this index |
| E082 (T18) | 2026 rise in 365-d mean LOD 0.478 ms per yr | 5.5e-09 | 0.478 ms /yr / 8.64e7 ms (day); derived |
| E086 (T19) | sea-level acceleration (NOAA) 0.078 mm/yr² | 0.039 | acceleration / rate(~2 mm/yr) per yr -> fractional rate growth/yr; derived |
| E086 (T19) | sea-level rate change 2.5 mm/yr | 2.25 | ratio post/pre rate |
| E091 (T21) | dipole 1900-2025 total change -0.076 fraction | -0.00061 | -7.6%/125 yr per yr; derived |
| E091 (T21) | dipole LS decay -0.063 per century | -0.00063 | -6.3%/century = -6.3e-4 per yr relative |
| E091 (T21) | dipole recent decay (since 2005) -0.0485 per century | -0.000485 | per yr relative |
| E091 (T21) | dipole 5-yr rates range -0.06 per century | -0.0006 | per yr relative (midpoint) |
| E092 (T21) | modern century decline (gufm1 1890-1990) -0.06 fraction/century | -0.0006 | per yr relative |
| E096 (T23) | MLO amplitude growth 1960-2025 0.16 fraction | 0.0024 | 0.16/65 yr per yr; derived |
| E096 (T23) | MLO growth rate 0.15 ppm/decade | 0.0023 | 15%/65 yr per yr relative (stated % and span) |
| E097 (T23) | BRW amplitude growth 1975-2025 0.34 fraction | 0.0068 | 0.34/50 yr per yr; derived |
| E103 (T26) | beam-bottle gap, fractional 0.0109 fraction | 0.0109 | 9.6/878.3; dimensionless |
| E114 (T30) | short-lived era mean 2005-25 4.81 storms/yr | 8.15 | ratio 2005-25/1878-99; dimensionless |
| E114 (T30) | >2d era mean 2005-25 11.81 storms/yr | 1.46 | ratio 2005-25/1878-99; dimensionless |
| E119 (T32) | GMST slope after hinge 0.39 °C/decade | 2.44 | ratio post/pre slope; dimensionless |
| E121 (T33) | M>=8 rate 2011.6-2026.9 0.784 events/yr | 1.054 | ratio post/pre; dimensionless |
| E121 (T33) | M>=8 burst rate 2004.97-2011.2 1.445 events/yr | 1.94 | ratio to long-run 0.744; dimensionless |

**Rate near-matches.** Within 5%: **0** of 154 cross-thread pairs (pool 19 unit-free values). Chance baseline (lognormal, same spread): 0.78 ± 0.88 matches, so zero is expected; the pool is too small to say much. The user's illustrative case (continental drift speed vs galactic motion speed) has no counterpart in the journal: no plate-motion or galactic-motion quantity is indexed. Closest pairs (within 25%, unassessed, listed for completeness):

| Δ% | A | B |
|---|---|---|
| 8 | E086 sea-level rate change unit-free 2.25 | E119 GMST slope after hinge unit-free 2.44 |
| 14 | E086 sea-level rate change unit-free 2.25 | E121 M>=8 burst rate 2004.97-2011.2 unit-free 1.94 |
| 20 | E119 GMST slope after hinge unit-free 2.44 | E121 M>=8 burst rate 2004.97-2011.2 unit-free 1.94 |
| 25 | E114 >2d era mean 2005-25 unit-free 1.46 | E121 M>=8 burst rate 2004.97-2011.2 unit-free 1.94 |

### Timescales (converted to years; unassessed)

Pool: 16 timescale values. Within 5% across threads: **0** of 105 pairs (chance baseline 0.56 ± 0.77). Closest cross-thread pairs within 25%:

| Entry A | Entry B | years A | years B | Δ% |
|---|---|---|---|---|
| E077 rise time range | E122 tau_c Arctic sea ice (Sept) | 4.9 | 6 | 18 |
| E090 low-frequency AR(1) timescale needed | E122 Lovejoy tau_c industrial | 25 | 20 | 20 |

All timescale values (years): E103 tau J-PARC electron beam = 2.78e-05; E103 tau UCN storage = 2.78e-05; E103 tau proton beam = 2.81e-05; E104 tau(1+3λ²) constant = 0.000164; E083 ONI lead time = 0.08333; E106 jitter sd (walk+jitter fit) = 0.6; E106 walk sd per cycle = 0.6; E079 N-S peak offset mean = 1.48; E077 rise time range = 4.9; E122 tau_c Arctic sea ice (Sept) = 6; E122 tau_c GMST = 8; E122 Lovejoy tau_c industrial = 20; E090 low-frequency AR(1) timescale needed = 25; E094 tau_dip = 171.3; E094 tau_DP (paper Table 2) = 183.2; E122 Lovejoy tau_c CET = 400

## Constant near-matches (unassessed)

**Expression list (143 distinct values):** constants 1, π, π², e, ln 2, ln 3, ln 10, golden ratio φ, √2, √3, Euler γ, 6/π², 1/π, each multiplied by 1/4, 1/3, 1/2, 2/3, 3/4, 1, 4/3, 3/2, 2, 3, 4 (duplicates by value removed). **Tolerance 1%** relative. Pool: the same dimensionless values as above (131; 123 in 0.01-100).

**Chance baseline.** Fraction of the log axis within 1% of at least one of the 143 expressions is roughly 20-30% across 0.1-10 (there are many expressions near 0.5-3).
- Observed: **58 of 131** values lie within 1% of at least one expression (58 of 123 in the 0.01-100 range).
- Random sets of 123 numbers against the same list (500 draws): log-uniform 0.01-100: **32 ± 5**; lognormal fitted to the core values: **60 ± 6**; observed values with 10% jitter: **65 ± 5**. (Lognormal fitted to all 131 values: 27 ± 5, a poor model.)
- Reading: the observed count matches the baselines that follow the value distribution (≈60-65) and is above only the log-uniform baseline (≈32), again because real values sit in the crowded 0.3-3 range where the expression list is dense. **No excess over chance is demonstrated.**

### Hits within 1% (unassessed; 'definitional' rows are set by theory/closed form, not coincidences)

| Entry (thread) | quantity | value | nearest expression | Δ% | other hits in 1% | note |
|---|---|---|---|---|---|---|
| E022 (T08) | SGC-founder growth, KD-sim, FH-w PR success | 0.29 | 1/2·γ_E = 0.2886 | 0.48 |  | unassessed |
| E029 (T06) | Kleiber exponent OLS | 0.709 | 1/2·√2 = 0.7071 | 0.27 |  | unassessed |
| E029 (T06) | slope below 10 kg | 0.675 | 1/4·e = 0.6796 | 0.67 |  | unassessed |
| E030 (T06) | exponent range under taxonomic controls | 0.7 | ln2 = 0.6931 | 0.99 |  | unassessed |
| E032 (T06) | linear PGLS exponent | 0.713 | 1/2·√2 = 0.7071 | 0.83 |  | unassessed |
| E037 (T06) | Carnivora exponent | 0.788 | 1/4·π = 0.7854 | 0.33 |  | unassessed |
| E043 (T10) | HL residual sd / sqrt(N) | 0.9 | 1/3·e = 0.9061 | 0.67 |  | unassessed |
| E043 (T10) | ORW one-term obs/pred at g<=40 | 1.165 | 2/3·√3 = 1.1547 | 0.89 | 2/1·γ_E (0.92%) | unassessed |
| E043 (T10) | CSG max ratio | 0.9206 | 4/3·ln2 = 0.9242 | 0.39 | 3/2·6/π² (0.96%) | unassessed |
| E058 (T10) | HL residual sd/sqrt(obs) at 1e12 | 0.96 | 3/1·1/π = 0.9549 | 0.53 |  | unassessed |
| E058 (T10) | HL residual sd/sqrt(obs) at 1e15 | 0.95 | 3/1·1/π = 0.9549 | 0.52 | 2/3·√2 (0.76%) | unassessed |
| E058 (T10) | HL residual sd/sqrt(obs) to 4e18 | 0.94 | 2/3·√2 = 0.9428 | 0.30 |  | unassessed |
| E062 (T05) | Berger-Hill bound ratio at mu=0 | 0.955 | 3/1·1/π = 0.9549 | 0.01 |  | definitional: closed form 3/π from the k=1 Fourier term (E062 states 3/π ≈ 0.955) |
| E046 (T04) | fraction sigma_T >= average heuristic | 0.46 | 2/3·ln2 = 0.4621 | 0.45 | 3/4·6/π² (0.89%) | unassessed |
| E046 (T04) | sigma_C / sigma_T mean ratio | 1.497 | 3/2 = 1.5000 | 0.20 |  | unassessed |
| E061 (T04) | measured/predicted amplitude (model) | 3.3 | 3/1·ln3 = 3.2958 | 0.13 | 1/3·π² (0.31%) | unassessed |
| E048 (T11) | log-log slope sigma=0.95, s<=50 | -1.51 | 3/2 = 1.5000 | 0.67 |  | definitional: finite-window estimate; theory 3/2 at σ=1 only |
| E048 (T11) | Beggs-Plenz slope | -1.5 | 3/2 = 1.5000 | 0.00 |  | definitional: theory value 3/2 (mean-field branching); the entry compares estimates to it |
| E048 (T11) | critical GW exponent alpha_hat | 1.49 | 3/2 = 1.5000 | 0.67 |  | definitional: finite-sample estimate of the theory value 3/2 |
| E054 (T11) | lifetime exponent short window, critical | 1.58 | 1/2·π = 1.5708 | 0.59 |  | unassessed |
| E055 (T11) | lifetime slope k=1 | -1.5 | 3/2 = 1.5000 | 0.00 |  | definitional: theory value (3/2 for k=1) |
| E055 (T11) | lifetime slope k=2 | -2 | 2/1 = 2.0000 | 0.00 |  | definitional: theory value (2 for k=2) |
| E065 (T13) | English mid-rank Zipf slope | -1.1 | ln3 = 1.0986 | 0.13 |  | unassessed |
| E065 (T13) | monkey hapax share | 0.92 | 4/3·ln2 = 0.9242 | 0.45 | 3/2·6/π² (0.89%) | unassessed |
| E066 (T13) | Simon hapax share | 0.52 | 3/4·ln2 = 0.5199 | 0.03 |  | unassessed |
| E066 (T13) | Heaps exponent (real) | 0.55 | 1/2·ln3 = 0.5493 | 0.13 |  | unassessed |
| E067 (T13) | splice slope | -0.95 | 3/1·1/π = 0.9549 | 0.52 | 2/3·√2 (0.76%) | unassessed |
| E075 (T15) | productivity exponent alpha (NB) | 0.865 | 3/2·γ_E = 0.8658 | 0.10 | 1/2·√3 (0.12%) | unassessed |
| E075 (T15) | productivity alpha (Poisson GLM) | 0.93 | 4/3·ln2 = 0.9242 | 0.63 |  | unassessed |
| E076 (T15) | Mw-only b | 0.87 | 1/2·√3 = 0.8660 | 0.46 | 3/2·γ_E (0.48%) | unassessed |
| E077 (T16) | Waldmeier r(T,A) cycles 1-25 | -0.751 | 3/4 = 0.7500 | 0.13 |  | definitional: 3/4 here is the Kleiber exponent hypothesis in E029-E038, not a constant; label collision |
| E077 (T16) | Waldmeier r cycles 10-25 | -0.603 | 6/π² = 0.6079 | 0.81 |  | unassessed |
| E077 (T16) | Waldmeier r range with smoothing | -0.66 | 2/3 = 0.6667 | 1.00 |  | unassessed |
| E083 (T18) | ENSO-linear share of 2026 rise | 0.425 | 4/3·1/π = 0.4244 | 0.14 |  | unassessed |
| E087 (T19) | hinge/quadratic RSS ratio | 0.802 | 1/2·φ = 0.8090 | 0.87 |  | unassessed |
| E090 (T20) | low-frequency share of residual variance needed | 0.9 | 1/3·e = 0.9061 | 0.67 |  | unassessed |
| E096 (T23) | MLO amplitude growth 1960-2025 | 0.16 | 1/2·1/π = 0.1592 | 0.53 |  | unassessed |
| E097 (T23) | BRW/MLO relative growth ratio | 2.6 | 3/2·√3 = 2.5981 | 0.07 |  | unassessed |
| E098 (T24) | adjacent log-radius correlation | 0.573 | 1/4·ln10 = 0.5756 | 0.46 | γ_E (0.73%), 1/3·√3 (0.75%) | unassessed |
| E099 (T24) | size-diff slope with period ratio | 0.172 | 1/4·ln2 = 0.1733 | 0.74 |  | unassessed |
| E100 (T25) | CET record highs 1990-2025 / iid | 3.23 | 2/1·φ = 3.2361 | 0.19 |  | unassessed |
| E100 (T25) | whole-series highs / iid | 1.098 | ln3 = 1.0986 | 0.06 |  | unassessed |
| E106 (T27) | Dicke ratio maxima | 1.09 | ln3 = 1.0986 | 0.78 |  | unassessed |
| E108 (T28) | BBLM amplitude fit | 0.67 | 2/3 = 0.6667 | 0.50 |  | unassessed |
| E110 (T28) | adjacent-spacing correlation zeros | -0.35 | 1/2·ln2 = 0.3466 | 0.99 |  | unassessed |
| E111 (T28) | B*ratio growth per 3x B (zeros) | 1.4 | 2/1·ln2 = 1.3863 | 0.99 |  | unassessed |
| E113 (T29) | UA Hill zeta above 402k | 0.994 | 1 = 1.0000 | 0.60 |  | unassessed |
| E113 (T29) | places Hill zeta above 402k | 1.499 | 3/2 = 1.5000 | 0.07 |  | unassessed |
| E113 (T29) | UA Hill zeta above 100k | 0.823 | 3/4·ln3 = 0.8240 | 0.12 |  | unassessed |
| E113 (T29) | UA Hill zeta above 5k | 0.704 | 1/2·√2 = 0.7071 | 0.44 |  | unassessed |
| E116 (T30) | storm-count ratio per duration bin | 1.4 | 2/1·ln2 = 1.3863 | 0.99 |  | unassessed |
| E116 (T30) | >2/>3/>4/>6 d exceedance ratios | 1.36 | 1/2·e = 1.3591 | 0.06 |  | unassessed |
| E116 (T30) | <=1 d bin ratio | 2.46 | 1/4·π² = 2.4674 | 0.30 |  | unassessed |
| E121 (T33) | M>=7.5 rate ratio | 1.29 | 3/4·√3 = 1.2990 | 0.70 |  | unassessed |
| E121 (T33) | M>=7 ratio vs 1990 baseline | 1.06 | 3/4·√2 = 1.0607 | 0.06 |  | unassessed |
| E122 (T34) | sea-ice Haar exponent above tau_c | 0.76 | 1/3·ln10 = 0.7675 | 0.98 |  | unassessed |
| E122 (T34) | quake-count Haar exponent | -0.55 | 1/2·ln3 = 0.5493 | 0.13 |  | unassessed |
| E122 (T34) | sea-ice window / tau_c | 3.3 | 3/1·ln3 = 3.2958 | 0.13 | 1/3·π² (0.31%) | unassessed |

### Tighter tolerances (counts)

| tolerance | observed values hitting | lognormal-core baseline | jittered-resample baseline |
|---|---|---|---|
| 0.3% | 24 | 19.9 ± 4.3 | 22.0 ± 4.2 |
| 0.1% | 11 | 6.9 ± 2.6 | 7.7 ± 2.5 |

Values within 0.1%: E062 Berger-Hill bound ratio at mu=0 = 0.955; E048 Beggs-Plenz slope = -1.5; E055 lifetime slope k=1 = -1.5; E055 lifetime slope k=2 = -2; E066 Simon hapax share = 0.52; E075 productivity exponent alpha (NB) = 0.865; E097 BRW/MLO relative growth ratio = 2.6; E100 whole-series highs / iid = 1.098; E113 places Hill zeta above 402k = 1.499; E116 >2/>3/>4/>6 d exceedance ratios = 1.36; E121 M>=7 ratio vs 1990 baseline = 1.06. Of these, E062 0.955 (=3/π), E048 -1.5, E055 -1.5 and -2 are theory-set or closed-form (definitional). The others are empirical values quoted to 2-4 significant digits (e.g. 0.52, 2.6, 1.36), so a 'hit' at 0.1% is within their own rounding and carries no weight. At 0.1% the observed count (11) is within about 1.5 sd of the baselines (≈7 ± 2.6) and falls to 4 if the definitional ones are removed.

### Dimensionless 'other' values (not in the baseline pool; unassessed)

| Entry | quantity | value | hits within 1% |
|---|---|---|---|
| E062 (T05) | lognormal Benford rate coefficient exp(-2π²s²) | 19.74 | 2/1·π² (stated closed form: =2π²) |
| E048 (T11) | Beggs branching parameter | 1.04 | 1/3·π, 3/2·ln2  |
| E069 (T13) | cache median gap CV | 1.15 | 2/3·√3, 2/1·γ_E, 1/2·ln10  |
| E107 (T27) | AR(1) rho minima | 0.92 | 4/3·ln2, 3/2·6/π²  |
| E107 (T27) | AR(1) rho maxima | 0.66 | 2/3  |
| E108 (T28) | Lambda (BBLM) | 1.573 | 1/2·π  |
| E108 (T28) | C (BBLM) | 1.472 | 4/3·ln3  |
| E120 (T32) | AR(1) phi annual adjusted | 0.47 | 1/3·√2  |

Note: BBLM Λ = 1.573151 (E108) is 0.15% from π/2 = 1.570796 (derived by this index; listed above as 1/2·π). Λ is defined by prime sums in the paper; any link to π/2 would be numerology unless derived. E062's 2π² row is a closed-form coefficient (definitional). Other rows here have no stated closed form.

## Correction chains (final status)

Entries whose record contains a correction or retraction, with the correcting entry where the journal names one. Read these before quoting an old number.

| Entry | Correction note (from record) | Related |
|---|---|---|
| E004 | Corrects E003. | E003 |
| E006 | Wiki frozen 30 Jun 2026: 18 (later 19) standalone full solutions; 10/61 rows (16%) in 1(a) incorrect; revised 5/12 (E007) -> FINAL 6/13 (E013). | E003,E007,E013 |
| E007 | Revises ∃ share to 5/12. | E009,E006 |
| E008 | 'Opaque, unexplained' status CORRECTED by E014 (humans explained within ~4 days). | E014 |
| E010 | terminology corrected (not 'double star'). | E005 |
| E013 | FINAL ∃-share 6/13 (corrects E006/E007 5/12). | E006 |
| E014 | Corrects E008 'opaque'. | E008 |
| E015 | α^-1(g-2) ≈ 137.035999159(15): 3.7σ from Cs, 2.5σ from Rb (corrects E002's 3.9/2.2σ). | E002,E016 |
| E016 | Largest item in both is a modelled beam (Gouy/wavefront) correction: Cs 2.60 ppb, Rb 1.08 ppb (both raise α in the T02 summary); Closing gap via one correction alone needs error 22-39× quoted σ (T02 row). Unit-slip corrections to E002/E015. | E015,E017,E018,E019,E063 |
| E019 | Corrects E016 table-row merge. | E016 |
| E029 | Tb correction lowers slope 0.008-0.012 -- OLS-specific (E032). | E030-E038 |
| E031 | Order-slope heterogeneity 'p≈1e-3-1e-4' holds only for OLS (corrected E033-E035). | E029,E033 |
| E049 | Subset null later matched on distance (E070: P 0.27-0.37; | E070 |
| E050 | 16 later corrected (E059): excluded TRAPPIST-1 e/f/g by 2600 K floor -> ~16 (13-19). | E059,E064 |
| E051 | Excess decade scatter later shown real (E060). | E046,E060 |
| E056 | See E057 correction. | E057 |
| E057 | Corrects E056 range. | E056 |
| E060 | Mean dev σ_T-K ln n oscillates with frac(log2 n): 'dominant harmonic 12, amplitude 3.0->0.46->0.06 steps' (retracted in E061: only harmonics <40 searched); | E061,E051 |
| E067 | ZM2005's mechanism ≈ already tested (corrects E066). | E066,E068 |
| E069 | Corrects E068's 'cache changes counts'. | E068,E095 |
| E072 | k=3: raw +3.4 pp, null -9.1 pp, corrected +12.5 pp (perm p≈0.003, null sd 4.7 pp); 'Carried by ~5 shooters' retracted (E073). | E073 |
| E074 | Predicted slope: see E075 correction. | E075,E076,E121 |
| E075 | predicted slope 1-α/b ≈0.1-0.3 vs observed 0.02 (corrects E074). | E074,E076 |
| E086 | E087 corrects comparator (Nerem raw 0.097). | E087 |
| E089 | Contrast with England 2025 ≈20% was attributed to noise memory -- corrected in E090 (different event definition). | E090 |
| E090 | Corrects E089 gap attribution. | E089,E119,E120,E122 |
| E094 | Corrects E093 (2.2% prior check). | E093 |
| E098 | Null range revised in E099. | E099 |
| E108 | First 2,001,052 zeros (t≤1.13e6, N_eff 2.0-2.7): BBLM 1/N_eff² correction has right shape/sign (χ² vs GUE drops ~3×) but amplitude A=0.61-0.73 (many σ below 1); | E109-E111 |
| E109 | BBLM windows E=2.504e15 (N_eff 7.74) and 1.307e22 (N_eff 11.30) -- corrects E108 conflation. | E108,E110 |
| E111 | corrects E110's prediction. | E110 |
| E119 | p vs fixed φ: 0.114 (φ 0.7), 0.25 (0.8) -- header 'fails at φ≥0.7' corrected by E120 (fixed-φ test, not data-driven). | E120,E087,E090,E122 |
| E120 | Corrects E119. | E119,E090,E122 |

## Thread glossary

| Thread | Subject (first entry's record) | Entries |
|---|---|---|
| T01 | 'alien math': which AI math claims are verified, is any of it non-human in kind? | E001, E003, E004, E005, E006, E007, E008, E009, E010, E011, E012, E013, E014 |
| T02 | fine-structure constant Cs-Rb tension recomputed | E002, E015, E016, E017, E018, E019, E063 |
| T03 | SH0ES vs CCHP: calibrator subset effect | E049, E070 |
| T04 | Collatz total stopping times vs random-walk heuristic | E046, E051, E060, E061 |
| T05 | Benford: which datasets conform | E044, E045, E053, E062 |
| T06 | Kleiber exponent on 638-species mammal BMR compilation | E029, E030, E031, E032, E033, E034, E035, E036, E037, E038, E041, E042 |
| T07 | Cogitate IIT vs GNWT scorecard | E052, E071 |
| T08 | genetic-code error minimisation reproduced | E020, E021, E022, E023, E024, E025, E026, E027, E028, E039, E040 |
| T09 | Landauer bound confirmation | E047, E056, E057 |
| T10 | prime gaps up to 1e9: Cramér vs Hardy-Littlewood | E043, E058 |
| T11 | subcritical branching mimics criticality | E048, E054, E055 |
| T12 | Earth-size HZ planets in the confirmed catalog | E050, E059, E064 |
| T13 | random typing vs English Zipf | E065, E066, E067, E068, E069 |
| T14 | hot hand reproduced from GVT raw data | E072, E073 |
| T15 | Båth's law in USGS catalog | E074, E075, E076 |
| T16 | Waldmeier effect in SILSO v2 | E077, E078, E079 |
| T17 | lunar phase vs US daily births | E080 |
| T18 | Earth's rotation and negative leap second | E081, E082, E083, E084, E085 |
| T19 | sea-level acceleration (NOAA LSA altimetry 1992-2025) | E086, E087 |
| T20 | Arctic September sea-ice 'pause' | E088, E089, E090 |
| T21 | steadiness of geomagnetic dipole decay | E091, E092, E093, E094 |
| T22 | lunar phase vs global M≥5.5 earthquake timing | E095 |
| T23 | Mauna Loa CO2 seasonal amplitude | E096, E097 |
| T24 | 'peas in a pod' vs detection thresholds | E098, E099 |
| T25 | record-breaking temperatures, Central England | E100, E101, E102 |
| T26 | neutron lifetime beam-bottle gap | E103, E104, E105 |
| T27 | solar cycle: clock or random-walk phase | E106, E107 |
| T28 | Riemann zeros vs GUE (BBLM correction) | E108, E109, E110, E111 |
| T29 | Zipf exponent for US cities depends on unit | E112, E113 |
| T30 | Atlantic tropical-storm counts by duration (HURDAT2 1851-2025) | E114, E115, E116 |
| T31 | football home advantage without crowds | E117, E118 |
| T32 | recent acceleration in global surface warming (GISTEMP) | E119, E120 |
| T33 | global M≥7 rate vs Shearer & Stark 2012 | E121 |
| T34 | cross-archive 'window-position' (Haar τc) and coupling long shots | E122 |
| T47 | archive-wide calibration axes: hidden-clock index Λ(m), nonsense-period placebo, moonlight-visibility selection, journal self-audit (opened E180) | E180 |

## Records

Fields: ID, date, thread(s), subject; Key findings (final status; corrections named); Structures; Methods/data on box (verified to exist unless marked); Open/unexplained; Related.

### E001 | 2026-10-31 | T01
- **Subject:** T01 'alien math': which AI math claims are verified, is any of it non-human in kind?
- **Key findings (final):** Verified AI wins are mostly existential/constructive (constructions, counterexamples, bounds); universal results needing new theory are rare. 'Unfamiliar' artifacts were made human-legible within days-weeks (E3, moderate). Ledger L01-L23 started.
- **Structures:** SELECT NULL
- **Methods / data on box:** Literature/ledger; verification scripts for AlphaEvolve 4x4, AlphaTensor, FunSearch cap set, unit-distance exponent. Verified present: `data/`: factorizations_f2.npz; `notes/`: T01_ledger.csv; `notes/cycle0/`: unit_distance_exponent.py, verify_alphaevolve_444.py, verify_alphatensor.py, verify_funsearch_capset.py
- **Open / unexplained:** Any AI-originated definition adopted by mathematicians? NS claim status; base rate of false AI claims.
- **Related:** E003,E006,E014 (same thread; E003/E006 scope the ∃ share); same thread: E003, E004, E005, E006, E007, E008, E009, E010, E011, E012, E013, E014; cited by: E005

### E002 | 2026-10-31 | T02
- **Subject:** T02 fine-structure constant Cs-Rb tension recomputed
- **Key findings (final):** g-2 route 'agrees better with Rb (2.2σ) than Cs (3.9σ)' -> FINAL 2.5σ (Rb) / 3.7σ (Cs) per E015. Gap unit slip fixed in E016: Δα^-1 = 1.60e-7 = 1.17 ppb; Cs-Rb stays 5.5σ.
- **Structures:** SYSCORR
- **Methods / data on box:** alpha_tension.py (notes/cycle0). Verified present: `notes/cycle0/`: alpha_tension.py; `tools/`: arxiv_search.py
- **Open / unexplained:** Detailed error budgets (done E016).
- **Related:** E015,E016,E063; same thread: E015, E016, E017, E018, E019, E063; cited by: E015

### E003 | 2026-10-31 | T01
- **Subject:** T01 ledger v0 and first H1/H2 evidence
- **Key findings (final):** Ledger n=13 classifiable AI claims: exists-type 10/13 ≈ 77% (low confidence). FINAL: scoped to the ledger sample only (E006); L14 'candidate' downgraded (E004).
- **Structures:** SELECT
- **Methods / data on box:** T01_ledger.csv; paper_lookup.py. Verified present: `notes/`: T01_ledger.csv; `tools/`: paper_lookup.py
- **Open / unexplained:** Unbiased denominator for H1.
- **Related:** E004,E006; same thread: E001, E004, E005, E006, E007, E008, E009, E010, E011, E012, E013, E014; cited by: E001, E004, E006

### E004 | 2026-10-31 | T01
- **Subject:** T01 L14 eigenweights assessed
- **Key findings (final):** L14 = AI computation of human-defined constants with standard tools, 3 prompts, no mathematical steering (author's account, E3). Not a concept. Corrects E003.
- **Structures:** NULL
- **Methods / data on box:** Read paper 2601.23245 §1. Verified present: `notes/cycle0/`: feng_eigenweights.html
- **Open / unexplained:** Independent expert check of formulas.
- **Related:** E003; same thread: E001, E003, E005, E006, E007, E008, E009, E010, E011, E012, E013, E014; cited by: E003

### E005 | 2026-10-31 | T01
- **Subject:** T01 Wagner λ1+μ counterexample by brute force
- **Key findings (final):** RL search took hours vs 43 s exhaustive enumeration (different hardware/eras, rough). Smallest violating tree n=18 found; 'min n=18 stated in literature' NOT found (absence of evidence, unverified novelty).
- **Structures:** NULL
- **Methods / data on box:** wagner_trees_exhaustive.py. Verified present: `notes/cycle0/`: wagner_trees_exhaustive.py, wagner_trees_out.txt; `tools/`: paper_lookup.py
- **Open / unexplained:** Is n=18 minimum documented? (E010 adds n=17 'tight' family statement.)
- **Related:** E010,E001; same thread: E001, E003, E004, E006, E007, E008, E009, E010, E011, E012, E013, E014; cited by: E010

### E006 | 2026-10-31 | T01
- **Subject:** T01 Erdős AI-wiki census
- **Key findings (final):** Wiki frozen 30 Jun 2026: 18 (later 19) standalone full solutions; 10/61 rows (16%) in 1(a) incorrect; literature-search finds (40 full) outnumber standalone solutions (19). ∃-share ≈33% heuristic; revised 5/12 (E007) -> FINAL 6/13 (E013). Challenges ledger's 77% (E003).
- **Structures:** SELECT
- **Methods / data on box:** erdos_ai_wiki.md, erdos_stats_history.csv, erdos_problems.yaml (journal text names problems.yaml / statistics_history.csv; actual files carry erdos_ prefix). (journal text cites `data/problems.yaml` and `data/statistics_history.csv`; on the box these are `data/erdos_problems.yaml` and `data/erdos_stats_history.csv`) Verified present: `data/`: erdos_ai_wiki.md, erdos_stats_history.csv; `notes/cycle0/`: erdos_ai_wiki_counts.txt, erdos_status_timeline.txt | not found on box: `data/problems.yaml`, `data/statistics_history.csv`
- **Open / unexplained:** ∃/∀ coding is heuristic; Jul-Oct 2026 missing.
- **Related:** E003,E007,E013; same thread: E001, E003, E004, E005, E007, E008, E009, E010, E011, E012, E013, E014; cited by: E001, E003, E007, E011, E012, E013

### E007 | 2026-10-31 | T01
- **Subject:** T01 Erdős #1196 von Mangoldt-chain method
- **Key findings (final):** Strongest H2 candidate at the time; independent reuse after 6 months = 0 (E009). Revises ∃ share to 5/12.
- **Structures:** NULL
- **Methods / data on box:** ablpst_1196.pdf; paper_lookup.py cites. Verified present: `data/`: ablpst_1196.pdf; `tools/`: paper_lookup.py
- **Open / unexplained:** Reuse tracking; prior art (E009: Erdős 1935 -> Lichtman 2022).
- **Related:** E009,E006; same thread: E001, E003, E004, E005, E006, E008, E009, E010, E011, E012, E013, E014; cited by: E006, E009

### E008 | 2026-10-31 | T01
- **Subject:** T01 Jacobian conjecture n≥3 counterexample verified
- **Key findings (final):** Verified in code: det J ≡ -2, 3-to-1 collision. 'Opaque, unexplained' status CORRECTED by E014 (humans explained within ~4 days). Lean status: formal-conjectures #4474 merged, mathlib #42116 closed duplicate.
- **Structures:** none tagged
- **Methods / data on box:** verify_jacobian_counterexample.py. Verified present: `notes/cycle0/`: verify_jacobian_counterexample.py
- **Open / unexplained:** AI vs human split; Fable transcript public?
- **Related:** E014; same thread: E001, E003, E004, E005, E006, E007, E009, E010, E011, E012, E013, E014; cited by: E014

### E009 | 2026-10-31 | T01
- **Subject:** T01 #1196 primary transcript
- **Key findings (final):** Markov-chain idea appears in GPT-5.4 Pro's own reasoning after 2 prompts, no internet. Semantic Scholar: 6 citing works, none reuse method; OpenAlex 1; no arXiv 'primitive set' paper after 2605.00301 (previous 2024-06). Independent reuse 0.
- **Structures:** NULL
- **Methods / data on box:** gpt54pro_1196_transcript.html; paper_lookup.py. Verified present: `data/`: gpt54pro_1196_transcript.html
- **Open / unexplained:** Was Markov framing key idea or packaging?
- **Related:** E007; same thread: E001, E003, E004, E005, E006, E007, E008, E010, E011, E012, E013, E014; cited by: E007

### E010 | 2026-10-31 | T01
- **Subject:** T01 Wagner Conj 2.1 violators in closed form
- **Key findings (final):** Family D(a,b) solved in closed form, tight at n=17; terminology corrected (not 'double star'). Pencil-and-paper family.
- **Structures:** none tagged
- **Methods / data on box:** wagner_family_exact.py; wagner2021.pdf. Verified present: `data/`: wagner2021.pdf; `notes/cycle0/`: wagner_family_exact.py
- **Open / unexplained:** Is n=18 minimum stated anywhere (OpenAlex 16 citing works, undercount).
- **Related:** E005; same thread: E001, E003, E004, E005, E006, E007, E008, E009, E011, E012, E013, E014; cited by: E005

### E011 | 2026-10-31 | T01
- **Subject:** T01 Erdős #1014 Ramsey ratio
- **Key findings (final):** AI proof = dependent random choice; nontrivial only for k≥5; recombination not new method.
- **Structures:** none tagged
- **Methods / data on box:** erdos_1014.html; openai_ramsey_1014.pdf. Verified present: `data/`: erdos_1014.html, openai_ramsey_1014.pdf
- **Open / unexplained:** AKS-type bound check for k=5 boundary.
- **Related:** E006,E013; same thread: E001, E003, E004, E005, E006, E007, E008, E009, E010, E012, E013, E014

### E012 | 2026-10-31 | T01
- **Subject:** T01 Erdős #1051 irrationality
- **Key findings (final):** Loose AI proof (Aletheia); humans sharpened to optimal golden-ratio threshold (H8).
- **Structures:** none tagged
- **Methods / data on box:** bkkkz_1051.pdf. Verified present: `data/`: bkkkz_1051.pdf
- **Open / unexplained:** Raw Aletheia output unread.
- **Related:** E006; same thread: E001, E003, E004, E005, E006, E007, E008, E009, E010, E011, E013, E014

### E013 | 2026-10-31 | T01
- **Subject:** T01 technique coding #1091 (∃) and #1141 (∀ via Pollack 2017)
- **Key findings (final):** FINAL ∃-share 6/13 (corrects E006/E007 5/12).
- **Structures:** SELECT
- **Methods / data on box:** erdos_1091.html, erdos_1141.html. Verified present: `data/`: erdos_1091.html, erdos_1141.html, erdos_ai_wiki.md
- **Open / unexplained:** Technique for #1091 unknown ([APSSV26b] unread).
- **Related:** E006; same thread: E001, E003, E004, E005, E006, E007, E008, E009, E010, E011, E012, E014; cited by: E006, E011

### E014 | 2026-10-31 | T01
- **Subject:** T01 Jacobian counterexample explained by humans
- **Key findings (final):** Speyer tangent-sweep explanation 23 Jul 2026 (SBS blog 20 Jul), generalised to all n≥3. Corrects E008 'opaque'.
- **Structures:** none tagged
- **Methods / data on box:** jacobian_grading_check.py. Verified present: `notes/cycle0/`: jacobian_grading_check.py
- **Open / unexplained:** Gallagher family public? Fable transcript?
- **Related:** E008; same thread: E001, E003, E004, E005, E006, E007, E008, E009, E010, E011, E012, E013; cited by: E001, E008

### E015 | 2026-10-31 | T02
- **Subject:** T02 g-2 route has its own 5σ theory dispute (10th-order QED)
- **Key findings (final):** Resolved as Monte Carlo bias. α^-1(g-2) ≈ 137.035999159(15): 3.7σ from Cs, 2.5σ from Rb (corrects E002's 3.9/2.2σ). α shift -0.05 ppb. Unit slip (1.13e-8 -> 1.13e-7, 0.82 ppb) fixed by E016.
- **Structures:** SYSCORR
- **Methods / data on box:** notes/cycle1: alpha_C10_shift.py, mc_spike_bias.py. Verified present: `notes/cycle1/`: ahhn.txt, alpha_C10_shift.py, codata.txt, fan.txt, mc_spike_bias.py
- **Open / unexplained:** CODATA 2026 inputs; Parker/Morel budgets (done E016).
- **Related:** E002,E016; same thread: E002, E016, E017, E018, E019, E063; cited by: E002, E016

### E016 | 2026-10-31 | T02
- **Subject:** T02 Cs and Rb error budgets side by side
- **Key findings (final):** Largest item in both is a modelled beam (Gouy/wavefront) correction: Cs 2.60 ppb, Rb 1.08 ppb (both raise α in the T02 summary); gap 1.17 ppb = same size. LKB 2011->2020 h/m shift ≈3 ppb (≈1.5 ppb in α). Closing gap via one correction alone needs error 22-39× quoted σ (T02 row). Unit-slip corrections to E002/E015. Table-1 row merge fixed by E019.
- **Structures:** SYSCORR WINDOW
- **Methods / data on box:** notes/free_hour: alpha_recompute.py, parker.txt, morel.txt, figS6-24.png. Verified present: `notes/cycle0/`: alpha_tension.py; `notes/cycle1/`: codata.txt; `notes/free_hour/`: alpha_recompute.py, citers.txt, figS6-24.png, morel.txt, parker.txt
- **Open / unexplained:** No evidence either correction is wrong.
- **Related:** E015,E017,E018,E019,E063; same thread: E002, E015, E017, E018, E019, E063; cited by: E002, E015, E017, E018, E019, E063

### E017 | 2026-10-31 | T02
- **Subject:** T02 post-2020: any new α?
- **Key findings (final):** No new α from LKB (Rb, since 2020) or Berkeley (Cs, since 2018) as of 2026-10-31. LKB in-situ BEC maps show ppb-scale local k deviations a Gaussian misses; Berkeley rebuilt with larger beam.
- **Structures:** SYSCORR NULL
- **Methods / data on box:** gaudout2025.txt. Verified present: `notes/free_hour/`: gaudout2025.txt
- **Open / unexplained:** When new values arrive.
- **Related:** E016,E063; same thread: E002, E015, E016, E018, E019, E063; cited by: E016

### E018 | 2026-10-31 | T02
- **Subject:** T02 Morel 2020 peer-review file
- **Key findings (final):** Authors told referees 'no clear explanation' for 2011->2020 shift (~3 ppb in h/m, 2.4σ in their terms); beam-noise (2% at 50 µm) 'no confirmed reason'. CODATA wording stronger than authors'.
- **Structures:** SYSCORR
- **Methods / data on box:** morel_peer_review.txt, morel_esm1.pdf. Verified present: `notes/free_hour/`: morel_esm1.pdf, morel_peer_review.txt
- **Open / unexplained:** Was noise included in Gouy MC (E063).
- **Related:** E016,E063; same thread: E002, E015, E016, E017, E019, E063; cited by: E016, E063

### E019 | 2026-10-31 | T02
- **Subject:** T02 loose ends
- **Key findings (final):** CODATA-2014 Cs inputs re-fetched (match); Morel Nature Table 1 = HAL table; Parker Fig. S6 check non-constraining: f=+0.21±0.27, gap-closing f within 0.1-2.1σ across error models. Corrects E016 table-row merge.
- **Structures:** SYSCORR NULL
- **Methods / data on box:** notes/free_hour files. Verified present: `notes/free_hour/`: cs_inputs_check.py, figS6_robustness.py, parker_p-23.png
- **Open / unexplained:** Whether S6 bars are statistical or total.
- **Related:** E016; same thread: E002, E015, E016, E017, E018, E063; cited by: E016

### E020 | 2026-11-01 | T08, T01, T02
- **Subject:** T08 genetic-code error minimisation reproduced
- **Key findings (final):** Standard code beats random block-preserving codes: PR ~1e-4 unweighted / ~3e-6 weighted (≈1 in 330,000 under FH98 model); KD ~1e-2 / ~1e-4. p spans 3e-6-8e-3 across cost functions; code ~50-80% of way random->best found. Headline depends on which property chosen.
- **Structures:** SPEC
- **Methods / data on box:** Own simulation (null: block permutations; cost = single-base error).
- **Open / unexplained:** FH98 weights; true optimum.
- **Related:** E021-E028,E039,E040; same thread: E021, E022, E023, E024, E025, E026, E027, E028, E039, E040; cited by: E021, E160 (added E160), E164 (added E164)

### E021 | 2026-11-01 | T08, T01, T02
- **Subject:** T08 non-selective 'grow by similarity' codes
- **Key findings (final):** Random founders: 0-2% reach SGC-level on FH-weighted PR (0/6000 without column structure); column-wise up to 1.6% (FH-w) / 3.4% (unw), only with hydrophobicity-like similarity.
- **Structures:** SPEC
- **Methods / data on box:** notes/free_hour_2 growth scripts. Verified present: `notes/free_hour_2/`: massey2015.txt
- **Open / unexplained:** Codon-level (non block-preserving) growth.
- **Related:** E020,E022; same thread: E020, E022, E023, E024, E025, E026, E027, E028, E039, E040; cited by: E020, E022

### E022 | 2026-11-01 | T08
- **Subject:** T08 Massey-size fractions
- **Key findings (final):** Massey-size (18-25%+) reproduced only with SGC-placed founders: 29% (KD-sim, FH-w PR), 6.2% PR-sim; shuffling founders across columns 28%->2%.
- **Structures:** SPEC
- **Methods / data on box:** free_hour_2 scripts.
- **Open / unexplained:** Independent support for founder-column map (E023).
- **Related:** E021,E023; same thread: E020, E021, E023, E024, E025, E026, E027, E028, E039, E040; cited by: E021, E023

### E023 | 2026-11-01 | T08
- **Subject:** T08 GNC founder mapping
- **Key findings (final):** Proponent's own account: mapping read off modern code, 'accidentally' frozen. Of 8 allowed variants, 4 with Val/Asp in U/A columns give 3-34% SGC-level, other 4 ≈0; D-G-V-A 33.5% vs SGC mapping 5.4% (PR-sim).
- **Structures:** SPEC
- **Methods / data on box:** gc_grow3f.py. Verified present: `notes/free_hour_2/`: gc_grow3f.py, ikehara2023.txt
- **Open / unexplained:** Aptamer evidence (E028).
- **Related:** E022,E025; same thread: E020, E021, E022, E024, E025, E026, E027, E028, E039, E040; cited by: E022, E024, E025

### E024 | 2026-11-01 | T08
- **Subject:** T08 all 24 founder placements
- **Key findings (final):** Strict metric: only 3-6 of 24 give ≥3% SGC-level codes; SGC placement ranks 1st (KD-sim) but 5th (PR-sim).
- **Structures:** SPEC
- **Methods / data on box:** gc_grow3g.py. Verified present: `notes/free_hour_2/`: gc_grow3g.py
- **Open / unexplained:** Codon-level model.
- **Related:** E023,E025; same thread: E020, E021, E022, E023, E025, E026, E027, E028, E039, E040

### E025 | 2026-11-01 | T08
- **Subject:** T08 predictor of SGC-level outcome with random founders
- **Key findings (final):** Most polar founder landing in 2nd-position-A column: 4.8% vs 0.65% (PR-sim), 1.6% vs 0.07% (KD-sim) (7.5×, 24×); hydrophobic-in-U 2-3×; best random-founder config ≤7%. Refines E023 (not general mechanism).
- **Structures:** SPEC
- **Methods / data on box:** gc_grow3h.py, pool_3h.py. Verified present: `notes/free_hour_2/`: gc_grow3h.py, pool_3h.py
- **Open / unexplained:** Anticodon stereochemistry link to 2nd-position-A polar.
- **Related:** E023,E026; same thread: E020, E021, E022, E023, E024, E026, E027, E028, E039, E040; cited by: E023, E024, E026

### E026 | 2026-11-01 | T08
- **Subject:** T08 where SGC robustness sits (PR)
- **Key findings (final):** PR robustness spread over 18/20 blocks; Asp and Tyr only worse-than-chance blocks; D-Y pair = 6.6% of weighted MS. Holds under PR only (E027).
- **Structures:** SPEC
- **Methods / data on box:** gc_block.py. Verified present: `notes/free_hour_2/drafts/`: journal_backup_before_fix.md; `notes/free_hour_2/`: gc_block.py
- **Open / unexplained:** none recorded
- **Related:** E025,E027; same thread: E020, E021, E022, E023, E024, E025, E027, E028, E039, E040; cited by: E025, E027

### E027 | 2026-11-01 | T08
- **Subject:** T08 same under KD
- **Key findings (final):** Still 18/20 blocks (removing any block changes weighted z ≤0.7); worse-than-chance blocks R, C instead of D, Y. Costliest pair is a first-position U<->C or U<->G change between pyrimidine-ending codons.
- **Structures:** SPEC
- **Methods / data on box:** gc_block_kd.py. Verified present: `notes/free_hour_2/`: gc_block_kd.py
- **Open / unexplained:** none recorded
- **Related:** E026; same thread: E020, E021, E022, E023, E024, E025, E026, E028, E039, E040; cited by: E026

### E028 | 2026-11-01 | T08, T01, T02
- **Subject:** T08 aptamer-linked amino acids (R, I, H, F, W, Y)
- **Key findings (final):** Sit in ordinary blocks; fixing them leaves SGC significance intact (consistent with Caporaso 2005); statistically independent at block level under PR and KD. Yarus P~1e-45 not re-run.
- **Structures:** NULL
- **Methods / data on box:** stereo_em.py (notes/cycle3). Verified present: `notes/cycle3/`: stereo_em.py; `notes/free_hour_2/`: koonin2017.txt
- **Open / unexplained:** Yarus G-tests under non-independent selections.
- **Related:** E039,E040; same thread: E020, E021, E022, E023, E024, E025, E026, E027, E039, E040; cited by: E020, E039

### E029 | 2026-11-01 | T06, T08, T02, T01
- **Subject:** T06 Kleiber exponent on 638-species mammal BMR compilation
- **Key findings (final):** Exponent ranges 0.65-0.83 with analysis choices vs naive SE 0.007; OLS 0.709 (Kolokotrones 0.718), b2 0.034 (0.032); RMA +0.020; binned 0.713-0.729; slope below 10 kg 0.675 vs above 0.841. Tb correction lowers slope 0.008-0.012 -- OLS-specific (E032).
- **Structures:** SPEC WINDOW SCALE
- **Methods / data on box:** notes/session_kleiber/fit1.py, predictions.md. Verified present: `notes/session_kleiber/`: fit1.py, kolokotrones2010.pdf, predictions.md
- **Open / unexplained:** PGLS (done E032).
- **Related:** E030-E038; same thread: E030, E031, E032, E033, E034, E035, E036, E037, E038, E041, E042; cited by: E030, E031, E180

### E030 | 2026-11-01 | T06
- **Subject:** T06 curvature and composition
- **Key findings (final):** b2 0.034->0.019-0.023 under order/family intercepts (t 2-3.7); positive within Rodentia (n=286); linear slope 0.693-0.711 under taxonomic controls, honest SE 0.022 vs naive 0.0067 (2/3 is 1.2 SE, 3/4 2.6 SE away); out-of-sample 0.705/0.683 vs 0.642±0.040 (n=31).
- **Structures:** SPEC HETERO
- **Methods / data on box:** fit4.py. Verified present: `notes/session_kleiber/`: fit4.py
- **Open / unexplained:** none recorded
- **Related:** E029,E031; same thread: E029, E031, E032, E033, E034, E035, E036, E037, E038, E041, E042; cited by: E029

### E031 | 2026-11-01 | T06
- **Subject:** T06 Kolokotrones PGLS and order heterogeneity
- **Key findings (final):** Their PGLS b2 0.032->0.0126±0.0050 (p 0.012), 40-60% shrink; local exponents 0.69-0.77 vs 0.59-0.83. Order-slope heterogeneity 'p≈1e-3-1e-4' holds only for OLS (corrected E033-E035).
- **Structures:** SPEC HETERO
- **Methods / data on box:** fit8.py. Verified present: `notes/session_kleiber/`: fit8.py
- **Open / unexplained:** none recorded
- **Related:** E029,E033; same thread: E029, E030, E032, E033, E034, E035, E036, E037, E038, E041, E042; cited by: E030, E032

### E032 | 2026-11-01 | T06
- **Subject:** T06 own PGLS (PHYLACINE, 552 spp, λ≈0.85)
- **Key findings (final):** b2 0.017±0.006 (t≈2.9) vs Kolokotrones 0.0126±0.0050; with Tb 0.0224±0.0065 vs 0.0218±0.0058; linear PGLS exponent 0.713±0.010 (2/3 4.5 SE below, 3/4 3.6 SE above); Tb effect 0.952->0.487 eV (theirs 0.545).
- **Structures:** SPEC
- **Methods / data on box:** pgls.py. Verified present: `notes/session_kleiber/`: pgls.py
- **Open / unexplained:** Imputed placements (E033).
- **Related:** E031; same thread: E029, E030, E031, E033, E034, E035, E036, E037, E038, E041, E042

### E033 | 2026-11-01 | T06
- **Subject:** T06 name resolution, imputed placements, within-order PGLS
- **Key findings (final):** b2 ≈0.018 robust (names), 0.015-0.016 (drop imputed). 'Heterogeneity vanishes' (Q 8.4/7 df, p 0.30) OVERSTATED -- true only with per-order λ,σ² (E034/E035).
- **Structures:** SPEC HETERO
- **Methods / data on box:** pgls4.py. Verified present: `notes/session_kleiber/`: pgls4.py
- **Open / unexplained:** none recorded
- **Related:** E034; same thread: E029, E030, E031, E032, E034, E035, E036, E037, E038, E041, E042; cited by: E031, E034, E146 (added E146), E157 (added E157)

### E034 | 2026-11-01 | T06
- **Subject:** T06 joint PGLS test
- **Key findings (final):** Shared λ: heterogeneity reduced ~3.5× in LR but p≈0.005; Eulipotyphla slope 0.47 (OLS)/0.58/0.67; b2 0.0181-0.0187±0.0058. Partly reversed by E035.
- **Structures:** SPEC HETERO
- **Methods / data on box:** (none stored).
- **Open / unexplained:** none recorded
- **Related:** E033,E035; same thread: E029, E030, E031, E032, E033, E035, E036, E037, E038, E041, E042; cited by: E033, E035, E146 (added E146)

### E035 | 2026-11-01 | T06
- **Subject:** T06 order-specific λ,σ²
- **Key findings (final):** ΔAIC≈-44 in favour; heterogeneity NOT DETECTED (p 0.23-0.37), common exponent 0.72-0.73. Low power; 'not detected' ≠ homogeneous (E036 retitle).
- **Structures:** SPEC HETERO
- **Methods / data on box:** (none stored).
- **Open / unexplained:** Other variance models (OU).
- **Related:** E034,E038; same thread: E029, E030, E031, E032, E033, E034, E036, E037, E038, E041, E042; cited by: E034, E036, E038, E146 (added E146)

### E036 | 2026-11-01 | T06
- **Subject:** T06 Eulipotyphla audit
- **Key findings (final):** Shallow slope = subfamily level split Soricinae +0.11 vs Crocidurinae -0.13 log10 BMR (≈2.3 °C Tb difference); no bad records.
- **Structures:** HETERO
- **Methods / data on box:** (none).
- **Open / unexplained:** BAS source refs.
- **Related:** E035,E037; same thread: E029, E030, E031, E032, E033, E034, E035, E037, E038, E041, E042; cited by: E037

### E037 | 2026-11-01 | T06
- **Subject:** T06 Carnivora steep slope
- **Key findings (final):** 0.77-0.79 (0.788±~0.035, 1.8 SE above common 0.725): survives family intercepts/PGLS; suggestive, not significant.
- **Structures:** HETERO
- **Methods / data on box:** (none).
- **Open / unexplained:** none recorded
- **Related:** E036; same thread: E029, E030, E031, E032, E033, E034, E035, E036, E038, E041, E042; cited by: E036

### E038 | 2026-11-01 | T06
- **Subject:** T06 stability over 20 trees
- **Key findings (final):** Heterogeneity not detected (p 0.16-0.51); common within-order exponent 0.725 (95% CI ≈0.70-0.75), tree-to-tree ±0.0035; excludes 2/3, borderline 3/4.
- **Structures:** HETERO SPEC
- **Methods / data on box:** (none).
- **Open / unexplained:** none recorded
- **Related:** E035; same thread: E029, E030, E031, E032, E033, E034, E035, E036, E037, E041, E042; cited by: E029, E035, E146 (added E146)

### E039 | 2026-11-01 | T08, T01, T02, T06
- **Subject:** T08 aptamer codons vs reassignment in NCBI variant codes
- **Key findings (final):** 2/10 implicated vs 6/14 other codons reassigned (exact P 0.23-0.95): null, low power; premise weak (reassignment follows tRNA decoding pairs).
- **Structures:** NULL
- **Methods / data on box:** data/gc.prt, notes/cycle4/h89_variant_codes.py. Verified present: `notes/cycle4/`: gc.prt, h89_variant_codes.py
- **Open / unexplained:** Yarus sequence lineage robustness.
- **Related:** E028,E040; same thread: E020, E021, E022, E023, E024, E025, E026, E027, E028, E040; cited by: E020, E028, E040

### E040 | 2026-11-01 | T08, T01, T02, T06
- **Subject:** T08 Yarus 2009 Table 1 read directly
- **Key findings (final):** Implicated 10-codon set confirmed exactly; H8.9 null under 6 set definitions (P 0.06-0.97); within amino acids 2 observed vs 1.67 expected; Phe Corr P 2.2e-4.
- **Structures:** NULL SPEC
- **Methods / data on box:** (none stored).
- **Open / unexplained:** none recorded
- **Related:** E039; same thread: E020, E021, E022, E023, E024, E025, E026, E027, E028, E039; cited by: E020, E028, E039

### E041 | 2026-11-01 | T06, T01, T02
- **Subject:** T06 small mammal orders (OLS)
- **Key findings (final):** 12 small orders (3≤n<15, 88 spp): difference vs big orders -0.027±0.035; uninformative.
- **Structures:** NULL HETERO
- **Methods / data on box:** bas_mammals_used.csv; session_yarus/t06_small_orders.py. Verified present: `notes/session_kleiber/`: bas_mammals_used.csv; `notes/session_yarus/`: t06_small_orders.py
- **Open / unexplained:** none recorded
- **Related:** E042; same thread: E029, E030, E031, E032, E033, E034, E035, E036, E037, E038, E042; cited by: E042, E146 (added E146)

### E042 | 2026-11-01 | T06
- **Subject:** T06 small orders under shared-λ PGLS
- **Key findings (final):** Difference -0.065±0.036 (p≈0.07-0.08, 3 trees); driven by Afrosoricida (-0.012 without); heterogeneity among small p≈0.25. FINAL: not significant; point estimate ~0.66 vs 0.72.
- **Structures:** HETERO SPEC
- **Methods / data on box:** pgls6.py, pgls_small.py. Verified present: `notes/session_kleiber/`: pgls6.py; `notes/session_yarus/`: pgls_small.py
- **Open / unexplained:** Afrosoricida measurement conditions (H6.10).
- **Related:** E041; same thread: E029, E030, E031, E032, E033, E034, E035, E036, E037, E038, E041; cited by: E041, E146 (added E146)

### E043 | 2026-11-02 | T10, T01, T02, T06, T08
- **Subject:** T10 prime gaps up to 1e9: Cramér vs Hardy-Littlewood
- **Key findings (final):** Full HL inclusion-exclusion predicts every consecutive-gap count 2-212 to residual spread 0.8-1.0×√N (Poisson-like) in 5 decades; Brent 1974 Table 2 39/40 exact; OEIS records ≤1e9 30/30; one-term ORW 9-19% low at g≤40 (obs/pred 1.10-1.23), 2-10× high at g≥120; CSG max ratio 0.9206.
- **Structures:** SCALE
- **Methods / data on box:** tos_full.py (HL integrals); notes under notes/cycle*? see paths.
- **Open / unexplained:** Beyond 1e9 (E058); phase-transition preprint arXiv 2605.23014.
- **Related:** E058; same thread: E058; cited by: E058, E124 (added E124), E129 (added E129), E162 (added E162), E179, E180

### E044 | 2026-11-05 | T05, T10, T06, T08
- **Subject:** T05 Benford: which datasets conform
- **Key findings (final):** USGS energies 2020-24 M≥4.5 MAD 0.089 (continuous GR α=5/3 still 0.032); country pops N=217 compatible (χ² p 0.47); CODATA 2022 N=355 MAD 0.017 (χ² p 0.11); log-uniform/wide products pass, linear-uniform/narrow fail.
- **Structures:** POWER SPEC SELECT
- **Methods / data on box:** notes/cycle6/benford_test.py. Verified present: `notes/cycle6/`: benford_test.py, predictions.md
- **Open / unexplained:** Cities, rivers not fetched.
- **Related:** E045,E053,E062,E112; same thread: E045, E053, E062; cited by: E045, E112, E140 (added E140)

### E045 | 2026-11-06 | T05
- **Subject:** T05 MAD(α) and CODATA rescale
- **Key findings (final):** MAD minimised at α=1 (exactly 0), grows with |α-1|; integer SI rescale leaves CODATA MAD 0.017216 (355/355 digits unchanged); continuous 10^U rescale MAD mean ≈0.0125; stacked non-decade factors 0.005187; bootstrap tail prob ≈0.10 (soft fail).
- **Structures:** POWER SCALE
- **Methods / data on box:** h51_mad_alpha.py, h53_codata_rescale.py. Verified present: `notes/cycle7/`: h51_mad_alpha.py, h53_codata_rescale.py
- **Open / unexplained:** none recorded
- **Related:** E044,E053; same thread: E044, E053, E062; cited by: E044, E053

### E046 | 2026-11-06 | T04, T05, T06, T08, T10
- **Subject:** T04 Collatz total stopping times vs random-walk heuristic
- **Key findings (final):** n<1e7: σ_T/ln n within ~0.3-1.3% of Lagarias 6.95212; σ_C 10.428 (~1.5% deficit); maxima (837799,524),(8400511,685) match published; mod-8 residue bias; frac(σ_T≥avg heuristic)≈0.46; σ_C/σ_T≈1.497. 1-1.5% is an offset, not a rate gap (E051).
- **Structures:** PERIOD SCALE
- **Methods / data on box:** notes/cycle8/collatz_stopping.py. Verified present: `notes/cycle8/`: collatz_stopping.py, lagarias_overview.pdf
- **Open / unexplained:** none recorded
- **Related:** E051,E060,E061; same thread: E051, E060, E061; cited by: E051, E162 (added E162), E163 (added E163), E178, E182

### E047 | 2026-11-06 | T09, T04
- **Subject:** T09 Landauer bound confirmation
- **Key findings (final):** Landauer energy at 300 K 2.870979 zJ = 0.693147 kT; Jun 2014 0.71±0.03 kT (control 0.05±0.03); Hong 2016 nanomagnets ~1.5σ (best) to ~2.3σ (5-trial mean) above bound.
- **Structures:** SCALE
- **Methods / data on box:** landauer_bound.py. Verified present: `notes/cycle9/`: hong2014.pdf, landauer_bound.py, norton_nogo.pdf, norton_waiting.pdf
- **Open / unexplained:** Norton no-go vs Jun parameters; quantum margins.
- **Related:** E056,E057; same thread: E056, E057

### E048 | 2026-11-07 | T11, T09
- **Subject:** T11 subcritical branching mimics criticality
- **Key findings (final):** σ=0.95 Poisson GW: log-log OLS slopes -1.51 (s≤50), -1.49 (s≤20), -1.52 (s≤60) vs Beggs -1.50±0.008; Clauset KS rejects pure PL at σ=0.95 (p=0.00), passes σ=1.00 (p=0.98, α̂≈1.49); Beggs σ̂=1.04±0.19 includes 0.95.
- **Structures:** POWER MIMIC WINDOW
- **Methods / data on box:** branching_avalanches.py, truncated_array.py. Verified present: `notes/cycle10/`: branching_avalanches.py, truncated_array.py
- **Open / unexplained:** Beggs raw histograms.
- **Related:** E054,E055; same thread: E054, E055; cited by: E054

### E049 | 2026-11-07 | T03
- **Subject:** T03 SH0ES vs CCHP: calibrator subset effect
- **Key findings (final):** CCHP 11-SN subset lowers H0 by ~1.1 km/s/Mpc (17th percentile of random subsets; Riess 2024 Table 4 implies -1.3, 72.54->71.2); M_B-distance slope |≤0.023| (Freedman 0.082 not reproduced). Subset null later matched on distance (E070: P 0.27-0.37; 'ivw 73.37' was a weighting artefact).
- **Structures:** SELECT SPEC
- **Methods / data on box:** notes/cycle11/subset_h0.py. Verified present: `notes/cycle11/`: subset_h0.py
- **Open / unexplained:** none recorded
- **Related:** E070; same thread: E070; cited by: E070

### E050 | 2026-11-07 | T12, T03
- **Subject:** T12 Earth-size HZ planets in the confirmed catalog
- **Key findings (final):** 16 conservative (24 optimistic) 0.5-1.5 R⊕ HZ planets, 14/16 Teff<4000 K, 9 RV 7 transit; Bryson 2021 η⊕ 0.37(+0.48,-0.21)-0.60 cons., 0.58-0.88 opt.; literature spans >order of magnitude. 16 later corrected (E059): excluded TRAPPIST-1 e/f/g by 2600 K floor -> ~16 (13-19).
- **Structures:** SELECT SPEC
- **Methods / data on box:** notes/cycle12/hz_catalog.py, catalog_rade.csv, hz_counts.json. Verified present: `notes/cycle12/`: catalog_rade.csv, hz_catalog.py, hz_counts.json
- **Open / unexplained:** none recorded
- **Related:** E059,E064; same thread: E059, E064; cited by: E059, E064

### E051 | 2026-11-08 | T04
- **Subject:** T04 Collatz offset vs slope
- **Key findings (final):** σ_T(n) = 6.952 ln n - 1.39 (±≈0.02) for 1e4-1e18, leading coefficient agrees with 6.95212 to 0.02%; variance slope 101.1 vs BRW 101.9; departure sits below ~1e6. Excess decade scatter later shown real (E060).
- **Structures:** SCALE PERIOD
- **Methods / data on box:** notes/cycle13/collatz_big.c. Verified present: `notes/cycle13/`: collatz_big.c
- **Open / unexplained:** none recorded
- **Related:** E046,E060; same thread: E046, E060, E061; cited by: E046, E060

### E052 | 2026-11-08 | T07, T04
- **Subject:** T07 Cogitate IIT vs GNWT scorecard
- **Key findings (final):** Both theories 'substantially challenged'; 256 collected, 25 duration-tracking posterior electrodes, 0/655 PFC electrodes onset+offset, 12 vs 472 V1/V2 vs PFC electrodes for connectivity; φ itself not computed.
- **Structures:** NULL
- **Methods / data on box:** notes/cycle14: scorecard.md, PDFs. Verified present: `notes/cycle14/`: biorxiv_v2.pdf, edfig7.jpg, letter_fleming.pdf, plos_protocol.pdf, scorecard.md
- **Open / unexplained:** ROI audit (E071).
- **Related:** E071; same thread: E071; cited by: E071

### E053 | 2026-11-08 | T05
- **Subject:** T05 power-law Benford span
- **Key findings (final):** Truncated power-law Benford MAD does NOT vanish with decade span; depends on window start (E045's MAD_th specific to start 10^11.55).
- **Structures:** WINDOW POWER
- **Methods / data on box:** h55.py, h55b.py. Verified present: `notes/cycle15/`: h55.py, h55b.py; `notes/cycle7/`: h51_mad_alpha.py
- **Open / unexplained:** none recorded
- **Related:** E045,E062; same thread: E044, E045, E062; cited by: E044, E045, E062, E140 (added E140)

### E054 | 2026-11-09 | T11
- **Subject:** T11 lifetime exponent and crackling relation
- **Key findings (final):** Critical GW on short windows: τ_t≈1.5-1.66, γ≈1.5-1.7 (not 2,2); crackling fails by ~0.4-0.5; σ=0.95 vs 0.90 indistinguishable; separation needs windows beyond ~1/(1-σ) generations.
- **Structures:** POWER MIMIC WINDOW
- **Methods / data on box:** crackling.py, exact_lifetime.py. Verified present: `notes/cycle16/`: asymptote_check.py, crackling.py, exact_lifetime.py
- **Open / unexplained:** none recorded
- **Related:** E048,E055; same thread: E048, E055; cited by: E048, E055

### E055 | 2026-11-09 | T11
- **Subject:** T11 frame binning
- **Key findings (final):** Binning k generations/frame steepens lifetime slope -1.5 (k=1) -> -2 (k=2) -> -2.3...-5 (k=4-8) for critical and subcritical; crackling mismatch ≤0.07 at k=2 for σ 0.95-0.99.
- **Structures:** POWER MIMIC SPEC
- **Methods / data on box:** isolated_binning.py. Verified present: `notes/cycle17/`: isolated_binning.py
- **Open / unexplained:** Continuous-time delays.
- **Related:** E054; same thread: E048, E054; cited by: E048, E054

### E056 | 2026-11-09 | T09, T11
- **Subject:** T09 Jun 2014 vs finite-time optimum
- **Key findings (final):** Proesmans '3.11× optimum' = conversion of Jun's a=1.39; idealised sim of Jun's protocol a≈1.75-1.99 (25-43% above measured), control 1.49 vs 1.48 measured; with update/delay erasure 1.60-1.66 but control 1.27-1.29. See E057 correction.
- **Structures:** SPEC
- **Methods / data on box:** notes/cycle18/bounds.py. Verified present: `notes/cycle18/`: bounds.py
- **Open / unexplained:** none recorded
- **Related:** E057; same thread: E047, E057; cited by: E047, E057

### E057 | 2026-11-10 | T09
- **Subject:** T09 deterministic Fokker-Planck check
- **Key findings (final):** Modelled a≈2.0-2.15 (τ 2-16), control 1.49-1.54, two methods agree within 1-2%; tilt stage 1.08 of 2.07; barrier lowering ≈0.74; no tilt amplitude brings a below ≈1.44-1.49; τ(⟨W⟩-ln2) levels at 2.044±0.06 (τ=16). Corrects E056 range.
- **Structures:** SCALE
- **Methods / data on box:** notes/cycle19/fp_jun.py. Verified present: `notes/cycle18/`: j.txt; `notes/cycle19/`: fp_jun.py
- **Open / unexplained:** Jun Fig. 4 digitisation; tilt calibration.
- **Related:** E056; same thread: E047, E056; cited by: E047, E056

### E058 | 2026-11-10 | T10
- **Subject:** T10 HL at 1e12, 1e15, 4e18
- **Key findings (final):** Full HL predicts all 106 even gaps ≤212 within residual sd 0.95-0.96 √obs at 1e12 and 1e15 (own sieves) and 0.94 using TOS counts to 4e18 (|z|<2.5); 9/10 cross-range correlations p>0.1 (one p=0.007 not surviving 10 tests).
- **Structures:** SCALE
- **Methods / data on box:** notes/cycle20/wsieve.c. Verified present: `notes/cycle20/`: wsieve.c
- **Open / unexplained:** Spot-check near 1e18.
- **Related:** E043; same thread: E043; cited by: E043, E124 (added E124), E129 (added E129), E162 (added E162), E180, E182

### E059 | 2026-11-10 | T12
- **Subject:** T12 Kopparapu coefficients and error-bar MC
- **Key findings (final):** Count 13-19 (5-95%), means 14-18; 4800-6300 K window ~1 (0-2); E050's 16 silently excluded TRAPPIST-1 e,f,g (Teff 2566 K, 34 K below floor; extrapolation gives 19); RV radii as lower bounds -> ~14.
- **Structures:** SELECT SPEC
- **Methods / data on box:** hz_catalog.py (note: .venv no longer exists). Verified present: `notes/cycle12/`: hz_catalog.py
- **Open / unexplained:** Polynomial validity below 2600 K.
- **Related:** E050,E064; same thread: E050, E064; cited by: E050, E064

### E060 | 2026-11-11 | T04
- **Subject:** T04 excess scatter is structure
- **Key findings (final):** Mean dev σ_T-K ln n oscillates with frac(log2 n): 'dominant harmonic 12, amplitude 3.0->0.46->0.06 steps' (retracted in E061: only harmonics <40 searched); small drift -0.0013±0.0003 per ln n (≈3σ) for 1e6-1e18; C≈-1.41.
- **Structures:** PERIOD SCALE
- **Methods / data on box:** notes/cycle22/h45.c. Verified present: `notes/cycle22/`: h45.c
- **Open / unexplained:** none recorded
- **Related:** E061,E051; same thread: E046, E051, E061; cited by: E046, E051, E061

### E061 | 2026-11-11 | T04
- **Subject:** T04 harmonic 53
- **Key findings (final):** From 2^30-2^62 profile dominated by harmonic 53 (amplitude 1.63->1.39 steps, peak-to-peak ~9 at 2^60); dominant harmonic moves 12 -> (94/82) -> 53 along convergents of log2 3; carried by odd-step count; c-law mean 0.153 sd 0.053; narrow-landing walk reproduces pattern but not amplitude (real/predicted median ×3.3).
- **Structures:** PERIOD SCALE
- **Methods / data on box:** notes/cycle23/h47.c, cycle22/analyze_fine.py. Verified present: `notes/cycle22/`: analyze_fine.py; `notes/cycle23/`: h47.c
- **Open / unexplained:** Amplitude law; harmonic 306.
- **Related:** E060; same thread: E046, E051, E060; cited by: E046, E060, E158 (added E158), E159 (added E159), E162 (added E162)

### E062 | 2026-11-11 | T05
- **Subject:** T05 lognormal Benford rate
- **Key findings (final):** MAD ≈ C(μ)exp(-2π²s²) (s=log10 sd; C 0.109-0.141); Berger-Hill 1/3 bound ratio 0.955 at μ=0 but up to 6/π ≈1.91× when scaled.
- **Structures:** SCALE POWER
- **Methods / data on box:** h56.py, bh.txt. Verified present: `notes/cycle24/`: bh.txt, h56.json, h56.out, h56.py; `tools/`: README.md
- **Open / unexplained:** none recorded
- **Related:** E053; same thread: E044, E045, E053; cited by: E044, E053, E158 (added E158), E159 (added E159)

### E063 | 2026-11-12 | T02
- **Subject:** T02 intensity-noise model
- **Key findings (final):** No new α. Intensity-only model gets survival-weighting term ≈ -6e-11 (β=0.05) matching Morel's 7.8e-11 scale (-6e-11 to -37e-11 for β 0.05-0.3) but overstates uniform k shift by ≈+6e-10 if noise structure entered the Gouy MC.
- **Structures:** SYSCORR
- **Methods / data on box:** notes/cycle25/speckle_recoil.py. Verified present: `notes/cycle25/`: speckle_recoil.out, speckle_recoil.py; `notes/free_hour/`: morel.txt
- **Open / unexplained:** Whether 2%/50 µm noise in Gouy MC (H2.6).
- **Related:** E016,E018; same thread: E002, E015, E016, E017, E018, E019; cited by: E002, E016, E017, E018

### E064 | 2026-11-12 | T12
- **Subject:** T12 measured-radius count
- **Key findings (final):** Measured-radius conservative-HZ count 7 (5-10) of E059's 15.7; ~8.5 RV with inferred radii; 112 skipped small planets hide no HZ members among 91 recoverable.
- **Structures:** SELECT
- **Methods / data on box:** data/hwc_table_all.csv.
- **Open / unexplained:** Archive insolations vs papers.
- **Related:** E050,E059; same thread: E050, E059; cited by: E050, E059

### E065 | 2026-11-12 | T13, T05, T11
- **Subject:** T13 random typing vs English Zipf
- **Key findings (final):** Monkey matches mid-rank slope (-1.11 vs -1.10) only through geometric word lengths; vocabulary off 6-10×, hapax 0.92 vs 0.39-0.44; with real lengths slope -0.82...-0.95.
- **Structures:** POWER MIMIC
- **Methods / data on box:** notes/cycle27: seeds.py, zipf.py, zipf2.py. Verified present: `notes/cycle27/`: seeds.py, zipf.py, zipf2.py
- **Open / unexplained:** Formal goodness of fit.
- **Related:** E066-E069,E112; same thread: E066, E067, E068, E069; cited by: E066, E112, E157 (added E157), E159 (added E159), E163 (added E163), E164 (added E164), E178, E179

### E066 | 2026-11-13 | T13
- **Subject:** T13 Simon model
- **Key findings (final):** Constant-rate Simon: hapax 0.52 (vs 0.39-0.44), linear Heaps (V at N/64 5-8× too small), top word 34-51% of tokens; schedule-matched fails on hapax, slope, head.
- **Structures:** POWER MIMIC
- **Methods / data on box:** simon.py, robust.py. Verified present: `notes/cycle28/`: robust.py, simon.py
- **Open / unexplained:** none recorded
- **Related:** E065,E067; same thread: E065, E067, E068, E069; cited by: E065, E067

### E067 | 2026-11-13 | T13
- **Subject:** T13 stopwords and two-component models
- **Key findings (final):** Stopword removal flattens s(10-1000) from -1.0...-1.13 to -0.62...-0.82; Simon on content words -0.49...-0.63; splices -0.90...-1.00 but hapax 0.32-0.38; ZM2005's mechanism ≈ already tested (corrects E066).
- **Structures:** POWER MIMIC SPEC
- **Methods / data on box:** data/gh-pages/.../stopwords.zip, pg766.txt, zm.pdf. Verified present: `notes/cycle29/`: pg766.txt, zm.pdf
- **Open / unexplained:** none recorded
- **Related:** E066,E068; same thread: E065, E066, E068, E069; cited by: E066, E068

### E068 | 2026-11-13 | T13
- **Subject:** T13 intrinsic-rate (order-free) model
- **Key findings (final):** Shuffled text reproduces early-born hapax rate (first-quartile P(hapax) 0.17-0.22 vs real 0.18-0.26 vs Simon 0.09-0.11); i.i.d. lexicon slope -1.12...-1.15, V off -13% to +76%; no order-free/Simon model bursty (gap CV>1.5: 0.00-0.01 vs real 0.10-0.20). Narrows E067's interpretation.
- **Structures:** POWER CLUSTER MIMIC
- **Methods / data on box:** notes/cycle30/lexicon.py.
- **Open / unexplained:** Lexicon corpus size dependence.
- **Related:** E067,E069; same thread: E065, E066, E067, E069; cited by: E067, E069

### E069 | 2026-11-14 | T13
- **Subject:** T13 local-cache burstiness
- **Key findings (final):** Cache q≈0.2 gives median gap-CV 1.14-1.16 vs real 1.06-1.15 and leaves slope unchanged, but cannot give real spread (p90 short by 0.2-0.8) and overshoots late-born hapax drop by ~0.1-0.2. Corrects E068's 'cache changes counts'.
- **Structures:** CLUSTER POWER
- **Methods / data on box:** notes/cycle30/lexicon.py. Verified present: `notes/cycle30/`: lexicon.py
- **Open / unexplained:** Heterogeneous per-word cache.
- **Related:** E068,E095; same thread: E065, E066, E067, E068; cited by: E065, E068, E126 (added E126), E127 (added E127), E160 (added E160)

### E070 | 2026-11-14 | T03
- **Subject:** T03 CCHP subset matched on host distance
- **Key findings (final):** Subset ordinary given distance (P 0.27-0.37); near-far M_B slope 0.017±0.018 (p 0.47); E049's 'ivw 73.37' artefact (full-sample ivw 72.96); '16.9%' unmatched null -> 27-37%.
- **Structures:** SELECT NULL
- **Methods / data on box:** (script not stored).
- **Open / unexplained:** Full covariance fit; DESI H0.
- **Related:** E049; same thread: E049; cited by: E049

### E071 | 2026-11-14 | T07
- **Subject:** T07 Cogitate ROI audit
- **Key findings (final):** Main-test IIT ROIs = 15 occipito-temporal-parietal Destrieux parcels, no PFC; identical in prereg v4 (Dec 2022) and publication; 'IIT extended' tier (13 parcels incl. orbital gyri, IFS, precentral) real but confined to pNCC and #1b; G_front_sup in published PFC list but untagged in v4. Partly resolves E052's H7.4.
- **Structures:** NULL
- **Methods / data on box:** notes/cycle33/roi_compare.py. Verified present: `notes/cycle33/`: roi_compare.py
- **Open / unexplained:** Precuneus/PCC; Exp 2.
- **Related:** E052; same thread: E052; cited by: E052

### E072 | 2026-11-15 | T14, T11, T13
- **Subject:** T14 hot hand reproduced from GVT raw data
- **Key findings (final):** k=3: raw +3.4 pp, null -9.1 pp, corrected +12.5 pp (perm p≈0.003, null sd 4.7 pp); k=2 p 0.04 (0.13 without shooter 109); 5/25 shooters p<0.05 (1.25 expected). 'Carried by ~5 shooters' retracted (E073).
- **Structures:** HETERO WINDOW
- **Methods / data on box:** notes/cycle34/gvt_perm.py. Verified present: `notes/cycle34/`: gvt_perm.py
- **Open / unexplained:** none recorded
- **Related:** E073; same thread: E073; cited by: E073

### E073 | 2026-11-15 | T14
- **Subject:** T14 heterogeneity and regime models
- **Key findings (final):** Per-shooter spread Q=25.4 (perm p≈0.38) -> heterogeneity undetermined, k-dependent (k=2,4 p≈0.05-0.08); proper k=4 +10.4 pp p≈0.075; k2 effect 42% of k3 in data vs 70-90% in regime models (observed ordering in 0-39% regime, 66-70% threshold-feedback datasets).
- **Structures:** HETERO WINDOW
- **Methods / data on box:** simulation (stored with E073 text). Verified present: `notes/cycle35/`: hetero.py, hmm_power.py, rawneg.py
- **Open / unexplained:** Larger panels.
- **Related:** E072; same thread: E072; cited by: E072

### E074 | 2026-11-15 | T15, T05, T06, T11, T13
- **Subject:** T15 Båth's law in USGS catalog
- **Key findings (final):** M≥7 1995-2024 (203,422 events M≥4.5): mean gap 1.26±0.03 (2×rupture-length, 365 d; N=384, sd 0.63-0.67, slope vs M 0.02); 1.12-1.61 across windows (GK 1.34, slope 0.52; 2L/30 d 1.52; GK/30 d 1.61); Mw-only 1.12-1.32; b=1.12±0.01 (11,371 aftershocks≥5.0). Predicted slope: see E075 correction.
- **Structures:** WINDOW SPEC CLUSTER POWER
- **Methods / data on box:** notes/cycle36/bath.py. Verified present: `notes/cycle36/`: bath.py
- **Open / unexplained:** none recorded
- **Related:** E075,E076,E121; same thread: E075, E076; cited by: E075, E121, E126 (added E126), E127 (added E127), E128 (added E128), E134 (added E134), E138 (added E138), E139 (added E139), E159 (added E159), E160 (added E160), E161 (added E161)

### E075 | 2026-11-16 | T15
- **Subject:** T15 GR+productivity prediction vs Båth gap
- **Key findings (final):** Per-sequence GR max prediction matches M7-8 (obs-pred +0.01...+0.07), overshoots at M≥8 (-0.09...-0.19, n=28); day-1 b 0.99 vs 1.18; productivity α 0.92/0.94 (Poisson), 0.863/0.869 (NB, 0.75-0.97); predicted slope 1-α/b ≈0.1-0.3 vs observed 0.02 (corrects E074).
- **Structures:** POWER CLUSTER SELECT
- **Methods / data on box:** notes/cycle37/h152_h153.py. Verified present: `notes/cycle37/`: h152_h153.py
- **Open / unexplained:** M≥8 deficit real (n=28)?
- **Related:** E074,E076; same thread: E074, E076; cited by: E074, E076, E127 (added E127), E128 (added E128), E134 (added E134), E138 (added E138), E139 (added E139), E182

### E076 | 2026-11-16 | T15
- **Subject:** T15 incompleteness and magnitude scale
- **Key findings (final):** Incompleteness explains ≤0.03-0.04 of ≈0.19 M≥8 deficit (day-1 7-9% missing); b by type: mb-only 1.84/1.72/1.69/1.88 vs Mw-only 0.81/0.94; low-M positive residual = untruncated GR null vs truncating selection.
- **Structures:** SELECT SPEC POWER
- **Methods / data on box:** (inline). Verified present: `notes/cycle38/`: h155_mct.py, h156_binb.py, m8_detail.py, magtype_b.py, trunc.py
- **Open / unexplained:** Magnitude-scale relation at M5-6; n>28.
- **Related:** E075,E121; same thread: E074, E075; cited by: E074, E075, E127 (added E127), E128 (added E128), E134 (added E134), E138 (added E138), E139 (added E139)

### E077 | 2026-11-16 | T16, T15
- **Subject:** T16 Waldmeier effect in SILSO v2
- **Key findings (final):** r(T,A) -0.751 cycles 1-25 (p~1e-4), -0.603 cycles 10-25 (p 0.014), -0.567 cycles 12-25; smoothing alone moves -0.540 (13-mo) to -0.782 (Gaussian a=18); rise times 2.92 yr (cycle 3) to 6.83 yr (cycle 5); rise rate vs A r +0.94...+0.99 but null mean +0.80...+0.96.
- **Structures:** WINDOW SPEC PERIOD
- **Methods / data on box:** notes/cycle39/we_table.py. Verified present: `notes/cycle39/`: we_table.py
- **Open / unexplained:** none recorded
- **Related:** E078,E106; same thread: E078, E079; cited by: E078, E106, E178

### E078 | 2026-11-17 | T16
- **Subject:** T16 Waldmeier in sunspot area
- **Key findings (final):** Area peak-based r -0.28 (13-mo, p 0.33; reproduces Kitchatinov 2026) to -0.55 (a=18) vs SN -0.54...-0.78; threshold profile area ≈-0.4 for f 0.3-0.8, so E077's 'flat' prediction H16.2 not supported; cycles 16/21 peak dates differ by -2.0/+2.1 yr.
- **Structures:** SPEC WINDOW
- **Methods / data on box:** notes/cycle40/we_area.py. Verified present: `notes/cycle39/`: SN_m_tot_V2.0.csv; `notes/cycle40/`: we_area.py
- **Open / unexplained:** none recorded
- **Related:** E077,E079; same thread: E077, E079; cited by: E077, E079

### E079 | 2026-11-19 | T16
- **Subject:** T16 hemispheric areas, double humps
- **Key findings (final):** N-S peak offset mean |1.48| yr (≈17.8 months, 12 cycles); |N-S| vs |area-SN peak| r 0.51 (Spearman 0.57); cycles 16,21 double-humped (≥0.88) and indices rank humps oppositely, also within hemispheres. MSFC vs solarcyclescience areas differ in 392 months from 1982.
- **Structures:** PERIOD SPEC
- **Methods / data on box:** notes/cycle41: splice.py, humps.py. Verified present: `notes/cycle41/`: async.py, flip.py, hemi.py, humpresample.py, humps.py, splice.py
- **Open / unexplained:** 1976 splice.
- **Related:** E078; same thread: E077, E078; cited by: E078, E135 (added E135), E160 (added E160)

### E080 | 2026-11-20 | T17
- **Subject:** T17 lunar phase vs US daily births
- **Key findings (final):** 1994-2014, 7,274 days (≈84M births): no signal; first-harmonic amplitude 0.086% (83-84th percentile of 780 placebo periods); effect ≳0.1-0.3% excluded.
- **Structures:** NULL PERIOD
- **Methods / data on box:** notes/cycle42/prep.py. Verified present: `notes/cycle42/`: prep.py
- **Open / unexplained:** Spontaneous-labor data.
- **Related:** E095; cited by: E095, E140 (added E140), E141 (added E141), E144 (added E144), E145 (added E145), E180

### E081 | 2026-11-20 | T18
- **Subject:** T18 Earth's rotation and negative leap second
- **Key findings (final):** 365-day mean LOD: -0.30 ms (min, ending Aug 2022) -> +0.37 ms (ending Oct 2026); UT1-UTC peaked +0.095 s (2025-10-17); Agnew 2024's central projection (negative leap second by 2029) not tracked.
- **Structures:** CHANGE
- **Methods / data on box:** data/html/bulletinc-072.html; notes/cycle43/a1.py. Verified present: `notes/cycle43/`: a1.py
- **Open / unexplained:** Agnew curve digitisation.
- **Related:** E082,E122; same thread: E082, E083, E084, E085; cited by: E122, E160 (added E160)

### E082 | 2026-11-20 | T18
- **Subject:** T18 cause of 2026 LOD rise
- **Key findings (final):** +0.478 ms rise: zonal tide model +0.005 ms; surface fluids 0.179/0.473 ≈38% (mostly winds), residual ≈62% (≈0.29 ms); tide amplitude 0.1495 ms verified.
- **Structures:** CHANGE
- **Methods / data on box:** notes/cycle43/eopc04.txt. Verified present: `notes/cycle43/`: eopc04.txt
- **Open / unexplained:** AAM-product dependence.
- **Related:** E083; same thread: E081, E083, E084, E085; cited by: E081

### E083 | 2026-11-21 | T18
- **Subject:** T18 AAM vs ENSO
- **Key findings (final):** Wind-term AAM vs ONI r≈0.70-0.73, slope ≈0.12 ms/K, ONI leads ~1 month; JAS 2026 anomaly +0.47-0.52 ms, second only to early 1983; ONI-linear explains ≈0.10 of ≈0.23 ms (40-45%).
- **Structures:** none tagged
- **Methods / data on box:** data/indices/*.
- **Open / unexplained:** none recorded
- **Related:** E084; same thread: E081, E082, E084, E085; cited by: E082, E084

### E084 | 2026-11-21 | T18
- **Subject:** T18 convexity and 1997 analogue
- **Key findings (final):** Quadratic +0.009 ms/K² (CI includes 0), hinge at ONI=1 P≈0.02; peak AAM per unit ONI 0.21 (2026) vs 0.26 (1982-83), 0.17 (1997), 0.15 (2015-16); ENSO share of JAS anomaly 31-56% over 12 fits.
- **Structures:** SPEC
- **Methods / data on box:** notes/cycle46/d1_convex.py. Verified present: `notes/cycle46/`: d1_convex.py
- **Open / unexplained:** none recorded
- **Related:** E083,E085; same thread: E081, E082, E083, E085; cited by: E083, E085

### E085 | 2026-11-21 | T18
- **Subject:** T18 El Niño flavour
- **Key findings (final):** 2026 is the most cold-tongue El Niño since 1982 (N_CT +3.23 vs +2.75 in 1997, +2.43 in 1982); after flavour JAS 2026 AAM still +0.22...+0.26 ms (2.3-2.7 residual sd); flavour+SST disagreement account for ≈0.06-0.08 ms.
- **Structures:** SPEC
- **Methods / data on box:** notes/cycle47/e1_flavour.py. Verified present: `notes/cycle47/`: e1_flavour.py, e2_resid.py, nino.txt, nino3m.npz, sstoi.txt, wk.txt
- **Open / unexplained:** Third SST product; second AAM product.
- **Related:** E084; same thread: E081, E082, E083, E084; cited by: E084, E131 (added E131), E132 (added E132), E133 (added E133)

### E086 | 2026-11-22 | T19
- **Subject:** T19 sea-level acceleration (NOAA LSA altimetry 1992-2025)
- **Key findings (final):** Quadratic acceleration 0.078 mm/yr² (0.072 for 1993-2018; 1σ≈0.007-0.013) vs published 0.08; rate ~2 -> ~4.5 mm/yr; >0 for TOPEX drift d in [-1,+2] mm/yr (min 0.056); zero only at d≈-2 mm/yr. E087 corrects comparator (Nerem raw 0.097).
- **Structures:** CHANGE SYSCORR
- **Methods / data on box:** notes/cycle48/fit1.py. Verified present: `notes/cycle48/`: fit1.py
- **Open / unexplained:** NOAA TOPEX handling; post-Feb-2025 data.
- **Related:** E087; same thread: E087; cited by: E087, E173

### E087 | 2026-11-22 | T19
- **Subject:** T19 hinge vs quadratic null
- **Key findings (final):** Hinge/quadratic RSS ratio 0.802; p≈0.005-0.01 against quadratic+realistic noise; preference concentrated in 2010-12 La Niña dip/rebound and TOPEX-A calibration; EOF-ENSO removal -0.033 vs linear ONI -0.003; Nerem raw 0.097/final 0.084 (Pinatubo +0.020).
- **Structures:** CHANGE LONGMEM WINDOW SYSCORR
- **Methods / data on box:** notes/cycle49/hinge_null.py; notes/cycle48/merged.npy. Verified present: `notes/cycle44/`: oni.txt; `notes/cycle48/`: merged.npy; `notes/cycle49/`: hinge_null.py
- **Open / unexplained:** Second altimetry series.
- **Related:** E086,E119,E120; same thread: E086; cited by: E086, E119

### E088 | 2026-11-22 | T20, T19
- **Subject:** T20 Arctic September sea-ice 'pause'
- **Key findings (final):** 2005-2024 trend -0.356 Mkm²/decade (p≈0.08; paper -0.35); 2007-2026 -0.03 (p≈0.84). Pre-specified final-window flat p 0.0013-0.0016 (φ 0.19), any-window 0.027 under linear+AR(1).
- **Structures:** CHANGE WINDOW
- **Methods / data on box:** data/N_09_extent_v4.0.csv. Verified present: `notes/cycle50/`: extra.py, pause_null.py, trends.py
- **Open / unexplained:** 0803 vs 0051 homogeneity.
- **Related:** E089,E090,E122; same thread: E089, E090; cited by: E122

### E089 | 2026-11-23 | T20
- **Subject:** T20 forced-response nulls
- **Key findings (final):** Expected 2007-2026 slope -0.92 to -0.99 Mkm²/decade (vs -0.74 linear); P(final-20-yr slope≥-0.034) 0.0002-0.002; linear-in-time fits best by AIC (-59 vs -56 cumCO2, -54 smoothed GMST, -40 raw GMST). Contrast with England 2025 ≈20% was attributed to noise memory -- corrected in E090 (different event definition).
- **Structures:** CHANGE LONGMEM WINDOW
- **Methods / data on box:** (inline). Verified present: `notes/cycle51/`: area_sens.py, forced_null.py, windows.py
- **Open / unexplained:** none recorded
- **Related:** E090; same thread: E088, E090; cited by: E088, E090

### E090 | 2026-11-23 | T20
- **Subject:** T20 how much low-frequency noise makes the pause unremarkable
- **Key findings (final):** P≈0.2 for flat 2007-2026 window (slope -0.034) needs τ=10-40 yr AR(1) component sd ≈1.0-1.5 Mkm² (≈90% of residual variance); REML-best (τ20, sd 0.53) gives P≈0.05/0.02; England's 2005-2024 definition gives 0.02-0.07 (short-memory), 0.11-0.23 (with multidecadal). Corrects E089 gap attribution.
- **Structures:** LONGMEM WINDOW SPEC CHANGE
- **Methods / data on box:** notes/cycle52/lowfreq.py. Verified present: `notes/cycle52/`: lowfreq.py
- **Open / unexplained:** England SI model spread.
- **Related:** E089,E119,E120,E122; same thread: E088, E089; cited by: E088, E089, E119, E120, E122

### E091 | 2026-11-23 | T21, T20
- **Subject:** T21 steadiness of geomagnetic dipole decay
- **Key findings (final):** IGRF-14 1900-2025: 8.32->7.69 ×10²² A m² (-7.6%; LS -6.3%/century); recent -4.2...-5.5%/century since 2005 (-4.8..-5.2 since 2000/2010); 5-yr rates -2.6 to -9.7%/century; non-dipole power share 3.3%->7.1%; Gubbins g10 slope 2.28±2.72 nT/yr vs Finlay 2.74±42.32 nT/yr; Suttie ≈11.9 nT/yr.
- **Structures:** WINDOW CHANGE
- **Methods / data on box:** notes/cycle53/dipole.py. Verified present: `notes/cycle53/`: dipole.py
- **Open / unexplained:** Pre-1840 slope under error treatments.
- **Related:** E092-E094; same thread: E092, E093, E094; cited by: E092

### E092 | 2026-11-24 | T21
- **Subject:** T21 modern decay vs Holocene field models
- **Key findings (final):** Modern century -6.0% (gufm1 1890-1990) at/beyond fastest in CALS10k.2 (max -5.7%, 0% as fast) and HFM; ARCH10k.1 2.0%; smoothing gufm1 sd 50-100 yr -> -3.5...-4.7% (inside 1-5th percentile): conclusion depends on model resolution.
- **Structures:** WINDOW SCALE SPEC
- **Methods / data on box:** notes/cycle53/korte2006.pdf. Verified present: `notes/cycle53/`: korte2006.pdf; `notes/cycle54/`: dist.py, rates.py, smooth.py
- **Open / unexplained:** Effective resolution.
- **Related:** E091,E093; same thread: E091, E093, E094; cited by: E091, E093

### E093 | 2026-11-24 | T21
- **Subject:** T21 ArchKalmag14k.r ensemble
- **Key findings (final):** 256 members: ≈6.6% of pre-1590 centuries ≤-6.03% (3.5% for 1000-1500 CE); own 1850-1950 -6.85±2.40%; smoothed models 0%. ~78% of spread = posterior uncertainty.
- **Structures:** SPEC SCALE
- **Methods / data on box:** (inline). Verified present: `notes/cycle55/`: ak_era.py, ak_rates.py, prior_check.py
- **Open / unexplained:** none recorded
- **Related:** E092,E094; same thread: E091, E092, E094; cited by: E092, E094

### E094 | 2026-11-24 | T21
- **Subject:** T21 prior vs posterior
- **Key findings (final):** Downloadable .r model uses different hyperparameters (alpha_dip 39.00, tau_dip 171.34 yr, gamma -38.00) than the paper's Table 2 (γ01 -426.33 µT, αDP 28.66, τDP 183.22 yr); .r prior alone gives P(≤-6.03%)=7.0%, so pooled 6.6% is essentially the prior; data-rich 1000-1500 CE posterior sd(g10) 0.92 vs prior 3.31 µT, fraction 3.5% vs prior 7-8.5%. Corrects E093 (2.2% prior check).
- **Structures:** SPEC
- **Methods / data on box:** notes/cycle56/ak_paper.md. Verified present: `notes/cycle56/`: abs_check.py, ak_paper.md, prior_r.py
- **Open / unexplained:** Generation of the .r ensemble.
- **Related:** E093; same thread: E091, E092, E093; cited by: E091, E093

### E095 | 2026-11-25 | T22, T21
- **Subject:** T22 lunar phase vs global M≥5.5 earthquake timing
- **Key findings (final):** 1973-2025, 15,718 GK mainshocks: fortnightly Schuster p 0.88, monthly 0.49; cosine amplitude >≈3-4% of mean excluded (~95%); undeclustered iid-Schuster fortnightly p 0.007 reduced to 0.065 by cluster-phase null; b difference +0.014 (-0.015...+0.042).
- **Structures:** NULL PERIOD CLUSTER
- **Methods / data on box:** (inline cluster bootstrap). Verified present: `notes/cycle57/`: bvalue.py, cluster_null.py, fetch.py, phase.py, validate.py
- **Open / unexplained:** M≥5.0 power; tidal stress per event.
- **Related:** E080,E121,E122; cited by: E069, E080, E121, E126 (added E126), E127 (added E127), E140 (added E140), E141 (added E141), E144 (added E144), E145 (added E145), E147 (added E147), E148 (added E148), E149 (added E149), E180

### E096 | 2026-11-26 | T23, T22, T18, T21, T20
- **Subject:** T23 Mauna Loa CO2 seasonal amplitude
- **Key findings (final):** Amplitude +15-17% (range 13-17%) 1960-2025 (0.15±0.03 ppm/decade; Graven 15±5%); 0.30±0.08 (1959-85) vs 0.13±0.07 ppm/decade (1986-2025); hinge not preferred (p≈0.5-0.6); PDO r≈0.5; 1959-2019 slope 0.178±0.033 vs Jin 0.22±0.034 unresolved.
- **Structures:** CHANGE WINDOW PERIOD
- **Methods / data on box:** data/ccgg/trends/co2/co2_mm_mlo.txt; notes/cycle58/amp_thoning.csv. Verified present: `notes/cycle58/`: amp.py, hinge.py, pdo_slope.py, thoning.py
- **Open / unexplained:** Scripps-only record.
- **Related:** E097; same thread: E097; cited by: E097

### E097 | 2026-11-27 | T23
- **Subject:** T23 PDO covariate, Barrow
- **Key findings (final):** MLO amplitude vs PDO r 0.53 (random-phase p<2e-4); with PDO the post-1985 slowdown disappears (0.065->0.182 ppm/decade; break p 0.19; forking-path caveat); Barrow +34% 1975-2025 (0.96 ppm/decade ≈0.096 ppm/yr), ~2.6× MLO's relative rate, no slowdown, late acceleration p 0.08-0.41.
- **Structures:** CHANGE WINDOW LONGMEM
- **Methods / data on box:** notes/cycle59/placebo.py; cycle58/pdo.txt. Verified present: `notes/cycle58/`: amp_thoning.csv, pdo.txt; `notes/cycle59/`: brw_amp.py, hinge_cov.py, placebo.py, sens.py
- **Open / unexplained:** Placebo covariates.
- **Related:** E096; same thread: E096; cited by: E096

### E098 | 2026-11-27 | T24, T12
- **Subject:** T24 'peas in a pod' vs detection thresholds
- **Key findings (final):** 689 KOI systems / 1,027 pairs: adjacent log-radius r=0.573 (Weiss 0.65); hard-cut detection null r≈0.07-0.20; universal power law needs α=3 (marginal KS D 0.31); non-adjacent r 0.561; adjacency adds +0.026 once period separation controlled; |Δlog R| grows 0.17 dex per dex period ratio. Null range revised in E099.
- **Structures:** SELECT POWER SPEC
- **Methods / data on box:** (inline). Verified present: `notes/cycle60/`: peas.py, peas2.py, peas3.py
- **Open / unexplained:** DR25 completeness.
- **Related:** E099; same thread: E099; cited by: E099, E127 (added E127), E128 (added E128), E158 (added E158), E159 (added E159), E164 (added E164)

### E099 | 2026-11-27 | T24
- **Subject:** T24 flexible radius distribution, soft threshold
- **Key findings (final):** Flexible universal distribution r≈0.17; soft completeness ramps give r≈0.24-0.39 (gap 0.18-0.33, ≥6σ), so E098's 0.07-0.20 understated detection; valley-straddlers halve period-separation slope (0.172->0.087). Detection may contribute ½-⅔ of r.
- **Structures:** SELECT SPEC
- **Methods / data on box:** notes/cycle60/koi.csv. Verified present: `notes/cycle60/`: koi.csv
- **Open / unexplained:** True completeness for multis.
- **Related:** E098; same thread: E098; cited by: E098, E127 (added E127), E128 (added E128), E158 (added E158)

### E100 | 2026-11-28 | T25
- **Subject:** T25 record-breaking temperatures, Central England
- **Key findings (final):** 1772-2025: record highs 1990-2025 3.2× iid (181.5 vs 55.7 per 365 days; perm null 56.2±13.6), lows 0.18× (10); 2016-2025 4.5×/0.07×; smooth mean shift + permuted residuals reproduces both (P 0.13-0.58) -- Gaussian version gives 137; light/negative-skew tails make records drift-sensitive.
- **Structures:** CHANGE WINDOW POWER
- **Methods / data on box:** notes/cycle62: records.py, drift_null.py; data/meantemp_daily_totals.txt. Verified present: `notes/cycle62/`: cet_daily.txt
- **Open / unexplained:** HadCET homogeneity.
- **Related:** E101,E102,E122; same thread: E101, E102; cited by: E101, E122, E131 (added E131), E160 (added E160), E161 (added E161), E162 (added E162), E178

### E101 | 2026-11-28 | T25
- **Subject:** T25 empirical vs Gaussian drift, out-of-sample trend
- **Key findings (final):** Empirical-residual 169.6 vs Gaussian 137.2; winter GPD ξ -0.26 vs -0.13; NH-scaled β (1850-1989) underpredicts local warming (0.58-0.67 vs 0.91 °C) and highs (139-154 vs 180, P 0.02-0.09). 'Mean shift sufficient' holds only for the locally observed shift.
- **Structures:** CHANGE WINDOW SPEC
- **Methods / data on box:** notes/cycle63 + HadCRUT5 NH series.
- **Open / unexplained:** none recorded
- **Related:** E100,E102; same thread: E100, E102; cited by: E100, E102, E131 (added E131)

### E102 | 2026-11-28 | T25
- **Subject:** T25 regional predictors
- **Key findings (final):** Europe/France predictor fitted 1850-1989 predicts 0.65-0.85 vs observed 0.82 °C and reproduces 1990-2020 highs (P 0.27-0.90); every predictor collapses with 1900-1989 fits (shift 0.32-0.56, P≤0.09); regions warmed 0.10-0.53 °C more than own pre-1990 NH scaling. Fit window dominates.
- **Structures:** WINDOW SPEC
- **Methods / data on box:** notes/cycle64/h255_*.py. Verified present: `notes/cycle63/`: hadcrut_nh.csv; `notes/cycle64/`: h255_region_vs_nh.py, h255_regional.py
- **Open / unexplained:** Regional series through 2025.
- **Related:** E101; same thread: E100, E101; cited by: E100, E101, E131 (added E131)

### E103 | 2026-11-29 | T26, T02
- **Subject:** T26 neutron lifetime beam-bottle gap
- **Key findings (final):** UCN traps 878.3±0.4 s (χ² 24/7, mostly SEREBROV 18); proton beam 888.0±2.0 s; gap +9.6±2.1 s (4.6σ); J-PARC electron beam 877.2±4.2 s (2.3σ from proton beam); λ route splits same way (A-asymmetry predicts 877.5-880.3 s; a-correlation 884-890 s; λ groups differ 3.0σ); magnetic traps ~2.2 s below material (2.9σ).
- **Structures:** SYSCORR SPEC
- **Methods / data on box:** notes/cycle65/tau.py. Verified present: `notes/cycle65/`: abs.xml, n2025.pdf, n2025.txt, tau.py
- **Open / unexplained:** Contested J-PARC systematics.
- **Related:** E104,E105; same thread: E104, E105; cited by: E104, E105

### E104 | 2026-11-29 | T26
- **Subject:** T26 τ-λ constant
- **Key findings (final):** τ(1+3λ²)=5172.3±3.1 s (HT2020; E103's ±1.1 was before δ_NS); no input variant moves λ-route τ by >0.5 s; PERKEO III within 0.1-0.4 s of 878.3, aSPECT 2024 within 1.6-1.8 s of 888.0.
- **Structures:** SYSCORR
- **Methods / data on box:** notes/cycle66/constant.py. Verified present: `notes/cycle65/`: n2025.txt; `notes/cycle66/`: constant.py
- **Open / unexplained:** none recorded
- **Related:** E103,E105; same thread: E103, E105; cited by: E103, E105

### E105 | 2026-11-29 | T26
- **Subject:** T26 detected particle vs side; aCORN
- **Key findings (final):** Proton-counting beams 888.1±2.0 s; electron-detection pattern rests on J-PARC alone (P=0.05 floor; 0.65σ without) -- H26.1 retired untestable; aCORN λ shift 0.0084 (≈11 s τ-equivalent); A-vs-a λ gap 3.0σ (3.3σ with aSPECT 2024; 2.5σ old treatment).
- **Structures:** SYSCORR SELECT
- **Methods / data on box:** notes/cycle67/h261.py. Verified present: `notes/cycle67/`: acorn24.txt, h261.py, n2026.txt
- **Open / unexplained:** Nab first a; BL2.
- **Related:** E103,E104; same thread: E103, E104; cited by: E103, E104

### E106 | 2026-11-30 | T27, T26, T16
- **Subject:** T27 solar cycle: clock or random-walk phase
- **Key findings (final):** Dicke ratio SILSO cycles 1-25: maxima 1.09, minima 2.22 vs clock ≈0.46, random walk ≈1.65-1.72; clock+iid rejected (MC P 0.001 maxima, <2e-5 minima; 2ΔNLL 5.5, 22.4); walk σ_w ≈0.5-0.7 yr + ≈0.6 yr jitter fits maxima within ~1.5σ.
- **Structures:** PERIOD LONGMEM
- **Methods / data on box:** notes/cycle68/dicke.py. Verified present: `notes/cycle68/`: checks.py, dicke.py, silso_minmax.csv
- **Open / unexplained:** Random-walk formula 4-9% below sim.
- **Related:** E107,E077,E122; same thread: E107; cited by: E077, E107, E122, E132 (added E132), E158 (added E158), E178

### E107 | 2026-11-30 | T27
- **Subject:** T27 clock with correlated jitter
- **Key findings (final):** Clock+AR(1) jitter fits as well as walk (2ΔNLL -1.33 at ρ 0.66 maxima; -0.06 at ρ 0.92 minima) but needs ρ≳0.3 (maxima), ≳0.6 (minima); N=25 cannot separate ρ≈0.9 clock from walk; N=84 rarely (18% of sims).
- **Structures:** PERIOD LONGMEM
- **Methods / data on box:** notes/cycle69/ar1_fit.py. Verified present: `notes/cycle68/`: silso_minmax.csv; `notes/cycle69/`: ar1_fit.py
- **Open / unexplained:** 14C epochs.
- **Related:** E106,E120; same thread: E106; cited by: E106, E132 (added E132)

### E108 | 2026-11-30 | T28, T10
- **Subject:** T28 Riemann zeros vs GUE (BBLM correction)
- **Key findings (final):** First 2,001,052 zeros (t≤1.13e6, N_eff 2.0-2.7): BBLM 1/N_eff² correction has right shape/sign (χ² vs GUE drops ~3×) but amplitude A=0.61-0.73 (many σ below 1); Λ=1.573151, C=1.47211 reproduced; spacing variance 0.1609->0.1671 vs GUE ≈0.180.
- **Structures:** SCALE
- **Methods / data on box:** notes/cycle70/spacing.py. Verified present: `notes/cycle70/`: spacing.py
- **Open / unexplained:** none recorded
- **Related:** E109-E111; same thread: E109, E110, E111; cited by: E109, E128 (added E128), E129 (added E129), E134 (added E134), E179, E180, E182, E183

### E109 | 2026-12-01 | T28
- **Subject:** T28 BBLM windows; block scatter
- **Key findings (final):** BBLM windows E=2.504e15 (N_eff 7.74) and 1.307e22 (N_eff 11.30) -- corrects E108 conflation. Block sd of A is 0.185 (B=2e4) of multinomial sd vs GUE sim 1.13: specific to zeros; Σ²(L) plateau 0.36-0.44 (Berry 0.392) vs GUE ≈1.05 at L=1000.
- **Structures:** SCALE
- **Methods / data on box:** notes/cycle71/h282.py. Verified present: `notes/cycle71/`: bblm.txt, h282.py
- **Open / unexplained:** none recorded
- **Related:** E108,E110; same thread: E108, E110, E111; cited by: E108, E110, E123 (added E123), E124 (added E124), E128 (added E128), E129 (added E129)

### E110 | 2026-12-01 | T28
- **Subject:** T28 height dependence of block suppression
- **Key findings (final):** s² block-variance ratio at B=1000 rises 0.0065 -> 0.0122±0.0017 over 22 windows (t 1e4->1.1e6; Spearman +0.89 vs L_max); toward GUE (≥0.087); adjacent-spacing corr zeros -0.356/-0.350/-0.347 vs GUE -0.310 and CUE -0.309 (not remembered -0.27).
- **Structures:** SCALE LONGMEM
- **Methods / data on box:** notes/cycle72/h283.py. Verified present: `notes/cycle70/`: zeros6.gz; `notes/cycle72/`: h283.py
- **Open / unexplained:** none recorded
- **Related:** E109,E111; same thread: E108, E109, E111; cited by: E109, E111, E123 (added E123), E124 (added E124), E128 (added E128), E129 (added E129), E147 (added E147)

### E111 | 2026-12-01 | T28
- **Subject:** T28 trend not marginal drift
- **Key findings (final):** Quantile-matching to common p(s) leaves ρ +0.88 vs +0.89; var(s) 0.1615->0.1676 (Spearman +0.99); B·ratio for s² keeps growing through B=3000 (low 7.4->10.5, high 13.1->18.8; GUE ×2.4 per 3×B) -- no plateau; corrects E110's prediction.
- **Structures:** SCALE LONGMEM
- **Methods / data on box:** notes/cycle73/h284_marginal.py. Verified present: `notes/cycle72/`: zeros6.gz; `notes/cycle73/`: h284_marginal.py
- **Open / unexplained:** Stationary high-t sample.
- **Related:** E110; same thread: E108, E109, E110; cited by: E108, E110, E123 (added E123), E124 (added E124), E128 (added E128), E129 (added E129), E158 (added E158), E159 (added E159)

### E112 | 2026-12-02 | T29, T13, T05, T28
- **Subject:** T29 Zipf exponent for US cities depends on unit
- **Key findings (final):** 135 largest MSAs: Gabaix-Ibragimov ζ 1.11±0.14, Hill 0.99±0.09; 135 largest incorporated places ≈1.44±0.18 (Hill 1.47±0.13); 19,476 places: lognormal rejected (KS D 0.043), 322 vs 240 places >100k; power law vs truncated lognormal indistinguishable above ~58k (Vuong z -0.33).
- **Structures:** POWER SPEC SCALE
- **Methods / data on box:** notes/cycle74/zipf_cities.py. Verified present: `notes/cycle74/`: zipf_cities.py
- **Open / unexplained:** Eeckhout sample; historical delineations.
- **Related:** E113,E065,E044; same thread: E113; cited by: E044, E065, E113, E124 (added E124), E125 (added E125), E126 (added E126), E150 (added E150), E151 (added E151), E155 (added E155), E156, E157 (added E157), E159 (added E159)

### E113 | 2026-12-03 | T29
- **Subject:** T29 Urban Areas and range-matching
- **Key findings (final):** 2,611 UAs: above 402k Hill ζ=0.994 (UA ±0.098 n=103; MSA ±0.086 n=134) vs places 1.50±0.22; UA slope flattens (0.94 >191k, 0.82 >100k, 0.74 >12k, 0.70 >5k) vs Rozenfeld 0.97±0.06 (verified AER); single PL passes KS (p≈0.16) but fails tail (P≈0.001); H29.3 not supported.
- **Structures:** POWER SPEC SCALE WINDOW
- **Methods / data on box:** notes/cycle75: ua.py, ua_fix.py, curv.py. Verified present: `notes/cycle74/`: xs.npy; `notes/cycle75/`: curv.py, ua.py, ua_fix.py, xlsx2csv.py
- **Open / unexplained:** Rozenfeld data year.
- **Related:** E112; same thread: E112; cited by: E112, E124 (added E124), E125 (added E125), E126 (added E126), E150 (added E150), E151 (added E151), E155 (added E155), E156, E157 (added E157)

### E114 | 2026-12-04 | T30, T29
- **Subject:** T30 Atlantic tropical-storm counts by duration (HURDAT2 1851-2025)
- **Key findings (final):** Landsea 2010 split reproduces for 1878-2008 (short ≤2 d +2.89/century p<0.001; longer +1.51 p 0.11; theirs +2.79, +1.13); extending to 2025: longer-lived +2.57 (p 0.002); VK11-adjusted hurricanes 1878-2025 -0.30 (p 0.62), 1900/1903 starts +1.3-1.4 (p≈0.03). Era means short-lived 0.59->4.81/yr, >2 d 8.09->11.81/yr.
- **Structures:** WINDOW SELECT CHANGE
- **Methods / data on box:** notes/cycle76/dur.py, trend.py, hu.py, scan.py; data/hurdat/. Verified present: `notes/cycle76/`: dur.py, hu.py, scan.py, trend.py
- **Open / unexplained:** Adjusted >2-day series past 2008.
- **Related:** E115,E116,E122; same thread: E115, E116; cited by: E115, E122, E125 (added E125), E126 (added E126), E127 (added E127)

### E115 | 2026-12-04 | T30
- **Subject:** T30 where the post-2005 rise lives
- **Key findings (final):** Rise +3.27/yr (2005-25 vs 1966-2004): +1.47 TS-peak, +1.80 hurricanes, subtropical flat; with block bootstrap >2-day trend survives (1878-2022 +2.41/century p 0.005-0.011; AMO covariate +1.67 p 0.003) but VK11-adjusted hurricane trend from 1900 does not (p 0.05-0.11; AMO +0.30 p 0.57). 1966-2025 >2 d +8.43/century (p 0.004).
- **Structures:** CHANGE LONGMEM WINDOW SELECT
- **Methods / data on box:** notes/cycle77: split.py, amv.py, sens.py, k90.py. Verified present: `notes/cycle77/`: amv.py, k90.py, sens.py, split.py
- **Open / unexplained:** Detection-adjusted >2d series.
- **Related:** E114,E116; same thread: E114, E116; cited by: E114, E116, E125 (added E125), E126 (added E126), E127 (added E127)

### E116 | 2026-12-04 | T30
- **Subject:** T30 threshold-crossing test
- **Key findings (final):** Counts rose by similar factors at every duration 1-10 d (1.24-1.72 per bin; >2/3/4/6 d ×1.38/1.43/1.34/1.30); duration distribution unchanged (KS p 0.95); only ≤1 d bin stands out (×2.46); threshold crossing ≲0.7 storms/yr (≲20% of +3.27/yr).
- **Structures:** SELECT SCALE
- **Methods / data on box:** notes/cycle78/h303.py, share.py. Verified present: `notes/cycle77/`: storms2.json; `notes/cycle78/`: h303.py
- **Open / unexplained:** Scatterometry revisions.
- **Related:** E115,E122; same thread: E114, E115; cited by: E114, E115, E125 (added E125), E126 (added E126), E127 (added E127)

### E117 | 2026-12-05 | T31, T30
- **Subject:** T31 football home advantage without crowds
- **Key findings (final):** 35,053 matches, 10 leagues, 2015-16 to 2023-24: closed-door home goal difference -0.11±0.03 vs ~0.33 baseline; away-home yellows 0.295->0.012->0.271 (pre/ghost/post); yellows per foul home/away ratio 1.115 -> 1.026 -> 1.113; goal diff 0.340->0.203->0.295.
- **Structures:** WINDOW HETERO
- **Methods / data on box:** notes/cycle79/ha.py, ha2.py, ha3.py, data/*.csv. Verified present: `notes/cycle79/`: ha.py
- **Open / unexplained:** Per-match attendance.
- **Related:** E118; same thread: E118; cited by: E118

### E118 | 2026-12-05 | T31
- **Subject:** T31 heterogeneity and permitted-crowd windows
- **Key findings (final):** DL RE -0.116±0.034 (τ 0.068, Q 15.1/9 df, p≈0.09, I² 0.40; placebo Q 2.8-11.3); card effect homogeneous (RE -0.269±0.027, Q 7.4); window matches +0.045±0.075 vs closed -0.136±0.029 (diff +0.18±0.08, ~2.2σ).
- **Structures:** HETERO WINDOW
- **Methods / data on box:** notes/cycle80/h313.py, h312_windows.py. Verified present: `notes/cycle79/`: matches.json; `notes/cycle80/`: h313.py, h314_control.py
- **Open / unexplained:** Attendance.
- **Related:** E117; same thread: E117; cited by: E117, E130 (added E130)

### E119 | 2026-12-05 | T32, T20
- **Subject:** T32 recent acceleration in global surface warming (GISTEMP)
- **Key findings (final):** Hinge 2013-14, slope ≈0.16 -> ≈0.37-0.40 °C/decade (ENSO lag 3, AOD lag 7 removed); bootstrap p≤0.003; annual no-covariate p 0.13 (to 2023), 0.027-0.029 (2024-25); covariate trend 0.190 °C/decade; p vs fixed φ: 0.114 (φ 0.7), 0.25 (0.8) -- header 'fails at φ≥0.7' corrected by E120 (fixed-φ test, not data-driven).
- **Structures:** CHANGE LONGMEM WINDOW
- **Methods / data on box:** notes/cycle81: load.py, lags.py, hinge.py, annual.py, memory_sens.py. Verified present: `notes/cycle52/`: lowfreq.py; `notes/cycle81/`: annual.py, extra.py, hinge.py, lags.py, load.py, memory_sens.py
- **Open / unexplained:** Beaulieu-model raw rerun.
- **Related:** E120,E087,E090,E122; same thread: E120; cited by: E087, E090, E120, E122, E180

### E120 | 2026-12-06 | T32
- **Subject:** T32 acceleration vs long-memory nulls
- **Key findings (final):** Survives fractional d 0.36 (p 0.010), AR(1)+20-40-yr component (p 0.015-0.04), worst case found ≈0.07; AR(1) φ 0.47; hinge LR 21.3-21.5; solar term moves post-2013 rate 0.372->0.366 °C/decade; 2023-25 ≈0.11 °C above hinge model (joint p 0.26). Corrects E119.
- **Structures:** CHANGE LONGMEM WINDOW
- **Methods / data on box:** notes/cycle82: reml_models.py, lr_longmem.py, profile_oos.py, solar.py. Verified present: `notes/cycle81/`: load.py; `notes/cycle82/`: ar1_fixed_oos.py, lr_longmem.py, profile_oos.py, reml_models.py, solar.py
- **Open / unexplained:** Independently constrained low-frequency null.
- **Related:** E119,E090,E122; same thread: E119; cited by: E087, E090, E107, E119, E180

### E121 | 2026-12-06 | T33, T22, T27, T32
- **Subject:** T33 global M≥7 rate vs Shearer & Stark 2012
- **Key findings (final):** ComCat 1900-2026 (1,621 events M≥7): declustered counts to 2011-08-13 M≥7 738 (paper 759), M≥7.5 338 (330), M≥8 83 (75), M≥8.5 14 (16); K bins (3,12),(1,7) match; no declustered test rejects at 0.05 except M≥8 multinomial 0.026 (0.38 to 2026); out of sample M≥8 0.744->0.784/yr (12 events vs 11.4); burst 1.445/yr (2004.97-2011.2) not persisting; M≥7 6.61->7.77/yr (×1.18, P 0.058), M≥7.5 3.03->3.92 (×1.29), ×1.06 vs 1990 baseline.
- **Structures:** CLUSTER WINDOW SELECT NULL CHANGE
- **Methods / data on box:** notes/cycle83: usgs_m7_1900_2026.csv, poisson_tests.py, rates.py, baseline.py. Verified present: `notes/cycle83/`: baseline.py, poisson_tests.py, rates.py, usgs_m7_1900_2026.csv
- **Open / unexplained:** Power; magType audit (H33.1).
- **Related:** E074,E095,E122; cited by: E074, E076, E095, E122, E125 (added E125), E126 (added E126), E127 (added E127), E128 (added E128), E129 (added E129), E130 (added E130), E132 (added E132), E137 (added E137), E138 (added E138), E139 (added E139), E145 (added E145), E148 (added E148)

### E122 | 2026-12-06 | T34, T18, T20, T25, T27, T30, T32, T33
- **Subject:** T34 cross-archive 'window-position' (Haar τc) and coupling long shots
- **Key findings (final):** Haar crossover τc: GMST 8 yr (H -0.07/+0.53), sea ice 6 yr (-0.41/+0.76), LOD none (H +0.42), CET none (H -0.28), sunspots none, Niño3.4 none (-0.56), storms none, quakes none (-0.55); pre-registered P1a holds 6/8 (fails CET, storms), P1b 2/3 (sea-ice 20 yr vs τc 6); GMST H_above 0.53 vs linear+AR(1) 0.17-0.37 and quadratic 0.26-0.67; five coupling long shots null (LOD->quakes lag 0 r +0.28 p 0.12; sunspots<->quakes r -0.15 p 0.59; sunspots<->storms -0.15 p 0.22; LOD->GMST +0.31 p 0.29); quake counts Poisson-like (dispersion 0.97).
- **Structures:** SCALE LONGMEM WINDOW NULL CHANGE
- **Methods / data on box:** notes/cycle84: haar.py, couple.py, ls3b.py, ls7.py, prereg.md, load.py. Verified present: `notes/cycle84/`: couple.py, haar.py, load.py, ls3b.py, ls7.py, prereg.md
- **Open / unexplained:** Monthly τc for sea ice and storms; longer LOD series.
- **Correction (E123):** GMST H_above 0.53 does not discriminate acceleration from linear trend + long memory.
- **Related (added E123):** E123, E131 (added E131), E132 (added E132), E133 (added E133)
- **Related:** E081,E088,E090,E100,E106,E114,E119,E121; cited by: E081, E088, E090, E095, E100, E106, E114, E116, E119, E120, E121, E124 (added E124), E125 (added E125), E180

### E123 | 2026-12-06 | T34, T28, T18, T32
- **Subject:** T34 survivor follow-up (GMST Haar exponent vs long memory); Haar fluctuation of Riemann zeros' counting residual; LOD forecast-error growth
- **Key findings (final):** linear trend + ARFIMA d 0.2/0.3/0.36/0.45 gives H_above ≥ 0.529 in 61/46/38/27% of sims (E122 inference corrected); zeros δ_n sd 0.332, Haar slope s 30–1000 −0.93 to −1.05 (GUE −0.01, shuffled +0.5); crossover s* 5.54→8.49 zeros (t 4.4e4→1.1e6) = 3.93, then 4.32–4.41 t-units; first F minimum 20.4–21.3 t-units; LOD persistence RMS 0.23 ms (1 yr) → 0.97 ms plateau beyond 10 yr; 5-yr-slope extrapolation worse at all horizons (2.97 ms at 16 yr).
- **Structures:** SCALE LONGMEM NULL UNITS
- **Methods / data on box:** notes/cycle85: prereg.md, s1_fgn.py, lsa_zeros.py, lsa2.py, lsb_lod.py; zeros cycle72/zeros6.gz; E122 loaders notes/cycle84/load.py, haar.py
- **Open / unexplained:** prime-sum Haar (H34.3); t-unit rescaling of E110 (H34.4); lowest-window s* offset; LOD Haar vs plateau tension; H_above fragility.
- **Related:** E122,E109,E110,E111,E108,E119,E120,E090; same thread: E122, E124 (added E124), E125 (added E125), E126 (added E126), E127 (added E127), E128 (added E128), E129 (added E129), E133 (added E133), E180

### E124 | 2026-12-07 | T34, T28, T10, T29
- **Subject:** survivor follow-up H34.3 (prime sum vs zeros' Haar curve; threshold robustness of t-unit crossover); long shots: H34.4 t-unit blocks for E110 trend; ψ residual in log x (explicit-formula dual); Census-region boundary elasticity vs places Zipf; H34.5 small-prime removal
- **Key findings (final):** s*_t windows 2–12: 4.357/5.703/6.589 at thresholds −0.25/−0.40/−0.55 (cv ≤ 0.008; window 1 low 3.93/5.41/6.45); zeros' first Haar min 20.75 (t 4.4e4), 20.87 (t 1.1e6) t-units; M_100 / zeros F over 10–200 t 0.99–1.04, ×1.03 frequencies detrended corr 0.25–0.40; corr²(δ, M_X) 0.634/0.555 (X 10), 0.872/0.800 (100), 0.949/0.934 (1e4); E110 s²@~1000 with t-unit blocks Spearman +0.89 (unchanged); ψ dual: E2 sd 0.215, Haar slope −0.87, minima 1.042, 1.845, 2.573 u (explicit formula 1.043, 1.854, 2.570), primes/formula F ≈1.00 after √2 bug fix; min/null ratio 1.15 (zeros side) vs 1.18 (primes side) explained by two-tone family (0.89–1.17 for freq ratio 1.3–1.5); places Hill ζ ≥100k NE+MW 1.351±0.154 (n 77) vs S+W 1.437±0.092 (n 245); UA regional diffs |d| ≤ 0.08; H34.5 removal inflates ratio 3–28× (ill-posed); var(nn spacing) 0.16 → 0.04 after removing M_100 at t 4.4e4.
- **Structures:** SCALE UNITS DUALITY QUASIPERIODIC NULL
- **Methods / data on box:** notes/cycle86: prereg.md, sv.py (importable: haarF, primepowers, zeros windows), sv2b.py, sv3.py, ls1.py, sieve.c (segmented sieve; θ at grid e^u) → theta.txt (u 2–23 step 0.001), ls2.py, ls2b.py (closed-form Haar for sinusoid sums; two-tone family), ls3.py (regional Hill), h345.py, h345_x10.py
- **Open / unexplained:** window-1 s* offset; E110 height trend driver (H34.5 needs rigidity-preserving design); derivation of the small-prime share of spacing variance; H29.5 suburban fragmentation.
- **Related:** E123,E122,E109,E110,E111,E043,E058,E112,E113; same thread: E122,E123, E125 (added E125), E126 (added E126), E127 (added E127), E128 (added E128), E129 (added E129), E133 (added E133), E180

### E125 | 2026-12-07 | T29, T34, T30, T28, T33
- **Subject:** H29.5 core share vs suburbs in places Zipf; long shots: Atlantic storm-count dispersion after AMO+ENSO; zeros' window-1 crossover offset; GMST Haar τc resolution dependence
- **Key findings (final):** 386 metro MSAs: core share slope −0.153±0.027 (β 95% 0.10–0.21); Hill >100k cores 1.022±0.081 (n161), all places 1.421, MSA matched rank 0.972, non-core 2.305±0.182 (n161); all−cores +0.40 (90% 0.23–0.58), +0.44 at 50k; non-core share 0.63 (100–200k) → 0.06 (≥800k); n(≥50k places) ∝ MSA^0.60. Storms >2 d 1966–2022 D 1.376 (trend), 1.099 (+AMO+Niño, P 0.72); hurricanes 0.754 (P 0.096, post hoc). Zeros s*_t (thr −0.40) 5.414→5.749 vs M_100 at zeros 5.407→5.758 (≤0.7% diff, 18 windows); fixed t grid 5.921/5.923/5.922. GMST τc annual fine 8 yr, monthly 8.33 yr, monthly coarse grid 7.0.
- **Structures:** MIXTURE UNITS SCALE SAMPLING NULL
- **Methods / data on box:** notes/cycle87: prereg.md, ls1.py (place→county→CBSA join; Hill + bootstrap; cbsa.csv STCOU needs zfill(5)), ls1b.py, ls1_diag.py (join coverage), ls2.py (Poisson GLM IRLS + simulated dispersion; AMO/Niño readers), ls3.py/ls3b.py/ls3c.py (s* for sampled vs fixed-grid prime sum; imports cycle86/sv.py), ls4.py (fine-grid and monthly Haar for GISTEMP)
- **Open / unexplained:** why non-core places cap at ~300–400k (H29.6); hurricane underdispersion lead (H30.6); dip in sampled s*_t near t 2.6e5 (sampling × prime-sum, not derived); core-share decline vs extra-counties definition artefact.
- **Related:** E112,E113,E124,E123,E122,E114,E115,E116,E121; same thread: E112,E113 (T29), E122–E124 (T34), E126 (added E126), E127 (added E127), E129 (added E129), E130 (added E130), E131 (added E131), E134 (added E134), E180

### E126 | 2026-12-07 | T30, T35, T29, T33, T15, T28
- **Subject:** held-out tests of H30.6 (hurricane-count underdispersion, "basin capacity"); within-season spacing and Knox space–time test of TC genesis (Atlantic, NE Pacific); H29.6 suburban size cap
- **Key findings (final):** NE Pacific hurricanes 1971–2025 (9.31/yr) trend+Niño D 1.102 (P 0.71); TS-only 0.872 (0.26); Atlantic hurricanes 1900–1965 trend+AMO D 0.991 (0.50); E125 Atlantic 1966–2022 D 0.754 reproduced. Successive hurricane-formation gaps <3 d: AT 0.143 vs null 0.193 (P 0.003), EP 0.131 vs 0.190 (P<0.001). Knox within-season permutation, TS genesis <750 km/<3 d: AT 5 vs 13.5 (P 0.0065), EP 26 vs 58.6 (P<0.0003); hurricanes 1 vs 3.8, 7 vs 17.2; <1,500 km/3 d 28 vs 40.3, 99 vs 117.6; <750 km/7 d no deficit (P 0.23–0.69). Largest non-core place ∝ MSA^0.682±0.131 (≥1M, n 55), 0.687±0.075 (≥500k).
- **Structures:** CLUSTER NULL SELECT SCALE (anti-clustering / short-range exclusion)
- **Methods / data on box:** notes/cycle88: prereg.md, nepac.txt (HURDAT2 NE Pacific 1949–2025), ls1.py (HURDAT2 parser with first-HU time; Poisson GLM dispersion; within-season spacing null), ls3.py (near/far pairs, pooled and year-shifted nulls, haversine), ls3b.py (lag ranges via argv), ls4.py (distance bins; argv hu|ts), knox.py (Knox test with within-season permutation), ls2.py (largest non-core vs MSA; reuses cycle87 join)
- **Open / unexplained:** physical vs best-track origin of the genesis exclusion; direction dependence; NE Pacific far-pair deficit at 6–20 d under pooled null; multi-core metros in LS2.
- **Related:** E114,E115,E116,E125,E121,E074,E095,E123,E124,E112,E113,E069, E127 (added E127), E128 (added E128), E129 (added E129), E130 (added E130), E131 (added E131), E132 (added E132), E133 (added E133), E134 (added E134), E136 (added E136), E137 (added E137), E138 (added E138), E147 (added E147), E158 (added E158), E159 (added E159), E161 (added E161), E162 (added E162), E163 (added E163), E164 (added E164), E180
- **Addendum (E126, 7:58 PM):** knox_lags.py: zero TS-genesis pairs <750 km within 1 d in both basins (expected 4.0 AT, 18.6 EP); deficit 0–2 d, excess 3–7 d (EP 5–7 d 76 vs 57.8); same-day absence raises weight of best-track/definitional explanation.

### E127 | 2026-12-08 | T35, T35.a, T33, T15, T28, T24, T30
- **Subject:** full follow-up of survivor H35.1 (TC genesis short-range exclusion) in IBTrACS: WNP with JTWC vs RSMC Tokyo, SH, NA+EP; long shots: deformation-radius scaling, intensification-vs-seeding, direction asymmetry; post hoc distance from the live storm
- **Key findings (final):** Knox within-season permutation, <750 km/<3 d ratio: WP USA 0.43 (16 vs 37.1), Tokyo 0.32 (12 vs 37.1), SH 0.34 (10 vs 29.6), NA+EP 0.40 (24 vs 60.7); 1,500–3,000 km WP 1.25/1.27, SH 1.24; >3,000 km 1.09–1.30; same day WP Tokyo 0 vs 11.9, NA+EP 0 vs 18.0. Near-pair sets USA/Tokyo overlap 8 of 16/12. LS1 lat <13° vs ≥17° at 750–1,500: 0.82 vs 0.94 (fail). LS2 TS/TD/track-start: 0.41/0.43/0.49 (fail). LS3 <1,500 km later W/E: global 0.49/0.92; WP 0.47/0.83; NA+EP 0.30/1.23; SH 0.88/0.49; SP 1.57/0.34. LS4 concurrent-position core <750 km: WP 0.09, NA+EP 0.06, SH 0.07; 750–1,500: 0.54/0.88/0.65; 1,500–3,000: 1.43/1.32/1.46. Prior art: same-day minimum in Schenkel 2017 (corrects E126's 'not found').
- **Structures:** CLUSTER NULL SELECT SCALE SPEC (anti-clustering core + first shell; definition/agency check)
- **Methods / data on box:** notes/cycle89: ib80.csv (IBTrACS v04r01 since1980, 145 MB), gen.py → genesis.csv (defs usa/tok/td/any), knox2.py (Knox engine; groups by basin-season; cell/multi helpers), p1.py, p2.py (agency pair sets), ls.py (latitude, direction), ls2.py, ls3b.py, ls3c.py (poleward split), ls4.py (rigid track shift, concurrent-position distances); bugged_NA_missing/ (outputs before the 'NA' pandas fix)
- **Open / unexplained:** designation vs physics (H35.5); core vs storm size (H35.4); WP/SH depletion to 1,500 km vs NA+EP not; shell = interaction or common forcing (MJO); SP direction vs Schenkel's 66%.
- **Related:** E126,E114,E115,E116,E125,E121,E074,E075,E076,E123,E124,E098,E099,E069,E095, E128 (added E128), E129 (added E129), E130 (added E130), E131 (added E131), E132 (added E132), E133 (added E133), E134 (added E134), E135 (added E135), E136 (added E136), E137 (added E137), E138 (added E138), E147 (added E147)
- **Addendum (E127, 8:00 AM):** h354.py/h354b.py: H35.4 core vs earlier storm median USA_ROCI (split 170 nmi; 2,076/3,848 storms with ROCI): pooled 750–1,500 km large 0.57 vs small 0.96 (passes as registered); per region WP 0.48/0.54, NA+EP 0.51/1.31, SH 0.83/0.69 → basin composition confound; evidence insufficient.

### E128 | 2026-12-08 | T35, T35.a, T28, T34, T33, T15
- **Subject:** H35.4 follow-up with earlier storm's ROCI at the concurrent fix, per-region; ROCI-unit distances; long shots: liquid packing (shell vs seasonal density), M≥7 remote trigger shell, two-number shape quadrant (zeros/TC/M≥7); post hoc zeros R2 overshoot vs height
- **Key findings (final):** region median concurrent ROCI WP 333, NA+EP 306, SH 324 km; 750–1,500 km LARGE/SMALL WP 0.53/0.44, NA+EP 0.72/1.18, SH 0.52/1.16; <750 LARGE 0.00/0.00/0.20; ROCI units pooled <2 0.05 (2 vs 44.3), 2–4 0.63 (49 vs 78.2), 4–8 1.32. Busy/quiet seasons (registered basins) shell 1.11/1.27, core 0.42/0.36, >3,000 km 1.23/1.11. M≥7 1973–2025 n 729, declustered 494: 1,000–3,000 km/<30 d 1.12 (P 0.25); undeclustered <1,000 km/<30 d 3.10. Zeros (2.0e6, t≤1.1e6) R2 [0,0.5) 0.204 (GUE 0.226), [1,2) 0.980; bins 0.9–1.0 1.0177, 1.3–1.4 0.935, 1.8–1.9 1.0135; quartiles R2[0.9,1.0) 1.0207/1.0169/1.0128/1.0206 (se≈0.0045 approx); core 0.1996→0.2075; CUE_Neff [0.9,1.0) 0.993–0.994.
- **Structures:** CLUSTER NULL SCALE UNITS SPEC (size-scaled exclusion; beyond-RMT overshoot)
- **Methods / data on box:** notes/cycle90: prereg.md, s1.py (concurrent ROCI arrays per track; ROCI-unit distance bins; reuses cycle89 ib80.csv/genesis.csv/knox2.py), lsa.py/lsa_prereg.py (season density split), lsb.py (M≥7 declustering + time-permutation Knox), lsc.py/lsc2.py (zeros R2 binned, multi-lag separations k≤7), lsd.py (height quartiles + CUE_Neff curve)
- **Open / unexplained:** WP size reversal; 2–4 ROCI depletion origin; busy-season shift of excess to >3,000 km; zeros overshoot vs Bogomolny–Keating; overshoot oscillation period ~0.9 (shorter than GUE's 1).
- **Related:** E127,E126,E108,E109,E110,E111,E123,E124,E121,E074,E075,E076,E098,E099, E129 (added E129), E130 (added E130), E131 (added E131), E132 (added E132), E133 (added E133), E134 (added E134), E135 (added E135), E136 (added E136), E147 (added E147)

### E129 | 2026-12-08 | T28, T35, T33, T35.a, T10, T34
- **Subject:** full Bogomolny–Keating R2 vs zeros' binned R2 (follow-up of E128 overshoot); long shots: overshoot carried by p=2 in Φ_off; cross-basin TC co-genesis (common driver); M≥7 global short-lag repulsion
- **Key findings (final):** zeros (2.0e6, t≤1.1e6) 0.1 bins data/BK: 0.9–1.0 1.0177/1.0172, 1.3–1.4 0.9348/0.9408, 1.8–1.9 1.0135/1.0126; χ² 27.6/30 (GUE 3,679; no Φ_off 10,954); residual lag-1 r −0.64; registered tolerance 0.005 fails at bin 1.3 only. Excess at 0.9–1.0: BK 0.0172, Φ_off≡1 0.0004, p=2 only 0.0084. Cross-basin |dt|<3 d (season-swap null): NA–EP 0.82 (P 0.001), SI–SP 0.80 (0.013), WP–NA 0.94, WP–EP 0.94, NI–WP 0.93; ≥1,500 km 0–1 d NA–EP 0.70, SI–SP 0.73, NI–WP 0.80, WP–NA 0.85; 14–30 d 0.98–1.08; NA–EP <1,500 km 1.23. USA_AGENCY: NA hurdat_atl, EP hurdat_epa, SI/SP jtwc_sh, NI jtwc_io, WP jtwc_wp. M≥7 declustered ≥1,000 km <3 d 1.04 (degenerate).
- **Structures:** DUALITY NULL SPEC SELECT CLUSTER (arithmetic correction explains overshoot; degenerate permutation nulls; designation-vs-physics)
- **Methods / data on box:** notes/cycle91: prereg.md (2 addenda), s1.py (BK R2: ζ via mpmath, primes ≤2e6, grid-interpolated ε²-scaled parts; s1.npz), chi2.out, ls2.py (season-swap cross-basin null), ls2b.py (distance × lag cells; ±10–40 d shift null), ls2c.py (lag profile ≥1,500 km), ls3.py (reuses cycle90/lsb.py), agency.out
- **Open / unexplained:** BK residual alternation (unfolding/binning?); full-BK spacings vs E108 amplitude; cross-basin 0–1 d deficit: designation vs physics (H35.7); whether E126's same-day zero is the same effect.
- **Related:** E128,E108,E109,E110,E111,E123,E124,E125,E043,E058,E126,E127,E121,E074,E075,E076, E130 (added E130), E131 (added E131), E132 (added E132), E133 (added E133), E136 (added E136), E147 (added E147), E179, E182, E183

### E130 | 2026-12-09 | T35, T33, T34, T28
- **Subject:** full follow-up of H35.7 (cross-basin 0–1 d TC genesis deficit) via the EPHC→NHC 1988 office change and SH regional-agency genesis; long shots: weekly cycle in TC genesis and M≥7 catalog; deficit vs office load
- **Key findings (final):** grid bias: geneses on 6-h grid, continuous re-dating null → |dt|<1 d ratio ×0.875 (|dt|<3 d ×0.958); expected counts 101.9→88.3, 45.1→39.1, 65.5→56.4 when fixed. Fixed null ≥1,500 km 0–1/1–3/3–7 d: NA–EP 1988–2025 0.82 (P 0.046)/0.83 (0.013)/1.00; 1966–1987 1.00/0.79 (0.024)/0.82 (0.011); lag-shape R pre 1.22 [0.88,1.62], post 0.82 [0.63,1.04]. NA–CP 0–1 d 1/3.3, 3/7.2. SH 1981–2025: JTWC 0.89 (P 0.22); regional different-office 38/56.4=0.67 (P 0.010; all ≥4,000 km), same office 8/7.5. Load: busy 0.72 vs quiet 0.86. Weekend share: NHC 0.280 (n 1,156), JTWC WP 0.291, JTWC SH 0.271, Tokyo 0.292, M≥7 0.292 (n 1,621) / 0.298 (n 729); all p ≥ 0.27.
- **Structures:** NULL UNITS SELECT SPEC (resolution-mismatched null; designation-vs-physics; definition dependence)
- **Methods / data on box:** notes/cycle92: prereg.md (2 addenda + LS-3), s1c.py (HURDAT2 parser → na_gen.csv/ep_gen.csv; on-grid season-swap null), s2c.py (season-block bootstrap of lag shape), s3.py (IBTrACS SH regional-agency genesis → sh_gen.csv), s3c.py (office-pair split, distance split), ls3.py; biased versions s1.py/s2.py/s3b.py kept for the record
- **Open / unexplained:** SH regional vs JTWC disagreement for the same storms; pre-1988 timing quality; 1–3 d deficit in both NA–EP eras (H35.8); older threads not audited for continuous-shift nulls on gridded data.
- **Related:** E129,E126,E127,E128,E125,E121,E118, E131 (added E131), E132 (added E132), E133 (added E133), E134 (added E134), E136 (added E136), E137 (added E137), E138 (added E138), E139 (added E139), E140 (added E140), E143 (added E143), E144 (added E144), E145 (added E145), E146 (added E146)

### E131 | 2026-12-09 | T35, T35.b, T25, T34
- **Subject:** H35.8 replication (Tokyo WP vs NHC NA/EP 1–3 d cross-basin deficit); long shot 'tropical-wave relay' (signed NA→EP lag); wave-exhaustion vs suppression (C2); era halves (C3); pre-1988 EP timing quality via within-basin Knox; audit of continuous nulls on gridded data across archive
- **Key findings (final):** H35.8 fails: ≥1,500 km pooled 0–1/1–3/3–7 d 0.97/1.01/0.97 (WP–NA 0.96/0.99/0.98, WP–EP 0.98/1.02/0.96; sanity 0.96/1.06/0.94). NA–EP 1988–2025 signed lag, all distances: EP after NA 0–1 0.91, 1–3 77/106.1=0.73 (P 0.002), 3–7 177/208.8=0.85 (0.022), 7–14 0.94; before 0.77/0.99/1.13/1.01. NA west of 75°W after 0.86/0.65/0.59/0.74. Halves 1–7 d after 0.74 / 0.85. Bands after 1–3/3–7/7–14: 120–85W 0.47/0.58/0.69 (n 91); 85–75W 0.86/0.60/0.81; 75–60W 0.95/0.91/1.11; E of 60W 0.70/0.98/1.01 (n 269). 1966–1987 after 1.14/0.77/0.80/1.05, before 0.75/0.87/0.85/0.99. EP Knox <750/<3 d pre 15/22.6=0.66, post 15/37.4=0.40; <1 d 1/5.6, 0/12.5. Audit: cycle88 ls3 null expected −3.9 to −4.5% on-grid; no flips; T25 jittered within rounding cell (clean).
- **Structures:** NULL UNITS CLUSTER (directional lagged anti-coupling; common-driver vs coupling; resolution-mismatched nulls)
- **Methods / data on box:** notes/cycle93: prereg.md (+addendum 1), a_audit.py (runs cycle88/ls3.py with cont|grid jitter), b_h358.py (WP Tokyo vs NA/EP, whole-day re-dating), c_relay.py (signed-lag cells after/before), c2_relay.py (longitude filters, halves, bands), d_knoxera.py (EP Knox by era)
- **Open / unexplained:** MJO conditioning (RMM data blocked); E-of-60W 1–3 d 0.69; pre-era weak asymmetry; gap-fraction shift in audit not fully explained; other gridded threads not audited.
- **Related:** E130,E129,E126,E127,E128,E125,E100,E101,E102,E085,E122, E132 (added E132), E133 (added E133), E134 (added E134), E135 (added E135), E136 (added E136), E137 (added E137), E138 (added E138), E139 (added E139), E140 (added E140)

### E132 | 2026-12-09 | T35.b, T35, T33, T27
- **Subject:** survivor follow-up of H35.9 (directional NA→EP genesis deficit) with an MJO-conditioned null; long shots: MJO state vs global M≥7 timing; solar activity vs MJO amplitude; active MJO vs within-basin genesis exclusion
- **Key findings (final):** OMI (PSL, 1991–2025) modulates EP genesis (LR 58.3/24 df, P 1e-4; Jun–Oct state ratios 0.46–1.72). NA west of 75°W (n 173), EP after L1–7: 68 obs vs 101.5 (no MJO, 0.67), 97.7 (MJO, 0.70, P 0.0025), 93.5 (fine GLM, 0.73); before 1.16/1.11/1.08. All NA 0.85/0.87; E of 75W 0.93/0.94. Post hoc: active-MJO NA genesis 0.87 vs weak 0.53. M≥7 (n 258) χ² 7.31/8 P 0.50. Sunspot vs annual OMI amplitude r −0.18 (P 0.46), DJF −0.25 (0.40). Knox <1,500 km/<3 d by MJO state: EP 0.94 vs 0.90; NA 0.41 (1 pair) vs 0.68.
- **Structures:** NULL CLUSTER SELECT (common-driver-conditioned null; directional lagged anti-coupling; external-clock nulls for quakes)
- **Methods / data on box:** notes/cycle94: omi.1x.txt, romi.1x.txt (PSL by curl), s1_mjo.py (OMI 9-state coding; Poisson GLM year+3 harmonics+state×season half; Poisson-simulated P; writes ep_days.csv with daily obs and fitted rates l0/lm), s1b_ls.py (fine GLM, amplitude split, lag profile, LS1, LS2 FFT-surrogate null), ls3_knox_mjo.py (within-season permutation Knox split by MJO state)
- **Open / unexplained:** Kelvin waves/CAG uncontrolled; weak-MJO concentration post hoc; Poisson P values ignore clustering; before-direction excess 1.1–1.2 recurring (n.s.); L+14 excess (displacement?).
- **Related:** E131,E130,E129,E126,E127,E128,E121,E122,E106,E107,E085, E133 (added E133), E134 (added E134), E138 (added E138), E139 (added E139)

### E133 | 2026-12-10 | T35.b, T35
- **Subject:** full held-out follow-up of survivor H35.9 (NA→EP directional genesis deficit) on 1966–1987 with OMI-ERA5; H35.10 held-out; Kelvin-wave conditioning; removal vs delay; long shots: Indochina and northern-Australia land-bridge analogues, westward displacement of EP genesis
- **Key findings (final):** OMI-ERA5 1991–2023 W75 after 61/89.9 = 0.68. Held-out 1966–1987 (n 78): after 42/50.3 = 0.84 (P 0.15), before 37/52.2 = 0.71 → not directional. H35.10: weak 0.76 vs active 0.88 (fails). Kelvin index (sd 5.23 W/m², eastward ~19 m/s) no EP genesis modulation (LR 3.2/6 df, P 0.78); W75 1979–2022 ratio 0.70/0.72/0.72 (no MJO/MJO/MJO+Kelvin). Removal: L1–7 105 vs 147.3, L8–21 273 vs 281.8, L22–35 262 vs 272.0. LS1 BoB after WP<135E 31/37.5 = 0.83 (P 0.20), control WP≥135E 0.99. LS2 SI 100–135E after Coral 31/41.2 = 0.75 (P 0.07; before 1.34) → MJO 0.83 (before 1.21). LS3 in-window EP lon +1.32° east (P 0.90).
- **Structures:** NULL UNITS SELECT (held-out era replication; directional vs symmetric anti-coupling; common driver manufacturing direction; era/office split at 1988)
- **Methods / data on box:** notes/cycle95: omi.era5.1x.txt (1940–2023), olr.day.mean.nc (PSL interp OLR, HDF5; read with h5py in .venv), s1.py (reusable run() GLM with arbitrary state columns, trigger filters, lag sets; vectorised Poisson sims), s3_kelvin.py (Kelvin filter → kelvin_100W.csv dn,kw,kv), s3b_ls2b.py, ls.py (IBTrACS daily-count GLM test(label,trig,target))
- **Open / unexplained:** pre-1988 symmetric deficit (H35.11: timing noise vs shared driver); why Kelvin index shows no modulation; OMI-ERA5 vs satellite OMI agreement; best-track genesis definition untested since E126.
- **Related:** E132,E131,E130,E129,E126,E127,E128,E085,E122,E123,E124, E134 (added E134), E136 (added E136), E137 (added E137), E138 (added E138), E139 (added E139), E173

### E134 | 2026-12-10 | T35, T35.a, T35.b, T15
- **Subject:** genesis-definition robustness of T35/T35.b (G0 first >=34 kt; G1 track start; G2 first TD/TS/HU/SD/SS; G3 first TS/HU/SS >=34 kt; G4 first >=64 kt); long shots: season 'Bath law' (top-two max-wind gap), basin-wide temporal regularity (time-rescaled CV), NA->EP dwell dose-response, pooled EP x NA(W75) 2 d exclusion
- **Key findings (final):** 1988–2025 after 1–7 d (W75 triggers): G0 59/96.8=0.61, G1 87/125.5=0.69, G2 84/123.7=0.68, G3 59/98.2=0.60, G4 12/26.7=0.45; before 1.09/1.13/1.10/1.07/0.81. Knox <750/<3 d NA 0.36/0.33/0.31/0.27, EP 0.40/0.45/0.50/0.40. G1 earlier than G0 by ~0.95 d. LS1 gap NA 18.33 vs 19.97 kt (P>= 0.80), EP 11.36 vs 12.24 (0.77). LS2 rescaled CV NA 0.884 vs 0.933 (P 0.045), EP 0.782 vs 0.942 (<3e-4); nonparametric null NA CV 1.402 vs 1.388, EP 0.848 vs 0.994, EP gaps<2 d 101/155.7=0.65 (both eras 0.62–0.67); EP gap histogram 0–4 d 0.64–0.80, 4–14 d 1.16–1.34; E of 105W 0–1 d 1/9.9. F1 EP |dt|<2 d near 0.50, far 0.91 (P 0.29). F2 EP x NA(W75) |dt|<2 d 70/86.3=0.81 (P 0.046), post-1988 0.85, pre 0.73. LS3 dwell high 0.56 (n 86) vs low 0.65 (n 99).
- **Structures:** NULL SPEC CLUSTER DUALITY (definition-robustness; conditional vs unconditional nulls; core+shell on time axis; method transfer from Bath)
- **Methods / data on box:** notes/cycle96: prereg.md (+addendum 1), s1.py (HURDAT2 full-track parser with status codes; gen() definitions; directional(); knox()), s2.py (LS1–LS3), s3_posthoc.py (distance-split pair counts, within-season perm), s4_posthoc.py (other-years climatology null for gaps), s5_posthoc.py (gap histograms), s6_follow.py (F1/F2; s6_follow.out has the masked-year bug for F1 1988–2025, fixed output in s6_follow_F1fixed.out)
- **Open / unexplained:** independent (non-NHC) genesis source; H35.12 EP 4–6 d gap shell (pacing?); H35.13 pooled two-basin 2 d exclusion; why NA lacks time-only regularity; Knox depth under unconditional nulls at matched windows.
- **Related:** E133,E132,E131,E130,E126,E127,E128,E108,E074,E075,E076,E125, E135 (added E135), E136 (added E136), E137 (added E137), E138 (added E138), E139 (added E139), E141 (added E141), E142 (added E142), E143 (added E143), E147 (added E147)

### E135 | 2026-12-10 | T36, T35.a, T35
- **Subject:** short-range exclusion of new sunspot groups near live groups in the RGO (1874–1976) and USAF/NOAA (1977–2016) catalogs; office change 1977 as natural experiment; long shots: nest shell, sympathetic cross-hemisphere emergence, same-day birth clustering, size-scaled core; DPD test attempted
- **Key findings (final):** 24,033 visible-disk emergences (|CMD|<=60). Shell ratios 0–3/3–6/6–10/10–20/20–40°: all 0.21 (127/615)/0.72/1.13/1.07/0.99; RGO 0.12/0.82/1.21/1.08/1.00 (1874–1925 0.12/0.87/1.27; 1926–1976 0.11/0.79/1.18); NOAA 0.43/0.49/0.96/1.04/0.97; RGO rounded to integer deg 0.16/0.80/1.20. Live >=300 MSH 0.04/0.51; <50 MSH 0.36/0.82. Within 4 spot radii: 50–300 MSH 0.30, >=300 0.62. Cross-hemisphere after/before 0.98 (0.93–1.03). Same-day birth fraction ratio N 1.00, S 0.99. Literature (E3): flux emergence >10x more likely inside existing ARs.
- **Structures:** NULL SPEC SELECT DUALITY (designation/merge-rule core; office natural experiment; core+shell shape; sublinear size scaling of exclusion)
- **Methods / data on box:** notes/cycle97: g1874–g2016.txt (MSFC Hathaway reformat; fixed columns: group id cols 13–20, last 9 numeric fields), parse.py → groups.npz (R: day since 1874-01-01, area, Carrington lon, lat, CMD; ep episode ids, 30 d gap), lsabc.py (run(sel, live_filter) shell ratios with same-date/latitude CMD-redraw null; LS-B; LS-C), follow.py (era split, rounding, size-scaled), prereg.md (+3 addenda)
- **Open / unexplained:** DPD (H36.1) data access; HMI objective patches (H36.2); actual grouping rules; RGO shell nests vs displaced merges; whether 1977 change is office rules vs SOON instrument resolution vs solar era.
- **Related:** E131,E130,E133,E127,E128,E129,E134,E125,E112,E113,E079,E106,E107, E136 (added E136), E137 (added E137), E138 (added E138), E140 (added E140), E141 (added E141), E142 (added E142), E143 (added E143), E144 (added E144), E147 (added E147), E162 (added E162)

### E136 | 2026-12-11 | T36, T35, T35.a
- **Subject:** H36.1 test: Debrecen DPD vs USAF/NOAA new-sunspot-group exclusion core on identical days (1977–2016); suffix-stripped control; era halves; renumbering diagnostic; long shots: Atlantic TC genesis core pre-satellite (1900–1965) vs satellite era; RGO 6–10° shell as nest births
- **Key findings (final):** matched 12,968 days, 0–3/3–6/6–10/10–20/20–40°: NOAA 77/181.2=0.43/0.50/0.96/1.03/0.97; DPD 15/383.3=0.04/0.37/0.94/1.09/1.03; DPD stripped 0.02/0.32/0.84/1.03/0.99. NOAA 1977–96 0.56/0.55/1.01; 1997–2016 0.14/0.37/0.84; DPD halves 0.02/0.33/0.98 and 0.06/0.43/0.89. NOAA 1977–96 core births 69/3,752, live group ends <=1 d after in 35% (RGO 16%). Atlantic Knox <750 km/<3 d: 1900–1965 4/11.8=0.34 (P 0.0035), 1966–2025 5/13.7=0.36; 1900–1965 <1,500 km 0.57. LS-3 recent-decay-within-5° share: RGO shell 0.468 (null 0.355) vs far 0.320 (0.254), raw 1.47, null-adjusted 1.32 vs 1.26.
- **Structures:** SPEC NULL SELECT (catalog-set core on identical days; renumbering; raw-vs-conditional null)
- **Methods / data on box:** notes/cycle98: gDPD1977–2016.txt (group lines: id, Up, Wp, U, W, B, L, LCM), dpd.py (prep/analyse engine for any catalog arrays; matched days; suffix strip), diag.py (core-birth timing/id diagnostics), ls2.py (reuses cycle88 knox()), ls3.py (recent-decay proximity with same-date null), prereg.md. Fetch: httpFetch with Range header in 250,000-byte chunks (new host honours Range).
- **Open / unexplained:** NOAA practice change ~1997; DPD merge rule vs NOAA-number dependence; shell position vs merge radius (H36.4); instrument vs rules.
- **Related:** E135,E131,E130,E126,E127,E133,E134,E128,E129, E137 (added E137), E138 (added E138), E139 (added E139), E140 (added E140), E141 (added E141), E142 (added E142), E143 (added E143), E144 (added E144), E147 (added E147), E160 (added E160)

### E137 | 2026-12-11 | T36, T37, T35, T35.a, T33
- **Subject:** documented report-merging rule (SPC hail, 16 km/15 min within county, Grenier & Halmstead 1986) as a test of "core = designation fingerprint"; tornado catalog core audit; T36 follow-ups H36.3 (renumbering), H36.4 (1° shell position), LS-B (abrupt NOAA step), LS-C (DPD absorption)
- **Key findings (final):** hail core (d<16 km, |dt|<15 min) / control (15–30 min): 1955–85 0.93; yearly 1980–84 0.99/0.85/1.11/0.96/0.76; 1985 0.18 (5/26.4), 1986 0.05 (4/62.6), 1987 0.25, 1988 0.00 (0/9.3), 1989 0.30, 1990–95 0.60/0.54/0.43/0.68/0.69/0.68, 1996 1.09, 1997–99 0.96–1.18, 2000–24 1.23–1.30; modern same-county 16–30 km <15 min 0.47–0.64. Tornado end->start <3 km core/shell(3–15 km) 0.37/0.81/1.03/1.04 (1950–72/73–89/90–06/07–23) with dt>0; with ties 1.15/1.24/1.20/1.08; same-minute <3 km 826 vs 175.3 exp (1950–72). Sunspot 1° crossings RGO 5°, NOAA77–96 7°, NOAA97–16 10°, DPD 9°; NOAA77–96 0–1° ratio 2.18 (23 births, 1978–1991); H36.3 continuation 12/69 vs 2/652; LS-B step logL 38.82 vs trend 43.05; LS-C 17/77 absent from DPD.
- **Structures:** SPEC NULL UNITS (documented designation rule -> dated core; resolution/tie artefact; exact permutation expectation)
- **Methods / data on box:** notes/cycle99: prereg.md (+addendum 1), s1.py (1° bin sunspot engine for RGO/NOAA/DPD, per-birth records in s1.pkl), s2.py (LS-B fits, LS-C, 0–1° diagnostics), torn.csv + s3_tornado.py (ordered pair end->start, within-date time permutation), s4_ties.py, hail.zip + s5_hail.py (date+state+county groups, exact expectation), s6_hail_yearly.py
- **Open / unexplained:** what ended the hail rule ~1996; wind catalog replication; staggered onset; 1950–72 tornado same-minute duplicates; NOAA 0–1° double listings (H36.5).
- **Related:** E136,E135,E131,E130,E133,E134,E126,E127,E121, E138 (added E138), E139 (added E139), E140 (added E140), E141 (added E141), E142 (added E142), E143 (added E143), E144 (added E144), E145 (added E145), E147 (added E147), E150 (added E150), E151 (added E151), E157 (added E157)

### E138 | 2026-12-11 | T37, T38, T33, T15, T36, T35.b
- **Subject:** H37.1 wind-catalog replication of the SPC 16 km/15 min merge-rule core; minute-rounding check; H37.2 state onset; ComCat/PDL association rule (16 s, ~100 km, cross-source only) as a designation fingerprint (LS2); held-out duplicate-shell test H38.1 (1975–1999); LS3 near-simultaneous big-event pairs; order (smaller-first) control
- **Key findings (final):** wind core/ctl 1980–83 377/386.1 vs 454/437.1 = 0.94; 1985–88 20/80.9 vs 561/511.7 = 0.23; 1989–95 0.40; 1997–2000 1.18; 2001–23 1.58; 2020–22 1.86–1.89. Minute%5 share wind 0.83–0.89 1975–95 no step; hail 0.79→0.75 (1984→85), 0.71→0.69 (1995→96). H37.2 hail CO/KS/OK/TX onset all 1985. ComCat M≥4.5 2000–25 (181,601 ev): R(<100) 250/409 = 0.61, R(100–200) 82/70 = 1.17, ratio 0.52; 0–50 km per 4 s 19,35,77,77,87,88,84,78; >1000 km flat ~150. Cross-network Δt<8 s: 50–100 km 0, 100–200 km 28 (2000–25) / 19 (1975–99, 15 |Δm|≤0.2). Q(Mbig≥6.5) 7/6→2.33, 8/5→3.20; Q(<5.5) 0.27/0.29. 15/15 Mbig≥6.5 near-simultaneous pairs smaller-first; smaller-first <5.5 16–32 s 211/273.
- **Structures:** SELECT SPEC NULL CLUSTER (documented merge rule replicated in second catalog; duplicate shell outside association radius; ramped vs stepped edges; detection-order asymmetry)
- **Methods / data on box:** notes/cycle100: prereg.md (+2 addenda), wind.zip, s1_wind.py (generic SPC engine; argv zip [ls1]), s2_comcat.py (ComCat pair engine), fetch_comcat.sh, glob_/old_/ci_YYYY.csv, s3–s8 post hoc/held-out scripts with .out files, s2.pkl
- **Open / unexplained:** 1996 end of SPC rule; partial 1989–95; exact edge position of duplicate shell (10-km bins); sub-event vs masking for big-event pairs; order asymmetry vs lag and Δm; impact on E121/E074–E076 (expected negligible).
- **Related:** E137,E136,E135,E121,E074,E075,E076,E130,E131,E132,E133,E134,E126,E127, E139 (added E139), E140 (added E140), E141 (added E141), E142 (added E142), E143 (added E143), E144 (added E144), E145 (added E145), E147 (added E147), E148 (added E148), E149 (added E149), E151 (added E151), E157 (added E157), E163 (added E163)

### E139 | 2026-12-12 | T38, T37, T33, T15, T35.b
- **Subject:** full follow-up of E138 survivors: H38.1 edge position of ComCat cross-network duplicate shell (10-km bins, 1975–2025), H38.2(b) position of small first events relative to Wells–Coppersmith rupture length, H38.3 magnitude scaling of the smaller-first (masking) timescale out to 1 h incl. S California; long shots LS-B/LS-C 'catalog arrow' (smaller-first) in SPC hail and wind 1996–2023
- **Key findings (final):** pooled cross-net Δt<16 s per 10 km 0–200: 7,0,2,1,1,0,0,0,0,0 | 8,8,21,7,7,5,4,1,3,1 (60–100 km 0; peak 120–130); shell 65 pairs, 40 involve gcmt/iscgem, 23 ak/us; leaks <50 km 1 + 10 (5 in 2020–25). P2 d≤L 0–8 s 12/15 (0.86 2000–25, 0.75 1975–99) vs 16–64 s 17/32 (0.45/0.67). P3 smaller-first T*: global 2000–25 4.5–5.0 128 s, 5–6 128 s, ≥6 64 s (share 0.93/0.94/0.95 at 0–32 s, 0.17–0.21 at 256–3600 s); 1975–99 all 128 s; ci 2.5–3.5 16 s, ≥4.5 8 s. Hail smaller-first 0.5505 (45,661/82,946) 0–15 min, 0.536 15–60; wind 0.501, 0.482. Registered verdicts: P1 inconclusive, P2 mixed, P3 fail, LS-B pass by 0.0005, LS-C inconclusive (null).
- **Structures:** SELECT NULL CLUSTER SPEC (association radius hole vs offset-set peak; opposing order processes masking vs triggering; underspecified registration)
- **Methods / data on box:** notes/cycle101: prereg.md (+addendum 1), s1.py (vectorised ComCat loader with depth/net and pairs(E,tmax) via k-offset loop; modes P1 P2 P3 LSB), s2_posthoc.py (leaks, ak split), s3_wind.py (LSB on wind), *.out, entry.md; data reused from notes/cycle100 (ComCat CSVs, wind.zip) and notes/cycle99/hail.zip
- **Open / unexplained:** offsets of associated origins (H38.1′); masking timescale separated from triggering (H38.3′); nature of small first events (H38.2); leak review status (H38.5); hail-specific order asymmetry (H37.4).
- **Related:** E138,E137,E121,E074,E075,E076,E130,E136,E131,E132,E133,E134, E140 (added E140), E141 (added E141), E142 (added E142), E143 (added E143), E144 (added E144), E147 (added E147), E148 (added E148), E149 (added E149), E151 (added E151), E173

### E140 | 2026-12-12 | T39 (new), T37, T38, T36, T05, T22
- **Subject:** NASA/JPL CNEOS fireball catalog (1,074 events; 888 located; 363 with speed + ECEF velocity vector): velocity-split local mean solar time (apex/antapex geometry), radiant-elevation integrity, entry-elevation distribution vs isotropic, impact-energy formula drift, stability of the noon/midnight 2nd harmonic across the late-2017 sensor change; post hoc speed vs vector-norm consistency
- **Key findings (final):** speed tertiles (cuts 15.37/19.6 km/s): slow A1 0.33 t1 18.4 h P 0.038; mid A1 0.45 t1 15.6 h P 0.0023; fast A1 0.18 t1 4.4 h P 0.38 (A2 0.40 t2 0.9 h P 0.008). Post-2018 (n 200): slow t1 18.1 h P 0.045, fast t1 8.2 P 0.84. Radiant below horizon 5/363 (−2.3, −18.8, −19.9, −40.6, −72.3°); entry elevation median 43.2° (quartiles 28.2/57.4), χ² ≈ 9.3/8 vs sin2e. log I = −1.4050 + 0.8858 log E; 10/1,074 beyond rounding, undated. 2nd harmonic pre-2018 A2 0.29 t2 11.2 h (n 573) vs post 0.32 t2 12.0 h (n 315); all 888 A2 0.29 t2 11.5 (= scipython.com). Speed vs ‖v‖: median diff 0.025 km/s; 8 > 0.5 km/s incl. 2018-12-18 13.6 vs 31.97. Verdicts: LS1 inconclusive, LS2 pass, LS2b pass, LS3 fail, LS4 pass, LS5 inconclusive.
- **Structures:** SPEC NULL SELECT (geometric prediction vs catalog fingerprint; documented sensor change as natural experiment; redundant fields as audit channel; circular harmonics)
- **Methods / data on box:** notes/cycle102: prereg.md (+addendum 1), fireball_all.json, fireball_velcomp.json (API with vel-comp=true), s1.py (local-time harmonics/Rayleigh, radiant elevation from ECEF, energy-law rounding audit), s2_posthoc.py (speed vs vector norm), s3_era.py (era split, post-2018 tertiles), *.out
- **Open / unexplained:** does having a listed speed depend on local time (selection, H39.1 follow-up); sign/frame errors in 5 below-horizon records (H39.3); partial revisions behind 8 speed/vector mismatches (H39.2); fast-tertile dawn peak at larger n; Brown 2002 coefficients from memory.
- **Related:** E137,E138,E139,E135,E136,E130,E131,E095,E080,E044,E053, E141 (added E141), E142 (added E142), E143 (added E143), E144 (added E144), E148 (added E148)

### E141 | 2026-12-12 | T39, T35.b, T37, T38, T22, T17
- **Subject:** full follow-up of H39.1 via CNEOS velocity directions vs Earth's apex (ECEF→ECI by GMST); geometry-preserving azimuth-randomized null; local-time selection of speed-bearing events; long shots: single-component repair of 5 impossible radiants, energy-threshold origin of the noon/midnight harmonic, apex-driven peak altitude, era dependence of apex excess
- **Key findings (final):** mean cos(motion, apex) slow +0.270, mid +0.199, fast −0.084 (date-shuffle null 0 ± 0.05; wrong GMST sign kills it; season-rotation is NOT a null, keeps +0.219). Azimuth null (site, time, elevation kept): slow +0.109 → excess +0.162 z 4.3; mid +0.113 z 3.1; fast −0.031 z −0.8. Bins 0–13/13–16/16–20/20–25/25+ excess +0.06/+0.20/+0.12/+0.03/−0.18. Eras v<19.6: pre-2018 +0.126, 2018+ +0.145. Speed fraction by local time 0.33/0.38/0.49/0.43 (χ² 12.2). No single flip/permutation repairs ≥4/5 bad radiants. A2 low/high energy 0.27/0.32. Peak alt slow 32.5, fast 35.3 km (P 0.03). Verdicts: F1, F2 inconclusive; F3 criterion not met; LS-A fail; LS-B fail; LS-C, LS-D inconclusive.
- **Structures:** NULL SELECT SPEC (confound-preserving null; geometric coupling between site/time and direction; frame rotations that cancel; focusing)
- **Methods / data on box:** notes/cycle103: prereg.md (+addendum 1), s1.py (apex cosine, GMST, Sun longitude, F3, LS-A op search, LS-B, LS-C), s2_controls.py (wrong-sign, date-shuffle, season-rotation), s3_aznull.py (local ENU frame, azimuth-randomized null — reusable for any direction test), s4_era_bins.py, derived.json, *.out, entry.md; data fireball_*.json copied from cycle102
- **Open / unexplained:** held-out test of H39.1/H39.4; afternoon over-representation of speed solutions (H39.5); uniform-azimuth null assumption; H39.2 archive access; 5 impossible radiants unexplained.
- **Related:** E140,E134,E137,E138,E139,E135,E136,E095,E080, E142 (added E142), E143 (added E143), E144 (added E144), E146 (added E146), E149 (added E149)


### E142 | 2026-12-13 | T39, T36, T37, T38, T35.b
- **Subject:** CNEOS speed-solution selection (H39.5): office-hours (UT/weekday), sensor longitude, moonlight, default-altitude fingerprint, AM/PM at matched Sun altitude; held-out check for H39.1 (no new events)
- **Key findings (final):** API unchanged (1,074; newest 2026-10-04 03:14:45). Speed frac by 45° lon sector 0.36/0.32/0.28/0.42/0.51/0.51/0.48/0.39 (P 1e-5); LT 6-h 0.33/0.38/0.50/0.43; UT harmonics LR 1.22 P 0.88; weekday 0.392 vs weekend 0.455; LT after lon+era LR 14.7 P 0.002; UT given LT P 0.83. Moon night hi/lo illum: n 148/137, speed 0.338/0.372, E median 5.62/4.90. Altitude x.0 share no-speed 0.541 (131/242) vs speed 0.347 (125/360), P 3.5e-6; 283 located no-speed events lack altitude; mode 37.0. AM vs PM by Sun alt band: 0.316/0.349, 0.316/0.621, 0.476/0.479, 0.346/0.445; PM coef +0.56 LR 13.1 P 0.0003 with logE. Verdicts: HO insufficient; LS1 fail; LS2 fail; LS3 fail; LS4 inconclusive; LS5 pass.
- **Structures:** SELECT SPEC NULL UNITS (selection tied to event property; maker-fingerprint test negative; value heaping)
- **Methods / data on box:** notes/cycle104: prereg.md (+addendum 1), fireball_velcomp_new.json, s1.py (IRLS logistic LR tests, Sun altitude, lunar illumination, altitude digit audit), s2_ls5.py (Sun-altitude-stratified AM/PM), *.out; venv /workspace/axiom-zero/.venv (numpy, scipy) recreated
- **Open / unexplained:** mechanism of PM excess (duration vs viewing geometry); evening vs morning twilight 0.62 vs 0.32; sensor longitudes; two-decimal altitudes (H39.6); held-out H39.1/H39.4.
- **Related:** E141,E140,E135,E136,E137,E138,E139,E134, E143 (added E143), E144 (added E144), E145 (added E145), E146 (added E146), E180


### E143 | 2026-12-13 | T39, T38, T37, T36
- **Subject:** full follow-up of H39.5′ (orbit-mediated selection of CNEOS velocity solutions) via site apex altitude at fixed local time; evening vs morning twilight speeds; long shots: meteor-shower component (IMO 2026 radiants, Sun-centred null), near-duplicate records (<1 h, <1000 km), one-event-at-a-time exclusion core (±15-d redraw null)
- **Key findings (final):** API unchanged (1,074; newest 2026-10-04). Apex coef overall −0.391 (LR 7.34, P 0.0068); at fixed 6-h LT +0.157 (P 0.54), 2-h +0.451 (P 0.22); LS5 PM +0.561 → +0.753 with apex (apex|PM P 0.40). Within-LT SD of sin(apex alt) 0.298; speed vs apex at fixed LT +2.44 ± 1.24 km/s. Twilight speed AM 19.8 (n 24) vs PM 16.5 (n 59), P 0.0047. Shower matches 1 vs null 1.18. Pairs <1 h: 3, all >8,000 km. |Δt|<24 h ratio 1.15, <6 h 0.98. Verdicts: F1 fail, F2 pass, LS-S fail, LS-D fail, LS-E fail.
- **Structures:** SELECT NULL (mediation test; confound-preserving Sun-centred null; transferred designation tests negative)
- **Methods / data on box:** notes/cycle105: prereg.md, fireball_velcomp.json, cal2026.pdf/.txt (IMO Table 5), s1.py (apex altitude, logistic LR, twilight speeds, shower matcher with Sun-centred null, duplicate pairs, Δt pair null), s2_posthoc.py (power check), *.out
- **Open / unexplained:** cause of PM selection (H39.7 terminator viewing geometry); A&A 2025 CNEOS error-dependency paper unread; 2023-10-26 STA candidate.
- **Related:** E142,E141,E140,E138,E139,E135,E136,E137,E134,E130, E144 (added E144), E145 (added E145), E146 (added E146), E180


### E144 | 2026-12-13 | T39, T40 (new), T38, T36, T37, T22
- **Subject:** CNEOS velocity-solution PM excess vs the A&A 2025 error paper (Peña-Asensio et al., arXiv:2508.01454) and four mechanisms (ocean cloud, sensor generation, marginal-solution admission, energy-format heaping); Vz-sign geometry; reporting-format change-points; transfer to ComCat Mw assignment vs UT/local time
- **Key findings (final):** API unchanged (1,074; newest 2026-10-04). Paper: 18 calibrated events; accuracy groups by date >2017.49 or E >0.45 kt; does not address velocity availability. PM coef pre-2018 +0.582 ± 0.200, 2018+ +0.528 ± 0.261; with 2012.56 step +0.647 (P 0.0001). Land AM/PM 0.463/0.534, ocean 0.321/0.426; PM×ocean +0.33 ± 0.35 (P 0.34). Alt x.0 among speed-bearing AM 0.322 / PM 0.365 (P 0.23); flagged 10/13 PM (P 0.13). Energy ".0" no-speed 0.137 vs speed 0.063 (P 0.0003) but within eras equal (1988–2004 0.28/0.29; 2012+ 0.04/0.04); formats shift 2→3 sig digits. Vz<0 N 0.697 / S 0.280 (diff 0.417 vs iso 0.525, az-null 0.502, z −2.1); radiant |β| median 21.6° (iso 30°). Change-points: alt listed 2005.00, energy ≥3 digits 2009.27, speed listed 2012.56. ComCat us 4.5–5.5 (n 167,056; Mw 0.146): LT|UT LR 26.8 P 2e-5, UT|LT P 0.065; declustered LT|UT P 0.017 (AM 0.2059, PM 0.2113); per-year 18/26 positive. Verdicts: LS1 fail, LS2 fail, LS3 fail, LS4 pass-void, LS5 fail, LS6 fail (not blind), LS7 fail (opposite).
- **Structures:** SELECT NULL UNITS (era/format confound = Simpson structure; staged reporting history; geometric anisotropy of ECEF components; local-time vs office-time discrimination)
- **Methods / data on box:** notes/cycle106: prereg.md (+addenda 1–2), fireball_velcomp.json, arxiv2508.01454.pdf + paper.txt, s1.py (LS1–LS5; reuses cycle104 loader), s2_posthoc.py, s3_digits.out, s4_changepoint.py (single-step binomial change-point, reusable for any catalog field), s5_era2012.py, s6_comcat.py (ComCat magType vs UT/LT harmonics), s7_comcat_posthoc.py (per-year signs, crude declustering), s8_ls5_posthoc.py (radiant dec and ecliptic latitude), *.out; global-land-mask installed in .venv
- **Open / unexplained:** mechanism of CNEOS PM excess (H39.7 terminator, H39.8 duration); why fields changed in 2005/2009/2012; ComCat LT effect vs clustering (T40, cf. E095); third catalog for H40.1.
- **Related:** E143,E142,E141,E140,E138,E139,E135,E136,E137,E130,E095,E080, E145 (added E145), E146 (added E146), E148 (added E148), E149 (added E149), E160 (added E160), E161 (added E161), E162 (added E162), E163 (added E163), E180

### E145 | 2026-12-14 | T40, T41 (new), T39, T38, T33, T22, T37
- **Subject:** T40 survivor follow-up: ComCat local-time dependence of Mw assignment with GK declustering and fine controls; mechanism long shots (detection artefact, land/ocean station noise, GCMT inclusion, Denver office clock); bold long shot on solar-time modulation of focal-mechanism mix (GCMT 1976–2020)
- **Key findings (final):** ComCat 181,601 events → GK mainshocks 75,510; analysis us 4.5–5.5 n 167,056 (decl 66,487). F1 decl LT|UT LR 13.7 P 0.0084, UT|LT P 0.038, PM−AM +0.0083; 3-h bins 0.179/0.182/0.169/0.182/0.191/0.184/0.186/0.185. Count chi2/df by M band 4.24/2.28/1.05/0.39. M≥5.0 decl P 0.035 (PM−AM +0.022); M<5.0 P 0.12. Land LR 8.9 P 0.063, ocean LR 5.2 P 0.27 (ocean PM−AM +0.016 > land +0.003). GCMT match 0.717, LT|UT P 0.081 (PM 0.724/AM 0.710); us Mw at M5–5.5 sources mwc/gcmt 5,926, mww/us 5,883, mwc/hrv 4,688. Denver|UT P 0.43. Era morning z (decl M5–5.5) +0.15/−2.53/+0.15/−1.87. Strata permutation z (03–09 h): −0.21 (cell×block×mag), −0.81, −1.54 (cell), −0.59, −1.79 (block); scaled-injection expectation −1.28/−2.14/−2.55/−1.72/−2.59. GCMT shallow Mw≥5.3 decl n 13,369, thrust 0.392; LT P 0.64, UT P 0.80. Verdicts: F1 pass; LS-A fail; LS-B fail; LS-C fail (and not independent); LS-D fail; LS-E fail.
- **Structures:** SELECT NULL CLUSTER (composition/Simpson; clustering inflation of periodic signals; provenance overlap between catalogs)
- **Methods / data on box:** notes/cycle107: prereg.md (+addendum 1), load.py (GK on cycle100 ComCat files), arrays.npz, s2_models.py (cell-FE logistic LR tests), s3_gcmt.py (ComCat–GCMT matching), gcmt_hit.npy, jan76_dec20.ndk (GCMT 1976–2020), s4_posthoc.py (magSource), s5_era.py, s6_concentration.py, s7_strata.py (within-strata permutation), s9_power.py / s9b_power_scaled.py (injected-pattern power check), s8_ls5_mech.py (GCMT ndk parser incl. T/N/P plunges, Mw, GK on GCMT), *.out
- **Open / unexplained:** why the 2007–13 and 2021–23 morning deficits; residual aftershocks vs processing (H40.4/H40.5); possible LT bias of mb; third catalog outside moment-tensor chain.
- **Related:** E144,E095,E130,E142,E143,E137,E138,E121,E080, E146 (added E146), E147 (added E147), E148 (added E148), E149 (added E149), E150 (added E150), E151 (added E151), E157 (added E157)

### E146 | 2026-12-14 | T41, T39, T06, T40
- **Subject:** validation of the T41 strata-fineness diagnostic (observed within-stratum z ÷ z under injected marginal effect) in simulated nested-strata catalogs; application to the CNEOS PM excess of velocity solutions; long shots: peak altitude as mediator of the PM excess (H39.8), compositional fall of the mammal BMR exponent at finer taxonomic strata
- **Key findings (final):** F1 sim (N 20,000; 5/50/500 strata; 100 worlds each): finest r W 1.00 (IQR 0.90–1.12), C1 0.01, C2 0.01 (C1 coarse 0.77, medium 0.38; C2 medium 0.92); small-N (888/60 strata) W 0.99, C 0.01. CNEOS (888 located; PM 0.458/AM 0.357, z 3.05): r era 1.06, ×sector 1.07, ×E tertile 1.18, ×|lat| 1.14 (power 0.82); stratified/marginal ratio 1.02, bootstrap 95% 0.62–2.12. LS3 (578, 2005+ with alt): alt coef −0.0447 ± 0.0092/km (P≈3e-7), speed share <25/25–32/32–40/≥40 km 0.804/0.724/0.612/0.447; PM coef 0.809 → 0.727 (10% shrink); heaped-alt PM +1.04 ± 0.32 vs non-heaped +0.35 ± 0.33 (post hoc). LS4 (638 spp., 24 orders/103 families/377 genera): pooled 0.7087, within-order 0.6988 ± 0.0094, family 0.7109 ± 0.0128, genus 0.7015 ± 0.0312 (bootstrap 0.587–0.805); dilution check 0.721 (range 0.3–0.6) vs 0.696 (≥0.6). Verdicts: F1 pass, F2 pass (point estimate), LS3 fail, LS4 fail (weak).
- **Structures:** SELECT NULL (pooled vs within-stratum / Simpson structure across domains; injection-calibrated ratio; provenance co-occurrence of catalog fields)
- **Methods / data on box:** notes/cycle108: prereg.md, s1_sim.py (zstat = analytic within-strata permutation z; zinj = marginal-difference injection; nested worlds — reusable for any binary label × binary covariate × strata), s2_cneos.py (F2, LS3, small-N sim), s3_kleiber_boot.py (taxonomic fixed-effects slopes, genus bootstrap, CNEOS ratio bootstrap), s4_alt_posthoc.py, fireball_velcomp.json (2026-12-14 fetch), *.out, entry.md; reuses notes/session_kleiber/bas_mammals_used.csv + gbif_orders.csv
- **Open / unexplained:** clustered-world validation (H41.1); unmeasured-strata blind spot; altitude–speed common cause in CNEOS processing; H39.9 heaped-altitude PM concentration; genus-level exponent precision.
- **Related:** E145,E144,E143,E142,E141,E130,E033,E034,E035,E038,E041,E042,E095,E080, E147 (added E147), E148 (added E148), E149 (added E149), E150 (added E150), E151 (added E151), E153 (added E153), E154 (added E154), E155 (added E155), E156, E157 (added E157), E160 (added E160), E161 (added E161), E179


### E147 | 2026-12-14 | T41, T35.a, T36, T35
- **Subject:** H41.1 clustered-world validation of the T41 strata diagnostic; long shot: onset exponent of exclusion cores (RMT-style g ~ r^β) as a mechanism discriminator across sunspot-group catalogs (DPD vs NOAA, matched days) and TC genesis (IBTrACS USA/any)
- **Key findings (final):** LS1 (200 worlds, N 20,000, 500 strata, Pareto 1.3 clusters): FPR marginal 0.300 / within-fine 0.060 / declustered 0.060; sd z 2.31/1.04/1.00; FP r median 0.61 (n 12). Post hoc: 20 strata FPR 0.108 (cap 50) / 0.200 (cap 2000), FP r 0.93/0.84; 500 strata 0.042/0.075; declustered 0.025–0.058. LS2 1° ratios NOAA 1.67,0.43,0.25,0.25,0.52,0.63,0.78,0.96; DPD 0.00,0.01,0.07,0.16,0.37,0.52,0.73,0.92; DPD β 3.33 (3.07–3.81), g0 0; NOAA g0 0.367 (misfit, spike+hole). LS3 TC USA ratios 0–1500 km 0.33,0.0,0.26,0.45,0.27,0.47,0.56,0.60,0.57,0.90,0.62,0.97,1.12,0.94,1.28; β 2.32 (1.23–418) inconclusive. Synthetic: β2 → 2.17; step+blur σ1 → 5.88.
- **Structures:** CLUSTER NULL SELECT (stratification as cluster fixed effect; exclusion-core shape; measurement blur turns rules smooth)
- **Methods / data on box:** notes/cycle109: prereg.md, onset.py (onset fit + bootstrap, reusable for any binned ratio curve), ls1_cluster_sim.py, ls1b_posthoc.py (clustered worlds; reuses cycle108 zstat/zinj), ls2_sunspot.py (cycle98 engine, 1° bins), ls3_tc.py (cycle89 knox2, 100-km bins; needs pandas in .venv, installed this cycle), *.out, *.npy, entry.md
- **Open / unexplained:** H41.2 (E095 sd ratio); H35.a-1 TC ramp width by era; linear synthetic case stopped silently; grouping-rule radii undocumented here.
- **Related:** E146,E145,E095,E137,E136,E135,E129,E128,E127,E126,E134,E110,E138,E139, E148 (added E148), E149 (added E149), E154 (added E154), E157 (added E157)


### E148 | 2026-12-15 | T41, T40, T22, T33
- **Subject:** one-mechanism test across separate threads: are lunar/time-of-day signals in ComCat (T22, T40) processing-completeness selection? H41.2 on E095 data; Mw source carrier; fixed-depth unification + land/ocean follow-up; tidal-noise detection
- **Key findings (final):** LS1 k=2 rotation-null sd D²/N: all 24,966 events 1.816 (mean 1.79, obs 4.91, cluster-p 0.065); GK mainshocks 15,718 (14,323 groups) 1.311 (k=1 1.411); shallow 1.35–1.46; deep 1.04–1.05. LS2 (us M5.0–5.5 decl n 14,960) LT|UT: any Mw P 0.035; us-Mw 0.077; gcmt 0.65; hrv 0.37; eras 2007–13+2021–23 (n 6,368): any 0.0027, us 0.021 (−0.035 morning), gcmt 0.57. LS3 fixed-depth share 0.441, LT|UT P 0.0096 (M<5 0.014, M≥5 0.47), peak 0.453 at 12–15 h. LS3b M<5 land P 0.098 vs ocean P 0.00076 (share 0.637; day 0.649 vs night 0.630). LS4 M4.5–4.7 fortnightly p 0.47.
- **Structures:** CLUSTER SELECT PERIOD NULL (residual clustering after GK; local-time dependence of processing fields; surface resemblance between Mw and depth LT effects)
- **Methods / data on box:** notes/cycle110: prereg.md, ls1.py (patches cycle57/cluster_null.py to report null sd), ls234.py (cycle107 arrays + depth/magSource re-read from cycle100 CSVs with row-match assert; generic lrtest(s,y) LT|UT logit), ls3b.py (uses cycle107 near.npy), *.out, entry.md
- **Open / unexplained:** H40.3 open-ocean fixed-depth LT dependence (station-longitude hypothesis, speculative); USGS Mw by magType; within-cell z for H41.2; LS4 premise (tidal noise amplitude) unchecked.
- **Related:** E095,E121,E138,E139,E140,E144,E145,E146,E147, E149 (added E149)


### E149 | 2026-12-15 | T40, T41
- **Subject:** is ComCat's local-time dependence (open-ocean fixed depth, USGS Mw) on the recording side? station-longitude proxies, station counts/gap, Mw-type carrier, placebo-calibrated proxy gain, split-half replication
- **Key findings (final):** open-ocean us M4.5–5.0 decl n 18,235 (fixed 0.637): nearest-land LT | UT+event LR 4.7 (P 0.32), event | UT+land 2.5 (median Δlon 5.6°, 4.4% ≥22.5°) — fail. Land-mean-30° proxy gain 25.9; random-cell placebo mean 4.78 sd 3.25 (150) p≤0.0066; map-displaced mean 6.67 max 20.86 (70) p 0.014; split-half even 8.83 vs 95% 10.45 (fail), odd 23.88 vs 14.46. Low-nst LT|UT P 0.38 (nst present 56.5%); high-gap P 0.67; corr(fixed, low nst) 0.209. Eras M5–5.5 n 6,368: mb P 0.0035 (+0.038 morning), mwb P 0.056 (202; 3 events 2021–23), mwc 0.58, mww 0.023 (−0.031).
- **Structures:** SELECT NULL (observer-side vs event-side clock; structured placebos widen nested-test nulls; year-localised processing effects)
- **Methods / data on box:** notes/cycle111: prereg.md, ls.py (loads cycle110 ls234 loader + nst/gap re-read; 1° land KD-tree nearest-land and 30° land-mean longitude; cmp() nested LT-proxy LR; base2 with cell size), placebo.py, placebo_null.py (random per-cell offsets), placebo_smooth.py (map-displaced real offset field — reusable smooth spatial null), halves.py, *.out, entry.md
- **Open / unexplained:** why odd years carry the land-mean gain; mww availability by era (W-phase thresholds); true station geometry by year; nst meaning across eras.
- **Related:** E148,E145,E144,E141,E146,E147,E138,E139,E095, E150 (added E150), E151 (added E151)

### E150 | 2026-12-15 | T42 (new), T41, T29, T06, T37
- **Subject:** urban scaling of CBP payroll across 872 US CBSAs (2021): composition across states (T41 diagnostic), size-window dependence, metro/micro designation step, firm-count vs firm-size decomposition
- **Key findings (final):** metros n 377: pooled β payroll 1.1498 ± 0.0152; state FE (364, 42 states) 1.1778 ± 0.0150; ratio (βw−1)/(βp−1) 1.19 (LS1 fail; suppression). Halves: low 1.029 ± 0.085, high 1.189 ± 0.024, one-sided P 0.036 (LS2 pass, underpowered). Overlap 57,683–203,875 (157 metro/153 micro): metro step in log10 payroll/pop +0.0827 ± 0.0229 (P 0.0003; cubic 0.078, state FE 0.069, matched 0.048) — mostly emp/pop +0.064, wage +0.018 (LS3 pass, survivor). β_est 1.018 ± 0.009, firm size 0.034 ± 0.008 (LS4 fail), β_emp 1.052, β_wage 0.098. Between-state slope 1.08 (unweighted)/0.96 (weighted). Bettencourt 2007 wages 1.12 [1.09,1.13] (verified).
- **Structures:** SCALE WINDOW SELECT (pooled vs within slope with suppression; administrative threshold fingerprint; window-dependent exponent)
- **Methods / data on box:** notes/cycle112: prereg.md, load.py (CBP 2021 MSA totals × PEP 2021 CBSA merge → rows.pkl), fit.py (ols() with HC1 + cluster SE; LS1–LS4), posthoc.py, fit.out, posthoc.out, cbp21msa.txt/.zip, cbsa_pop.csv. Census API now needs a key; use www2.census.gov flat files.
- **Open / unexplained:** H42.3 core-size vs CBP-coverage explanation of the metro step; 52 unmatched CBSAs; β_emp 1.05 vs Bettencourt 1.01; pandemic-year representativeness; GDP version.
- **Related:** E146,E145,E147,E148,E149,E112,E113,E137,E138,E139, E151 (added E151), E152 (added E152), E153 (added E153), E154 (added E154)

### E151 | 2026-12-16 | T42
- **Subject:** follow-up of the E150 metro/micro step (H42.3): urban-core size (2020 UA via land-part county assignment), BEA total employment coverage, CBP 2019 replication; long shots: core-population window flattening, 50,000 place-population bunching (census 2020 base, PEP 2023), estimate drift toward 50k, workplace vs residence exponent gap (BEA CAINC4)
- **Key findings (final):** overlap n 278: metro step 0.0849 ± 0.0241 → 0.0704 ± 0.0321 with log core (FU1 fail, ratio 0.83, weak power: dummy ≈ core≥50k). n 269: CBP emp/pop step 0.0652 ± 0.0178, BEA total emp/pop 0.0409 ± 0.0111 (FU2 fail, 0.63). 2019 payroll step 0.0864 ± 0.0220, P 8.5e-5 (FU3 pass). Window: on CBSA Δβ 0.107, on core Δβ 0.252 (LS-A fail). R(50k) base 1.10 (32/29) rank 9/33, 2023 0.79 rank 26/33 (LS-B fail); drift 7/43 vs 13/40, P 0.977 (LS-C fail). Metros n 301: β earnings-by-work 1.0928, personal income 1.0629, diff 0.0299 CI [0.0165, 0.0421] (LS-D fail vs 0.03). Post hoc: CBP payroll β 1.133 same sample; payroll on core 0.988 (reverse bound 1.100); core on CBSA 1.086; step in PI/pop 0.0165 ± 0.0103 vs earnings-by-work/pop 0.0678 ± 0.0172. Arcaute et al. 2015 (arXiv 1301.1674) boundary dependence = consensus context.
- **Structures:** SCALE SELECT WINDOW (unit-boundary mismatch: workplace vs residence; threshold fingerprint direction test; collinear dummy-vs-continuous design limit)
- **Methods / data on box:** notes/cycle113: prereg.md, fu.py (core assignment from UA–county land parts × ua2020.csv; BEA CAEMP25N county→CBSA via cbsa_pop.csv STCOU; CBP 2019 reader; ols HC1) → fu.out, fu.pkl; ls.py (post hoc core decomposition; place-threshold bunching R(T) with placebo thresholds; Fisher drift test) → ls.out; lsd.py (CAINC4 lines 10/35 by CBSA, bootstrap) → lsd.out; ua_county.txt, sub-est2023.csv. Large BEA/CBP zips re-downloadable from the URLs in E151 (deleted from box to keep the archive small).
- **Open / unexplained:** H42.5 in-commuting across CBSA boundaries (ACS county-to-county flows); LS-D with CAINC4 line 45 instead of line 10; 108 CBSAs without core; 2 metros with core <50k; delineation vintages (CT planning regions).
- **Related:** E150,E112,E113,E137,E138,E139,E145,E149,E146, E152 (added E152), E153 (added E153)

### E152 | 2026-12-16 | T42, T41
- **Subject:** H42.5 (metro/micro step = net cross-boundary commuting) tested with BEA CAINC4 line 42 adjustment for residence; unit-boundary differential (county vs CBSA exponents, work vs residence basis); gravity drain of micros; decay length vs commute budget; E150 suppression as commuting or price levels (state FE, MARPP); capital income and transfer exponents; processing fingerprint of BEA benchmark years
- **Key findings (final):** overlap n 269: step log10(NW/pop) 0.0687 ± 0.0175, log10(NR/pop) 0.0291 ± 0.0141; ratio 0.424 (boot 95% 0.071–0.664; FU-A fail vs 0.4). ADJ/NW metro coef −0.0992 ± 0.0259 (FU-B pass P 6.6e-5); mean ADJ/NW metros 0.010, micros 0.071. CBSA (301) β_NW 1.0950, β_NR 1.0942; county (939) β_NW 1.1801, β_NR 1.0794; cluster boot dNW [0.054, 0.119], dNR [−0.035, 0.003] (LS-1 pass). β DIR 1.0960 (LS-2 fail); β transfers 0.9691 [0.952, 0.985]. Micros n 439: ρ(ADJ/NW, log gravity) 0.395 (partial 0.379). Exp fit λ 32.1 km [13.2, 71.6] (LS-4 fail); binned drain <50 km 0.141 → 80–120 km 0.008. State FE ratios NW 1.207, NR 1.159, real NR 1.259 (LS-5, LS-7 fail); β RPP 0.0254 pooled, 0.0226 within. Near-metro micro drain 0.072 (1980) → 0.105 (2019), recession dips; largest jump 2016. BEA residence adjustment: JTW benchmarks 2001 and 2008, fixed 2008 ratios after 2009, IRS Form 1040 redistribution within CSA/MSA clusters (LAPI 2017 ch. VII).
- **Structures:** SCALE SELECT (unit-boundary × measurement-basis mismatch: exponent moves with unit only for work-basis quantities; accounting-identity split of event vs recording side; pooled-vs-within ratio >1 persisting)
- **Methods / data on box:** notes/cycle114: prereg.md (+3 addenda), run.py (CAINC4 by CBSA via cycle112/cbsa_pop.csv; FU-A/B, LS-1..3), rob.py (CBSA-cluster bootstrap; partial Spearman; exp decay fit), ls56.py (state FE within(); multi-year drain series), ls7.py (MARPP RPP), fua_boot.py, *.out, ls3.npy, lapi.txt (BEA methodology text), 2021_Gaz_cbsa_national.txt, MARPP_MSA_2008_2025.csv. CAINC4 zip deleted (URL in E152).
- **Open / unexplained:** LS-1 held-out (other years/countries); H42.6 residual residence step 0.029; E150 suppression cause; 2016 drain jump; Sci. Rep. 2021 authors.
- **Related:** E150, E151, E112, E113, E137, E138, E139, E145, E146, E147, E148, E149, E153 (added E153), E154 (added E154), E155 (added E155), E156

### E153 | 2026-12-16 | T42, T43 (new), T41, T06
- **Subject:** full follow-up of E152's LS-1 survivor (county-vs-CBSA exponent gap for workplace-basis earnings): held-out years, components, 1969–2025 time series, farm composition, within-CBSA slopes, census commuting comparison, procyclical CBSA exponent
- **Key findings (final):** fixed 2023 delineation, 309 metros/956 counties, pop = CAINC4 L20. dNW 2010 +0.1134 / 2019 +0.0999 / 2021 +0.0847; dNR +0.0043 / −0.0065 / −0.0142 (FU1 pass). 2021 d employment +0.057, L46 +0.024, L47 +0.004 (FU2 pass). Total dNW 1969–2025 ρ(year) 0.02 (LS-A fail); farm earnings (L12) carry annual jitter: sd ratio 0.267, corr −0.86 (LS-F pass). Nonfarm d 0.133 (1969) → 0.143 (2005) → 0.100 (2025). Work−residence differential 0.087 (1969) → 0.127 (2005) → 0.104 (2025); diff / census out-of-county share 0.436, 0.492, 0.450, 0.476 (1970–2000; r 0.96, n 4, partly circular). ACS GCT0805 2021–24: 23.5, 24.6, 25.3, 25.6% vs BEA-implied 23.2–23.7. Within-CBSA FE 2021 NW 1.239 [1.203, 1.272], NR 1.068 (LS-B inconclusive); 2009→2023 within nonfarm −0.0175, residence −0.0199 (LS-G fail). β_CBSA nonfarm 1.083 (2009) → 1.101 (2023); Δd shares 0.55 (LS-I fail). Hill top-200 ζ NW 1.087 vs NR 1.149, CI incl. 0 (LS-C fail). Benchmark-year jumps 1.7×/0.7× median (LS-D fail). Δβ_CBSA vs ΔUNRATE r −0.435 (P 0.0009; Spearman −0.38; block boot [−0.69, −0.08]) (LS-K pass by hair).
- **Structures:** SCALE SELECT / aggregation dependence (exponent moves with unit size only when numerator and denominator are not co-located); composition carries jitter (small rural component dominates year-to-year slope noise); common-mode trend vs basis-specific differential decomposition
- **Methods / data on box:** notes/cycle115: prereg.md + addenda 1–5, run.py (generic dfor(year, lines): county vs CBSA β for any CAINC4 line, fixed delineation, L20 pop), ls_bc.py (CBSA-FE within slopes + cluster bootstrap; Hill tails), jumps.py (leave-one-CBSA-out influence on annual changes), farm.py (nonfarm series, farm share), lsgh.py (within-slope change, core shares), lsi.py (parts(): β_CBSA/β_county by year), diffser.py → diff_series.npy (year, d_work_nf, d_res_nf, diff), lsk.py → beta_cbsa_nf.npy, UNRATE.csv, jtw.out, *.out. CAINC4/CAEMP25N csv+zip deleted (URLs in E153).
- **Open / unexplained:** H42.7 out of sample (ACS 2010/2019); H42.8 on independent data; mining/oil alternative to farm jitter; 2009–11 β_CBSA trough; 2000 census share 26.69% (computed) vs 26.6% (table); co-location speculation (T43).
- **Related:** E152, E151, E150, E146, E145, E147, E148, E149, E137, E138, E139, E112, E113, E154 (added E154), E155 (added E155), E156


### E154 | 2026-12-17 | T43, T42, T41
- **Subject:** T43 co-location speculation tested in Eurostat NUTS 1/2/3 (2021, 2019): within-country exponent drift d between levels for GDP (workplace), household disposable income (residence), deaths and births (residence), hospital beds and physicians (facility); age-share and commuting-ratio covariates; NUTS3 GDP superlinearity vs age structure
- **Key findings (final):** deaths d32 −0.0945 (SE 0.025; 2019 −0.0911) → −0.006 with log share65; births d32 +0.0792 (2019 +0.0878) → +0.008/+0.017; GDP d32 +0.023 (n.s.) unchanged by age; share65 gradient on log pop N3 −0.076 vs N2 +0.020. GDP−HHI d21 diff +0.030 SE 0.031 (15 ctry, underpowered). Beds d21 +0.090 (P 0.016), physicians +0.028 (n.s.). log(E_work/E_res) absorbs GDP d21 0.047→0.004 (gap n.s.). Age+working-age remove 42% of NUTS3 β_GDP−1 (1.113→1.065; CI −0.01–0.82). Correction: co-location criterion refuted; H43.1 = drift is the omitted-variable term of covariates with level-dependent population gradients.
- **Structures:** SCALE SELECT STRATA (exponent drift across nested unit levels = omitted-variable term; covariate gradient sign flip between levels; residence-based counts can drift)
- **Methods / data on box:** notes/cycle116: prereg.md (+addenda 1–3a), fetch.py (generic Eurostat JSON-stat get(ds, **filters) → {(geo,time): value}), run.py (country-FE β per NUTS level, cluster bootstrap with relabelled resampled countries), run2.py (covariate FE fits, NUTS1 by summing NUTS2 children), run3.py (generic fe/rows/countries/dboot helpers; LS-H/I/J), run4.py, *.out, eurostat.pkl (all tables fetched).
- **Open / unexplained:** US county deaths/births drift (H43.1 prediction); urban health vs age collinearity; beds catchment (H43.2); organism side (body temperature gradients by taxonomic level); NUTS3 household income absent.
- **Related:** E153, E152, E151, E150, E147, E146, E112, E113, E137, E155 (added E155), E156, E164 (added E164)

### E155 | 2026-12-17 | T43, T42, T06
- **Subject:** T43 out-of-sample tests across US Census PEP 2021–2023 (county→CBSA and all-counties→states), Clarke–Johnston 2025 vertebrates (BMR/MR + Tb across taxonomic levels), and Eurostat 2021 hospital beds; pure aggregation convexity / Herfindahl fragmentation artifact (H_β) and generator-scale diagnostic (θ)
- **Key findings (final):** US metro county→CBSA (387 CBSAs, 1,186 counties): 2023 deaths d=−0.0301 [−0.0466, −0.0121], +share65 removes only 14.1% (→−0.0259; 2021 32%, 2022 26%; LS-1a fail); births null (+0.0080, LS-1b fail); Δs65=−0.0087 n.s. (LS-1c fail); TOT_FEMALE +0.0044 & INTMIG>0 +0.0962 (86% retained after share65, LS-1d pass). Pure aggregation convexity (LS-3 pass): deterministic d_convex(β=1.15)=+0.0462 US / +0.0522 Eurostat (≈0.31–0.35(β−1), exact 0 at β=1, negative for β<1). Herfindahl generator-scale test (LS-3d pass): adding H_β collapses US deaths drift by 93% raw (θ=+0.73) and 74% after share65 (θ=+1.238 [+0.894, +1.621], d→+0.0067); INTMIG 46% (θ=+0.35). All 3,144 US counties→51 states (LS-5): rural inclusion recovers Δs65=−0.0460 (LS-5a pass) & raw deaths d=−0.0836 (matching Eurostat), yet share65 removes only 23.4% (→−0.0640, LS-5b fail; concavity −0.0278); births raw −0.0070 → −0.0351 after share65 (US rural age-adjusted mortality & fertility gradients). Organisms (LS-2): mammals n=507 |γΔs_Tb|≤0.001 (order/family) explains E146 stability (LS-2a pass); Reptilia n=155 within-genus d=+0.1171 [+0.0060, +0.2698] untouched by Tb (LS-2b fail, H43.3); Osteichthyes exposes 2nd OVB term s̄Δγ. Eurostat 2021 hospital beds d21=+0.0904 resists share65 (+0.0729) & commuting (+0.0718) (LS-4 pass, H43.2 survives).
- **Structures:** AGGREGATION CONVEXITY / HERFINDAHL FRAGMENTATION (summed power laws with β≠1 pull coarse β toward 1 via H_β(G)); TWO-TERM OVB DRIFT (γ̄Δs + s̄Δγ); SUMMATION VS LOG-DEMEANING ASYMMETRY (spatial aggregation vs taxonomic FE)
- **Methods / data on box:** notes/cycle117/: prereg.md (+Addendum 1), test1_us_pep.py, test2_organisms.py, test2b_ectotherms.py, test3_convexity.py, test3d_herfindahl.py, test4_beds.py, test5_allcounties_states.py, *.out, co-est2023-alldata.csv, cc-est2023-agesex-all.csv, entry.md.
- **Open / unexplained:** θ (Herfindahl generator-scale) for BEA workplace vs residence earnings (E152–E153); Reptilia +0.117 within-genus BMR jump by clade (H43.3); US all-counties→states deaths residual (−0.064) with income/poverty + H_β; H43.2 beds tertiary catchment.
- **Related:** E154, E153, E152, E146, E112, E113, E156, E157 (added E157)

### E156 | 2026-12-18 | T43, T42, T06, T29
- **Subject:** T43 survivor follow-ups (BEA CAINC4 θ, Eurostat 2021 beds H43.2, Reptilia BMR H43.3) & new long shots (US states deaths+income LS-2, T29×T43 Zipf-scaling duality LS-3)
- **Findings:** BEA CAINC4 2023 & 2000 (309 metro CBSAs, 956 counties): workplace earnings L35 d=+0.0829 yields θ=−0.404 [−0.833, −0.039] (2000: −0.193; NW −0.414; L50 −0.354; L72 −0.081; Region-FE −0.530), refuting fine-scale Herfindahl convexity as the E152–E153 step; Farm proprietors' income L71 (β_cty≈0) boundary control yields θ=+1.055 [+0.827, +1.302] (2000: +1.030). corr(H_β, log10 n)=−0.944 exposes collinearity & designation-selection confounding: US OMB commuting pulls suburban counties into rich metros (θ<0) vs Eurostat NUTS2 capital city-state singletons (GDP θ=+1.756 [+1.210, +2.371]; θ|n=+2.098). Eurostat 2021: share65 alone collapses deaths (−0.0909→−0.0048) & births (+0.0787→+0.0094); hospital beds (H43.2, NUTS2→NUTS1, d=+0.0904) fails direct core-vs-satellite test (core 4722 vs sat 4863, core>sat 29/67=43.3%, p=0.49). Reptilia BMR (n=155, H43.3): H43.3a non-Squamata fails (only 5/155 non-Squamata); instead splits into 80% Lizard-vs-Snake Simpson's paradox (+0.0845: snakes 15× heavier with lower intercept −3.035 vs −2.921; Lizards d=−0.0706) + within-Serpentes near-isometric slope 0.9963 vs pooled 0.7754 (d=+0.2210 [+0.1339, +0.4779], 7 genera, H43.4). US all-counties→states deaths (LS-2, 3,079 counties, 50 states): BEA pc_income + share65 + H_β cuts drift 72.1% (−0.0821→−0.0229 [−0.0507, +0.0043], θ=+1.032; narrow miss of 80% cutoff). T29×T43 duality (LS-3): exact theorem lim_{β→1} d_convex/(β−1) = α_Shannon (slope of log10 N_Shannon on log10 P_G) verified within ±0.017 across all 3 real partitions (LS-3a pass); continuum Zipf tail shift formula fails on all 3 real partitions & finite-sample synthetic Pareto split due to top-unit multiplicity/truncation (LS-3b fail).
- **Structures:** DESIGNATION-SELECTION CONFOUNDING OF θ (corr(H_β, log10 n)≈±0.95; OMB commuting vs EU city-states); EXACT SHANNON-ENTROPY CONVEXITY THEOREM (Hill number order-1 fragmentation exponent α_Shannon); FINITE-SAMPLE MULTIPLICITY BREAKDOWN OF CONTINUUM ZIPF FRAGMENTATION; LIZARD-VS-SNAKE SIMPSON'S PARADOX
- **Methods / data on box:** notes/cycle118/: prereg.md, CAINC4__ALL_AREAS_1969_2025.csv, fu1a_ls1_bea.py, fu1a_region_l72.py, fu1b_eurostat.py, fu2_reptilia.py, ls2_allcounties_income.py, ls3_zipf_duality.py, *.out, entry.md.
- **Open / unexplained:** H43.4 within-Serpentes 0.996 BMR slope (7 genera, primary-ref protocols or independent dataset); Eurostat raw +0.090 hospital beds drift (city-state NUTS2s?); US all-counties→states residual −0.023 deaths & −0.033 post-share65 births.
- **Related:** E155, E154, E153, E152, E146, E112, E113, E137, E138, E157 (added E157), E165 (added E165)

### E157 | 2026-12-18 | T43, T06, T13, T29
- **Subject:** H43.4 follow-up (within-Serpentes within-genus BMR slope 0.996, d=+0.221) across BAS Clarke–Johnston 2025, White et al. 2006 (original trial temperatures) and Dupoué et al. 2017 snake compilation; long shots: temperature heterogeneity (LS-1), within-species size-series slopes (LS-2), Eurostat beds single-NUTS2 NUTS1 units (LS-3), within-book vs pooled-corpus word Zipf (LS-4)
- **Findings:** BAS snakes reproduced: pooled 0.7754, within 0.9963, d=+0.2210 [+0.133,+0.468]; leave-one-row-out max change 0.034. White uncorrected snakes: within 0.9908, d=+0.1644. Dupoué adults (73 spp, 6 genera): pooled 0.7587, within 0.8437 [0.627,0.994], d=+0.0850 [−0.082,+0.256] → registered non-replication. Post hoc matched Dupoué rows (same species & mass as BAS, 41 rows): within 1.0624, d=+0.2951 → sample-composition dependence. Synthetic null on BAS design P(d≥0.221)≈0.001–0.009. Genus intercept vs genus mean logM corr: BAS snakes −0.458, Dupoué −0.140. Masticophis flagellum BAS 1200 mW vs Dupoué SMR ~11× lower mass-specifically (singleton, not driver). LS-1 fail (T adjustment raises d +0.026→+0.091 on cells); LS-2 median within-species 0.900, 2 species (fail/insufficient); LS-3 fail (beds d +0.0904→+0.1016); LS-4 fail (pooled − mean within ζ = +0.018 rank, −0.015 GI).
- **Structures:** WITHIN-GROUP VS POOLED SLOPE GAP AS GROUP-INTERCEPT/GROUP-SIZE COVARIANCE (shared algebra with T41 composition); SAMPLE-COMPOSITION DEPENDENCE OF WITHIN-GENUS SLOPES
- **Methods / data on box:** notes/cycle119/: prereg.md (+A1), dupoue_S1.csv/.docx, gillooly_si.pdf/.txt, pg*.txt, fu_bas_audit.py, fu_dupoue.py, fu_dupoue2.py, f3_white.py, white_genera.py, posthoc_rmr.py, posthoc_restricted.py, overlap.py, synth_d.py, boot_within.py, genus_intercepts.py, ls1_temperature.py, ls2_ontogenetic.py, ls3_beds.py, ls4_zipf_books.py, *.out, match_white.txt, entry.md
- **Open / unexplained:** H43.4′ genus-level snake slope variation (Vipera 0.63 to Liasis 1.43) — clade/foraging/state controls; Masticophis value source; Eurostat beds drift cause (PT/FI leverage).
- **Related:** E156, E155, E146, E029–E038, E145–E147, E065–E069, E112–E113, E137–E138, E165 (added E165)
### E158 | 2026-12-18 | T44, T04, T05, T24, T27, T28, T15, T35
- **Subject:** Four cross-archive long shots: 3-adic Collatz-like convergent harmonic locking & Gaussian phase-smearing law (T04×T05), Kepler spacing repulsion (T24×T28), Båth top-gap ratio (T15×T24×T13×T29), and 1D spectral rigidity Fano factor (T28×T27×T35)
- **Findings:** LS-2a slow 3-adic (5n+r)/3 fails (Φ_k≫1 washes out harmonics). LS-2b 3-adic (4n±1)/3 locks onto log_3(4) convergent k=42 (amp 4.04–4.42, 118–127× noise; overtones k=84, 126; unique cycle [1], 100% entry via {5,7,9}; continuous-threshold Markov walk 0.0255 = 1× noise). Zero-parameter Gaussian phase-smearing law exp(−2π²(mδ_k)²Var(b)) matches 1:4:9 decay slopes across P=12..36 within 4–11% (0.00352/0.01526/0.03227 vs 0.00396/0.01584/0.03564) and reproduces E061 Collatz 2^30→2^62 ratio to 0.12% (0.8518 vs 0.8528) → **H44.1 SURVIVOR**. LS-1 Kepler 3+ ⟨r̃⟩=0.657 [0.629,0.684] (confirmed 0.688) > GUE & renewal null, but within-system 4+ lag-1 r=−0.392 matches permutation null −0.423 (p=0.674) and radius–spacing coupling vanishes controlling mean_s (p=0.287). LS-3 Kepler 3+ Båth R=1.214 [0.996,1.482] = small-N lognormal symmetry trap (N=3 symmetric R=1, N=4 lognormal 1.302); US states cities R=2.111 [1.452,3.190] matches Pareto 2.0. LS-4 Fano F(L): Riemann 0.551→0.020; Atlantic TC 0.950→2.235 (super-Poisson L≥5); solar minima 0.511→0.024 indistinguishable from i.i.d. RW null (p=0.53–0.61).
- **Structures:** GAUSSIAN MOD-1 CHARACTERISTIC-FUNCTION DAMPING exp(−2π²s²) (unifies T04 Collatz decay & T05 Benford); BETWEEN-VS-WITHIN-SYSTEM SCALE HETEROGENEITY (T24×T41/T43); SMALL-N ORDER-STATISTIC SYMMETRY TRAP; RENEWAL CV² FLOOR IN FANO FACTOR
- **Methods / data on box:** notes/cycle120/: prereg.md, ls1_kepler_spacing.py, ls1.out, ls2_3adic.c, ls2_analyze.py, ls2.out, ls2b_4map.c, ls2b_analyze.py, ls2b.out, ls2b_diag.py, ls2c_narrow.c, ls2c_analyze.py, ls3_bath_gaps.py, ls3.out, ls4_rigidity.py, ls4.out, entry.md
- **Open / unexplained:** H44.1 out-of-sample third p-adic map & k=42→527 (Collatz 53→306) convergent jump at high P; quantitative model of small-n funnel prefactor A_k(0).
- **Related:** E061, E062, E098, E099, E106, E107, E111, E126, E129, E074–E076, E065–E069, E112–E113, E146, E154–E157, E159 (added E159), E160 (added E160), E161 (added E161), E163 (added E163), E167, E182
### E159 | 2026-12-19 | T44, T04, T05, T13, T15, T24, T28, T29, T35
- **Subject:** H44.1 full follow-up: complex Gaussian backward-convolution law across 5 p-adic maps (p=2,3,5,7), convergent jumps (k=53→256, k=42→527), exact prefactor A_k(P0) & signed phase drift; LS-1 Benford Gaussian vs Zipf cutoff; LS-2 global earthquake F(L)
- **Key findings (final):** Complex Gaussian backward-convolution propagator f̂_P(k)=f̂_{P0}(k)exp(−2πiδ̃_k(q_up/|μ|)ΔP−2π²δ̃_k²(Var(b)/P)ΔP) confirmed out-of-sample with zero free parameters across 5 maps: 5-adic (6n+r)/5 locks k=53 (c_obs/c_th=0.847) & jumps to k=256 (flat P=12–125); 7-adic (8n+r)/7 locks k=102,204,306; 2-adic (3n−1)/2 matches c_53 to 4.2% (0.958); 3-adic high-P confirms k=42→527 jump at P=350–500 (P*≈249); exact deterministic A_k(P0) solves E061 prefactor puzzle (pred/obs 0.93–1.11) & signed phase drift matches 0.92–1.02×; unbinned Collatz reveals k=306 (2.88) > k=53 (1.68) already at P=30. Naive gate-phasor P-C1 falsified. LS-1 Benford |c1| vs exp(−2π²σ²) separates lognormal US cities (1.22×) from sharp-cutoff Gutenberg words (72×) & bimodal Kepler radii (6.0×). LS-2 raw global quakes (N=181,683) F(L)=1.52→10.54 collapse to near-Poisson 1.04–1.22 after 30d/200km declustering.
- **Structures:** PERIOD SCALE POWER FLUCTUATION
- **Methods / data on box:** notes/cycle121/prereg.md, padic_big.c, exp1a.out, exp1b.out, analyze_1ab.py, exp1c_backward_conv.py, ls1_benford.py, ls2_quake_rigidity.py; datasets notes/cycle60/koi.csv, notes/cycle74/sub-est2023.csv, notes/cycle100/glob_*.csv, notes/cycle119/pg*.txt.
- **Open / unexplained:** H44.2 (4–15% c_obs/c_th shortfall: exact inverse-Gaussian cumulants + phase-locked real projection); Collatz k=306→665 jump at P~1000–2000; what sets small-n deterministic spectrum A_k(P0) from the p-adic cycle tree.
- **Related:** E158, E061, E062, E065, E074, E098, E111, E112, E126, E160 (added E160), E161 (added E161), E163 (added E163)
### E160 | 2026-12-19 | T44, T39, T08, T13, T15, T16, T18, T25, T36, T41
- **Subject:** Four cross-archive long shots: exact discrete renewal eigenvalue solving H44.2 & sub-quadratic overtones (T44); CNEOS heaped-altitude PM excess H39.9 across eras & RGO→NOAA 1976 sunspot-area rounding (T39×T36); time-reversal asymmetry across HadCET, LOD, 41 Gutenberg novels, and global earthquakes (T25×T18×T13×T15); genetic-code proteome-frequency & ±1 frameshift optimality (T08×T13)
- **Key findings (final):** LS-2 (T44): Rayleigh bias P2a failed, while exact discrete renewal eigenvalue (1−q)e^{−λ}+q e^{(L−1)λ+2πiδ̃_k}=1 solves E159's 4–15% shortfall with zero free parameters — matching 5-adic k=106 to 0.5% (0.1078 vs 0.1084 obs vs 0.1534 Gauss) & 2-adic k=106 to 1.6–3.7%, and predicting sub-quadratic overtone ratios 1:3.155:5.542 (5-adic) & 1:3.644:7.249 (2-adic) (H44.3 SURVIVOR). LS-4 (T39×T36): CNEOS heaped-altitude fraction rose slightly post-2017 (37.7%→46.2%, P4a-era failed), yet integer-heaped altitudes carry the PM velocity-solution excess in BOTH 2012.56–2017.99 (+1.82±0.62, p=0.0033) and 2018+ (+0.72±0.38, p=0.054), while non-heaped altitudes have no PM excess (+0.26±0.33, p=0.43; H39.9 SURVIVOR); RGO→NOAA 1976 splice collapses corrected sunspot-area H10 from 3.30 to 0.13 bits (f05: 0.202→0.999, 1997 null). LS-3 (T25×T18×T13×T15): HadCET daily temps break time-reversibility at 5.5σ (S_inc=+0.0061, τ_rev z=−4.54; falsifying Gaussian nulls), LOD is reversible (z=+0.32), 41 Gutenberg novels nearly symmetric (+0.0023, p=0.032, P3c failed), global quakes fail globally (+0.00065) due to spatial superposition but recover +0.0177 (z=+6.43) within 2°×2° cells. LS-1 (T08×T13): Swiss-Prot proteome-frequency Model B gain (Δz=−0.84) is mostly codon-degeneracy correlation (r=0.7135; AA-freq perm p=0.125 unweighted, 0.041 FH98); ±1 frameshift optimality (p=0.00024) is largely inherited from single-base layout (r=0.6977, linear resid z=−0.73).
- **Structures:** PERIOD SCALE SELECT NULL CLUSTER UNITS
- **Methods / data on box:** notes/cycle122/: prereg.md, ls1_genetic_freq.py, ls2_h44_2.py, ls3_time_rev.py, ls4_heaping.py, diag_posthoc.py, entry.md, update_archive.py; reuses notes/cycle2/gc_ms.py, cycle43/eopc04.txt, cycle62/cet_daily.txt, cycle97/g*.txt, cycle100/glob_*.csv, cycle102/fireball_all.json, cycle119/pg*.txt, cycle121/exp1a.out & exp1b.out.
- **Open / unexplained:** H44.3 high-N unbinned test of sub-quadratic overtone ratios (1:3.155:5.542 & 1:3.644:7.249) and 3-adic k=42 residual; H39.9 physical/pipeline origin of CNEOS integer-heaped altitudes (lat/lon rounding, energy, UT, velocity precision).
- **Related:** E159, E158, E146, E144, E136, E100, E081, E079, E074, E069, E020, E161 (added E161), E162 (added E162), E163 (added E163)
### E161 | 2026-12-19 | T44, T39, T45, T25, T15, T35, T36, T38, T41
- **Subject:** Full follow-ups of H44.3 (exact discrete renewal eigenvalue across 4 p-adic maps) & H39.9 (CNEOS heaped-altitude PM excess); scale/seasonal time-irreversibility across HadCET & geophysical oscillators (H46.2/H46.4); spatial superposition erasing of earthquake vs TC time-irreversibility (H46.3)
- **Key findings (final):** (1) T44 CONCLUDED: exact discrete renewal eigenvalue (1−q)e^{−λ}+q e^{(L−1)λ+2πiδ̃_k}=1 confirmed across 12/12 complex overtone modes on 5-adic, 2-adic (3n±1)/2, and 3-adic (4n±1)/3 (N=2e6/P): all 12 c_k within 1.6σ of exact, all 12 |ω_k| within 0.1–4.2% of exact, Gaussian rejected 4–19.5σ (5-adic c_159/c_53=5.645±0.339 vs exact 5.542 vs Gaussian 9.000; 2-adic 7.330/7.216 vs exact 7.249); 3-adic k=42 E160 anomaly resolved as MC noise (0.904× exact, −1.6σ). (2) T39 H39.9: CNEOS heaped-altitude PM excess survives UT, energy, lat, alt & weekend controls (β_PM=+0.988±0.321, p=0.0021; sin_LT p=0.0085), extends to .5-km heaping (alt%0.5==0 N=238: vel 58%, PM−AM +23.5 pp vs non-0.5-heaped N=186: vel 83%, +3.4 pp, p=0.70; .9 depleted 5/424), pooled interaction underpowered p=0.10. (3) T45/T25 H46.4 SURVIVOR: HadCET daily S_inc peaks at 1d (+5.3σ), shows no seasonal DJF−JJA contrast (p=0.62), and is ZERO in 1772–1919 (−0.00022) before jumping to +0.015 in 1920–2026 (+7.7σ), while τ_rev stays stationary (−0.025) across all 254 years (not warming or rounding); monthly sunspots (−1.83σ S_inc, −2.90σ τ_rev) & Niño 3.4 (+2.85σ τ_rev) miss |z|>3. (4) T15×T35 H46.3: spatial superposition monotonically erases global M≥5.0 earthquake Omori A_gap from +0.0415 (+11.9σ at 0.25°) to +0.0044 (+1.89σ global; declustered |z|≤0.62 at all 9 scales), while Atlantic/NE Pacific TC genesis is strictly time-symmetric (|z|≤1.63).
- **Structures:** DISCRETE RENEWAL TRANSFER-OPERATOR EIGENVALUE (T44); HALF-INTEGER HEAPING & PRECISION FINGERPRINT (T39×T36); NON-STATIONARY S_INC vs STATIONARY TAU_REV SPLIT (T25×T45); SPATIAL SUPERPOSITION ERASING OF EXCITATORY vs REPULSIVE POINT-PROCESS IRREVERSIBILITY (T15×T35)
- **Methods / data on box:** notes/cycle123/: prereg.md, fireball_live_20261219.json, fu1_h44_3.py, fu1_raw.out, fu2_h39_9.py, ls3_timerev_scale.py, ls4_superpos.py, diag_posthoc.py, entry.md, update_archive.py
- **Open / unexplained:** H46.4 cause of HadCET ~1920 S_inc jump (Time-of-Observation Bias vs 20th-century synoptic shift); CNEOS .9 altitude deficit (5/424) & sensor metadata; minor 3-adic k=42 −1.6σ offset at P>160.
- **Related:** E158, E159, E160, E144, E146, E100, E074, E126, E138, E061, E162 (added E162), E163 (added E163), E168, E169, E170, E171, E172, E174
### E162 | 2026-12-20 | T45, T25, T04, T10, T35.a, T36, T15, T38, T39
- **Subject:** Full follow-up of H46.4 (HadCET ~1920 S_inc jump vs 270-yr Stockholm series & HadCET Tmax/Tmin decomposition); time-reversal asymmetry in primes, Riemann zeros & Collatz 3n±1 (H45.2); sunspot-group emergence & earthquake multivariate irreversibility (H45.3/H45.4); CNEOS .9-km deficit unit-conversion test (H39.10)
- **Key findings (final):** (1) T45/H46.4 SOLVED: 270-yr Stockholm daily temperature (1756–2026, N=98,969) is completely stationary across 1920 (S_inc +0.00855 → +0.00718, Δ=−0.00137, z=−0.55; τ_rev −0.0466 → −0.0510, z=−0.29), refuting a European synoptic shift; HadCET's jump is localized to Tmin flipping from −0.0156 (−5.65σ, 1878–1919) to +0.0062 (+3.66σ, 1920–2026; Δ=+0.0218, +6.73σ), accompanied by a Tmax–Tmin lag cross-correlation shift (+0.171 → +0.290) and post-1940 DJF/JJA contrast; reversible AR(1)+diurnal simulation proves asymmetric thermometer reset hours break T-symmetry (S=−0.050 before min vs +0.046 after min). (2) T45×T04×T10 H45.2 CONFIRMED: raw prime gaps (p≤10^7, +1.68σ) & Odlyzko zeta zeros (N=10^5, +0.60σ) are time-symmetric, while raw Collatz 3n+1 τ(n) (N=9e5) has S_inc=+0.00132 (+5.07σ), τ_rev=+0.193 (+7.37σ) and flips sign under 3n−1 (S_inc=−0.00493 −18.89σ, τ_rev=−0.291 −13.13σ) via parity-coalescence mirroring (even→odd ties 61%/35% vs 37%/62%); continuous detrending of tied discrete series injects −f_0/2 bias. (3) T45×T36 H45.3a FALSIFIED: disk-interior sunspot emergence (|CMD|<60°, N=23,887) is time-symmetric (|z|≤1.10 at 3°–30°; raw +9.5σ at 60° is east-limb rotation). (4) T45×T15 H45.3b→H45.4 SURVIVOR: raw M≥5.0 earthquake S_inc(M)=−0.0183 (−5.40σ at 0.25°, persists at M≥5.5 −3.59σ) is monotonically erased by superposition (τ_rev(M) & local A_dist null), while one-sided larger-preceding declustering injects +8.19σ at 5°. (5) T39 H39.10 FALSIFIED: all 12 standard unit conversions fail to match CNEOS's .9-km deficit (5/424; persists in vel=True 4/154, p=1.2e-4).
- **Structures:** RESET-BOUNDARY TIME-REVERSAL SYMMETRY BREAKING (T25×T45); PARITY-COALESCENCE MIRRORING IN 3n±1 (T04×T45); DISCRETE-TIE DETRENDING & ONE-SIDED DECLUSTERING IRREVERSIBILITY BIASES (T45×T10×T15); EAST-LIMB ROTATION VISIBILITY ARTIFACT (T36×T45)
- **Methods / data on box:** notes/cycle124/: prereg.md, hadcet_mean.txt, hadcet_max.txt, hadcet_min.txt, stockholm_daily.csv, fu1_h46_4.py, ls1_arith_timerev.py, ls23_tests.py, ls2b_eq_full.py, entry.md, update_archive.py
- **Open / unexplained:** H45.4 STAI vs. physical magnitude decay in local earthquake S_inc(M); individual UK station 21:00→09:00 switch dates in Parker & Horton (2005); why HadCET Tmin τ_rev stayed +0.059 in 1878–1919 while S_inc was −0.0156.
- **Related:** E160, E161, E046, E061, E043, E058, E135, E126, E100, E144, E163 (added E163), E164 (added E164), E165 (added E165), E166 (added E166), E168, E176
### E163 | 2026-12-20 | T45, T15, T38, T04, T44, T13, T39
- **Subject:** Full follow-up of H45.4 (earthquake local S_inc(M) via ETAS+STAI simulation, lag/N stratification, and 1975–1999 held-out ComCat); exact n→−n 2-adic conjugation theorem across Syracuse maps (LS-1); syntactic Zipf log-rank non-equilibrium probability current in 41 Gutenberg novels (LS-2); CNEOS .9-km deficit altitude/era stratification (LS-3)
- **Key findings (final):** (1) T45/H45.4 SOLVED: local M≥5.0 earthquake S_inc(M)<0 (full 2000–25: −0.0244 −7.66σ; stationary 2005–25: −0.0173 −4.88σ) is neither physical magnitude decay (post-mainshock M≥6.5 pairs null) nor primarily STAI, but exact i.i.d.-GR ETAS causal fertility–lag coupling (<1h −0.13, >7d +0.04, exact 0 at T=260 yr, −0.022 under finite T=26 yr censoring; verified by stationary 2005–25 ComCat flipping to +0.0131 +3.13σ at >7d and +0.0145 +3.31σ at >30d) plus ComCat secular magnitude-scale drift (1975–99 +17.6σ → held-out overall +0.0042 n.s. & >30d +0.0317 +7.74σ; 2000–25 −12.0σ from 2000–04→2005–25 frac(M≤5.1) jump 0.300→0.435). (2) T45×T04×T44 LS-1 CONFIRMED: exact 2-adic conjugation T_{a,b}(−n)=−T_{a,−b}(n) yields S(+b)+S(−b)=0.00e+00 & τ_rev(+b)+τ_rev(−b)=0.00e+00 on Z/2^14Z for all 6 pairs (a∈{3,5,7}, b∈{1,5}, incl. sign-inverted 5n±5); finite-horizon V_20 gives |S−/S+|=0.985 for 3n±1, proving E162's 3.7× ratio was a stopping-time boundary effect. (3) T45×T13 LS-2 SIGN FALSIFIED → DISCOVERY: 41 Gutenberg novels have S_inc(log r)=−0.00967 (t=−9.99, p=2.0e-12), skew=+0.070 (41/41), τ_rev=−0.122 (41/41), oscillating (−,+,−,0) at L=1,2,3,5; Markov-1 reproduces 99.1% of S_inc & 94.8% of τ_rev; removing ONLY rank-1 'the' flips S to +0.00662, exposing an exact conserved 3-tier probability current J=+92,191 (Mid→Low→High→Mid). (4) T39 LS-3 PASSED: CNEOS .9-km deficit (5/424) persists across all 3 altitude bands & 3 eras (and pre-2012.56 4/178), with .9 vs .1 p=0.0025 & vs .8 p=0.0015.
- **Structures:** CAUSAL MARK–WAITING-TIME COUPLING + FINITE-WINDOW CENSORING (T15×T45); EXACT n→−n 2-ADIC CONJUGATION (T04×T44×T45); NON-EQUILIBRIUM 3-STATE MARKOV PROBABILITY CURRENT IN LANGUAGE (T13×T45); ASYMMETRIC .9→.0 PIPELINE ROUNDING (T39)
- **Methods / data on box:** notes/cycle125/: prereg.md, fu1_h45_4_eq.py, fu1_diag.py, ls123.py, ls2_verify.py, entry.md, update_archive.py
- **Open / unexplained:** H45.5 cross-linguistic Zipf probability current in article-free vs post-nominal article languages; exact cause of ComCat's 2004→2005 frac(M≤5.1) jump; upstream CNEOS sensor code behind .9→.0.
- **Related:** E160, E161, E162, E158, E159, E046, E065, E126, E138, E144, E164 (added E164), E165 (added E165), E166 (added E166), E169, E170
### E164 | 2026-12-20 | T45, T13, T08, T24, T15, T35, T43
- **Subject:** Three cross-archive long shots — (LS-1 / H45.5) cross-linguistic Zipf log-rank probability current across 9 language groups + Python code + morphological counterfactuals; (LS-2 / H45.6 SURVIVOR) 5'→3' codon-usage & amino-acid rank probability current in 4,156 E. coli K-12 RefSeq genes; (LS-3) spatial mirror of ETAS fertility–lag coupling in Kepler multi-planet radial radii & orbital gaps
- **Key findings (final):** (1) H45.5 SOLVED (Morphological Rank-Inversion Law): English (40 novels, S=−0.0093, J/N=+0.0161) is the ONLY negative-current language among 9 tested; fr (+0.0132), es (+0.0305, Don Quijote z=+44.4, J/N=−0.0390), sv (+0.0071), pl (+0.0064), ru (+0.0056), clean Latin prose (+0.0126) & verse (+0.0083), fi (+0.0097), and Python code (+0.0200, z=+25.9, J/N=−0.0156) are all positive; collapsing inflected articles→<ART> flips J/N & τ in es/fr/de (de 6/6<0, J/N=+0.0146; fr J/N=+0.0113), while 4-splitting English 'the' flips English across all 4 metrics (S −0.0093→+0.0062, J/N +0.0161→−0.0157). (2) H45.6 SURVIVOR (needs full follow-up): E. coli K-12 internal CDS (4,156 genes) have S_inc=+0.00324 (+7.35σ; gene t=+10.55, p=1.1e-25) & conserved 3-tier current J10=−3215, surviving within-gene synonymous shuffle at z_syn=+13.34 (full) and +10.98 / J10 z_syn=−12.73 (interior, stripping 30 N-term + 10 C-term codons); lag-1 concentrated (L=2 drops to +2.07), driven by G|G (0.930) & A|G (0.929) depletion vs G|C (+22.3%) enrichment, and 4.4× stronger in top-20% optimal-codon genes (+0.00477 vs +0.00108); Frame +1 null (−1.60σ). (3) LS-3 DISCONFIRMED: Kepler overall S_inc(R)=+0.174 (+11.5σ); raw wide-vs-tight ΔS=+0.141 (p=1.9e-4) collapses after within-system detrending (b_within=+0.211 vs b_pooled=+0.230), exposing symmetric mutual-Hill exclusion (Spearman(log P2/P1, r_tilde_1)=+0.183 vs r_tilde_2=+0.142; borderline residual ΔS=−0.073 p=0.074 CONF+CAND, −0.103 p=0.045 CONFIRMED).
- **Structures:** MORPHOLOGICAL RANK-INVERSION IN 3-STATE SYNTACTIC CURRENTS (T13×T45); RIBOSOMAL 5'→3' SYNONYMOUS CODON-PAIR PROBABILITY CURRENT (T08×T13×T45); MONOTONE-TREND STEP-WIDTH ARTIFACT & SYMMETRIC MUTUAL-HILL EXCLUSION (T24×T15×T35×T43×T45)
- **Methods / data on box:** notes/cycle126/: prereg.md, ls1_typology.py, ls1_counterfactual.py, ls2_ecoli_codons.py, ls2_diag.py, ls3_kepler_radial.py, ls3_diag.py, ls3_within.py, entry.md, update_archive.py, data/ecoli_cds.fna, data/books/
- **Open / unexplained:** H45.6 full follow-up — 3–1 junction-dinucleotide-preserving synonymous shuffle & cross-kingdom test (B. subtilis, S. cerevisiae, H. sapiens, archaeon); residual +0.0128 in collapsed Spanish; borderline detrended Kepler negative residual.
- **Related:** E163, E162, E065, E020, E098, E126, E154, E165 (added E165), E166 (added E166)
### E165 | 2026-12-21 | T45, T08, T13, T24, T43, T04, T44
- **Subject:** H45.6 full follow-up across 6 genomes in all 3 domains of life (exact 3–1 dinucleotide & 2–3–1/3–1–2 trinucleotide nulls) + three new bold long shots: (LS-1) J.S. Bach 370 chorales voice-leading currents & octave-unfolding rank shift; (LS-2) Kepler outer-pair (P1>20d) & mutual-SNR-safe within-system size-ordering; (LS-3) Gauss continued-fraction map reversible coarse-graining & perturbation phase transition
- **Key findings (final):** (1) H45.6 RESOLVED/REFINED: Exact 3–1 dinucleotide-preserving synonymous shuffle explains 93.3% of E. coli S_inc (z_31=+0.95) and 95.9% of human J10 (CpG O/E=0.357, S_31=+0.00735 overshoots obs +0.00652), yet genuine beyond-3–1 and beyond-trinucleotide codon-pair irreversibility survives across all 3 domains (M. jannaschii z_S_tri=-4.59, z_J_tri=+4.30; H. volcanii z_S_tri=-5.82, z_tau_tri=-9.99; E. coli z_J_31=-4.94); prokaryotic Same-AA homodipeptides have S=+0.057 (E. coli, Glu GAA→GAG 1814 vs 349, z=+31.50, avoiding internal Shine-Dalgarno GAGG) and +0.020 (M. jannaschii, +12.55σ) vs human -0.0058. (2) LS-1 (Bach 370 chorales): orthogonal voice duality — upper voices carry pitch-height asymmetry (S_pitch -9.0σ to -10.5σ, Bass -0.25σ), while key-transposed scale-degree rank shows Bass monotonic descent (S=-5.78σ, Soprano 0σ) vs Soprano cyclic circulation (J10=+5.30σ, tau=-4.78σ; Alto tau=-9.54σ); octave-unfolding PC→MIDI shifts Soprano S (Wilcoxon p=2.2e-5) & flips Bass tau (-2.66σ→+4.05σ); Major vs Minor null (p>0.2). (3) LS-2 (Kepler): beyond P1>20d + mutual-SNR>=15, small planets (R<=4 Re, n=58) flatten completely (med R2/R1=1.007, S=+0.13σ, b=+0.058 n.s.), while outer +0.18 slope is driven solely by outer gas giants (>4 Re, 21 inner-small/outer-giant vs 12 reversed). (4) LS-3 (Gauss map): exact analytical S(x)=+0.03019 matches 80k-step numerics (+0.03044, +17.2σ, +0.14σ diff) while digits a_n are exactly reversible (z=-0.08, J10 z=+0.03); T_eps={(1+eps)/x} breaks digit reversibility at eps=+0.05 (+5.4σ)/+0.10 (+11.1σ) and traps orbits in a period-2 involution band (c,1) for eps<0.
- **Structures:** TWO-COMPONENT CODON-PAIR IRREVERSIBILITY (3–1 DINUCLEOTIDES + BEYOND-TRINUCLEOTIDE / SHINE-DALGARNO AVOIDANCE) (T08×T13×T45); ORTHOGONAL PITCH-HEIGHT VS SCALE-DEGREE VOICE DUALITY & OCTAVE-UNFOLDING RANK SHIFT (T13×T45); PHOTOEVAPORATION/GIANT-PLANET REGIME SPLIT IN EXOPLANET SIZE-ORDERING (T24×T43×T45); CODIMENSION-1 REVERSIBLE COARSE-GRAINING & INVOLUTION PHASE TRANSITION IN GAUSS MAP (T04×T44×T45)
- **Methods / data on box:** notes/cycle127/: prereg.md, fu1_cross_kingdom.py, fu1_diag.py, ls1_bach.py, ls2_kepler_snr.py, ls3_gauss_map.py, ls12_diag.py, entry.md, update_archive.py, data/{bsubtilis_cds.fna, scerevisiae_cds.fna, mjannaschii_cds.fna, hvolcanii_cds.fna, hsapiens_ccds.fna, bach370/}
- **Open / unexplained:** 4-mer Shine-Dalgarno masking test in E. coli / M. jannaschii / H. volcanii to isolate pure translational codon-pair kinetics; TESS/RV test of flat outer sub-Neptunes; Palestrina/non-Western test of Bach voice duality.
- **Related:** E164, E163, E162, E156, E157, E166 (added E166), E167

### E166 | 2026-12-21 | T45, T04, T05, T08, T13, T38, T39, T44
- **Subject:** Full follow-ups of H45.8 (Nakada α-continued fractions & Lüroth map) and H45.7 (300 pre-tonal JRP Renaissance 4-voice polyphonic works vs Bach 370 chorales), H45.6 Shine-Dalgarno closure (non-SD *B. thetaiotaomicron* & 4-mer SD masking), plus two new cross-archive long shots: (LS-2) prime gaps vs mod-q residue topological winding currents; (LS-3) CNEOS fireballs vs ComCat earthquakes univariate vs bivariate (M, Δt) arrow of time
- **Key findings:**
  - **FU-1 (H45.8 RESOLVED & GENERALIZED):** Nakada α-CF (N=100k, prec=650) digits a_n strictly reversible ONLY at α=1 (S=-0.00020, z=-0.14, χ²=18.5, df=28) and strongly irreversible at every α<1 (α=0.50: J10=-8.62σ; α=0.618: J10=+8.94σ sign flip; α=0.75: J10=+91.43σ, χ²=13,400.8, forbidden 1→8+ 0 vs 3,890; α=0.85: 0 vs 6,208; α=0.95: J10=+13.34σ). Lüroth map exact analytical S(x)=-0.11897272 matches observed -0.119058 (z=-75.22, z_vs_exact=-0.06) while i.i.d. digits a_n are reversible (z=+0.02, χ²=19.7).
  - **FU-2 (H45.7 RESOLVED & REFINED):** 300 4-voice JRP Renaissance works (Josquin+Dufay, N=83,249 Bass transitions) show melodic Bass S_pitch=-0.02050 (-12.57σ, matching upper voices -12.3σ to -24.1σ) vs Bach's flat harmonic Bass (-0.00076, -0.23σ), while octave-unfolding PC(12)→MIDI shifts persist (Soprano p=7.77e-19, Alto p=7.97e-07, Bass p=3.32e-05).
  - **LS-1 (H45.6 CORRECTED):** Non-SD *B. thetaiotaomicron* GAA→GAG drops 72% vs *E. coli* (1.47:1 vs 5.19:1), yet SD+ *B. subtilis* is even lower (1.28:1). Masking all 4-mer SD cores (GGAG/GAGG/AGGA/GGGA) INCREASES prokaryotic Same-AA S>0 (*E. coli* +26.7σ, *B. subtilis* +36.9σ, *M. jannaschii* +9.3σ) and strengthens beyond-3-1 residuals (*M. jannaschii* -11.3σ, *H. volcanii* -15.1σ, *B. thetaiotaomicron* +12.7σ), refuting SD avoidance as the primary driver.
  - **LS-2 (H45.9 OPEN):** First 5.22M primes (p≤9e7): raw gaps g_n strictly reversible (S=+0.000038, z=+0.17, χ²=24.45 df=45); naive g_n/ln(p_n) creates a spurious -66.39σ artifact solely from breaking 3.15% exact ties downward (excluding ties z=+0.35). Mod-q residues: q=4,6 exact zero; q=10 KL_EP=0.02829 nats/step, χ²=72,974.7 (9→1 +190.8σ; 3→7 POSITIVE +20.7σ via composite-shield p+2≡5 mod 10; diagonal g=6 bypasses 1→7 +83.3σ, 3→9 +82.3σ); q=30 KL_EP=0.3821, χ²=896,013; scaling KL_EP ~ (ln p)^-2.24.
  - **LS-3 (H45.10 OPEN):** CNEOS fireballs (N=1,074) reversible in Δt (+1.10σ), E (+0.58σ), and bivariate (E, Δt) (z=0.00, p=0.273). Univariate S(Δt) is blind to Omori aftershocks even in single-region Southern California (M≥2, N=20,251, z=+0.25) due to local Exp(λ) scatter; bivariate top-10% log10(Δt_after/Δt_before) cleanly detects ComCat irreversibility (SoCal z=+5.16 p=7.4e-15; Global 1975-99 z=+6.13 p=5.3e-14; Global 2023-25 z=+8.68 p=8.9e-31).
- **Structures:** NATURAL-EXTENSION SYMMETRY CRITERION FOR REVERSIBLE COARSE-GRAINING (T04×T44×T45); RENAISSANCE-TO-BAROQUE HARMONIC BASS PHASE TRANSITION (T13×T45); NON-SD PROKARYOTIC HOMODIPEPTIDE IRREVERSIBILITY (T08×T45); TOPOLOGICAL WINDING CURRENT ON Z/qZ & COMPOSITE-SHIELD CENSORING (T04×T05×T45); MONOTONIC DETRENDING TIE-BREAKING ARTIFACT; UNIVARIATE-BLIND VS BIVARIATE-VISIBLE POINT-PROCESS ARROWS (T38×T39×T45)
- **Methods / data on box:** notes/cycle128/: prereg.md, fu1_nakada_luroth.py, fu2_jrp.py, ls1_sd_mask.py, ls2_primes.py, ls3_geophys.py, entry.md, update_archive.py, data/{btheta_cds.fna, jrp/}
- **Open / unexplained:** Exact α*∈(0.5, 0.618) sign-flip point in Nakada J10; non-SD drivers of *B. subtilis* (+36.9σ) Same-AA S>0 & *B. thetaiotaomicron* (+12.7σ) beyond-3-1 residual; GK declustering test on ComCat bivariate (M, Δt).
- **Related:** E165, E164, E163, E162, E167, E168, E169, E170
### E167 (2026-12-21) — Cycle 129: Prime mod-8 zero-crossing, Universal 3-Domain Proline Dipeptide Arrow (SURVIVOR H45.11), Football Crowd Momentum Null, and 8-Domain RMT Gap-Ratio Spectrum
- **Threads:** T45 (H45.11 SURVIVOR; H45.9b), T10, T08, T31, T14, T28, T24, T29, T35, T38, T39, T13
- **Core findings:**
  - **LS-1 (H45.9b):** Across 5.22M primes (p≤9e7), q=8 is a near-exact zero-crossing modulus (χ²=2.8 df=6, KL_EP=1.07e-6 vs 18,827× larger q=12 and χ²=169k q=16) where g=6 S(6)=2S(2) cancels g=10,18,42 to 0.15%; conditional-coprime renewal reproduces edge currents to r=0.9994–0.99997 yet observed KL_EP is 1.17–1.51× larger.
  - **LS-2 (H45.11 SURVIVOR — NEEDS FULL FOLLOW-UP):** Across 7 proteomes (Bacteria, Archaea, Eukaryota), bulk interiors (res[50:-50]) are reversible in hydropathy/charge yet carry 10 universal beyond-3-1-DNA asymmetric dipeptides (same sign 7/7, |z|≥3 in ≥6/7), 7 of top 8 containing Proline (PE>EP −22.6σ/1.61×, PW>WP 1.72×, PG>GP −15.4σ, IP>PI +15.4σ, TP>PT +12.3σ, HP>PH, CP>PC).
  - **LS-3 (H31.x FALSIFIED):** 35,006 European football matches: raw crowd halftime-comeback advantage vanishes when controlling for B365 odds (crowd×trail β=+0.0074 p=0.87, crowd main p=0.84); lag-1 residual GD autocorrelation is exact zero in crowd games (r=−0.0003, n=59,007).
  - **LS-4 (H28.w):** Unfolding-free RMT gap-ratio (⟨r̃⟩, Δr̃) classifies 8 archive domains into 4 quadrants: stationary repulsive (Riemann 0.611/Δ=−69.7σ, primes 0.452/Δ=−56.4σ), stationary Poisson (CNEOS 0.381/+1.2σ, rank-normalized Urban Areas 0.408/+1.8σ), locally Poisson non-stationary (ComCat 0.378/+24.5σ, TCs 0.411/+3.4σ), and super-Poisson heterogeneous (Gutenberg 'the' 0.465/+45.4σ, Kepler ≥4p 0.670 across=+6.0σ / within=+0.25σ ZERO).
- **Structures:** PRIME MOD-8 ACCIDENTAL ZERO-CROSSING & NON-RENEWAL EXCESS (T10×T45); UNIVERSAL 3-DOMAIN PROLINE DIPEPTIDE ARROW OF TIME (T08×T45, SURVIVOR H45.11); BETTING-ODDS PRICING OF CROWD HOME ADVANTAGE (T31×T14); UNFOLDING-FREE RMT GAP-RATIO 4-QUADRANT TAXONOMY (T28×8 DOMAINS)
- **Methods / data on box:** notes/cycle129/: prereg.md, ls1_primes_modq.py, ls2_proteomes.py, ls3_football.py, ls4_rmt_gap_ratio.py, verify_ls1_ls2_ls4.py, entry.md, update_archive.py
- **Open / unexplained:** H45.11 mechanism (3D structural stereochemistry vs ribosomal EF-P/eIF5A stalling; read CSBJ 2013 & PMC12856214); exact p* where prime mod-8 turns definitively negative at p~10^12–10^15.
- **Related:** E166, E165, E158, E118, E110, E168, E169, E170, E171
### E168 (2026-12-24) — Cycle 130: Full Follow-Up of H45.11 (Disordered-Flank Dominance & 5-Mechanism Falsification), Irreversibility Scale Spectra (Proteins/Music/Prose), and 3-Gap Ordinal Motif Symmetry
- **Threads:** T45 (H45.11→H45.11b; H45.12), T08, T10, T28, T38, T39, T35, T24, T13
- **Core findings:**
  - **H45.11 Full Follow-Up (T08×T45):** Read Carugo (2013, CSBJ; independently found top-5 non-Met pairs in 1,758 PDB structures, left unexplained) & Lassak et al. (2026, NAR). Five tests across 7 proteomes (3 domains) rule out: (1) GC-Simpson (28/28 quartiles; H. sapiens CCC codon flips 5/5 via 3–1 CpG/CpA); (2) polyproline PPX/XPP stalling (100.6–113.2% retained after excluding PP-adjacent sites); (3) CAI-graded translation selection (PP positive control drops 0.58–0.90× in high-CAI in 6/6 ribosomal-referenced species while 5/7 universal PX/XP pairs slightly weaken); (4) globular-only 3D folding (5/7 pairs are STRONGER in intrinsically disordered non-Proline flanks, e.g. PG/GP +0.549 vs +0.375, PC/CP −0.779 vs −0.404); (5) simple α-helix N-capping (PE>EP stays +0.554 at C-cap vs +0.673 at N-cap). Narrowed to H45.11b (coil-active X-Pro cis-isomerization / local Ramachandran entropy vs uniform PTC kinetics).
  - **LS-2 (H45.12):** Irreversibility scale spectrum separates ultra-local systems — Gutenberg word-length (99.5% of KL_EP gone by l=3; S_inc +28.0σ at w=1, sign-flip −10.0σ at w=2, exact zero w≥4) and 7 proteomes (no l=3,4 α-helix resurgence, l4/l2=0.56–0.83×) — from multi-scale phrase-persistent music: Bach 370 chorales (−16.7σ at w=2, −8.1σ at w=32) and Josquin 476 works (−41.4σ at w=2, −4.2σ at w=32), while Dufay lacks leapUp→stepDn gap-fill (z=−1.56 vs Josquin +29.10σ, Bach +10.13σ).
  - **LS-3 (H28.x):** Parameter-free 3-gap ordinal motif test (χ²_3, df=3) confirms exact time-reversal symmetry in 5.14M prime gaps [1M,90M] (χ²_3=0.93, p=0.82), 100k Riemann zeros (1.71), 106k Gutenberg 'the' gaps (1.75), CNEOS (4.01), and Kepler ≥4p (4.06); replicates E161 spatial-superposition Omori erasure (local 1° ComCat χ²_3=50.47, z_mono=+6.97 → global 1.37); flags TC genesis anomaly (χ²_3=19.46, p=2.2e-4).
- **Structures:** ELIMINATIVE NARROWING OF PROLINE DIPEPTIDE ARROW TO COIL-ACTIVE LOCAL MECHANISM (T08×T45); ULTRA-LOCAL VS MULTI-SCALE IRREVERSIBILITY SPECTRUM (T45×PROTEINS/PROSE/MUSIC); 3-GAP ORDINAL MOTIF SYMMETRY & SPATIAL-SUPERPOSITION ERASURE (T28×T10×T38)
- **Methods / data on box:** notes/cycle130/: prereg.md, followup_h45_11.py, ls2_scale_spectrum.py, ls3_signed_gap_motifs.py, entry.md, update_archive.py
- **Open / unexplained:** H45.11b test against Reimer et al. (1998) 19-AA X-Pro % cis table / PDB cis-Proline propensities; Dufay gap-fill absence; TC χ²_3=19.46 vs seasonal rate envelope.
- **Related:** E167, E166, E162, E161, E169, E170, E171
### E169 (2026-12-25) — Cycle 131: Proline Pairwise Locality & Cys-Rich CP, Superposition-Erasure Scaling Law (L-SUPER), IBTrACS 3-Gap Survivor (H45.13), and 3-Domain Protein Inter-Arrival Law (H45.14)
- **Threads:** T45 (L-SUPER, L-ARRIVAL, H45.11b, **H45.13 SURVIVOR**, **H45.14 SURVIVOR**), T08, T10, T13, T28, T35, T38, T41
- **Core findings:**
  - **LS-1 (H45.11b narrowed, T08×T45):** Across 7 proteomes (3 domains), Proline dipeptide arrow collapses 85.4% at spacer k=1 (I 99.6%, C 96.3%, H 96.1%, W 90.8%; G flips sign from +0.487 to −0.153 at k=1, −0.211 at k=2) and obeys pairwise tripeptide additivity (171 XPY/YPX pairs: r=0.844, slope=1.014; KPY outlier = human GEKPY zinc fingers). Shen & Bax (2010) cis-Pro promoters vs disfavorers is borderline (Mann-Whitney p=0.0556). CP>PC is 3–10× stronger in Cys-rich (>=8 Cys) vs Cys-poor (<=2 Cys) proteins across all 3 domains including anaerobic M. jannaschii (−1.805 vs −0.183).
  - **LS-2 (L-SUPER & H45.13 SURVIVOR, T38×T41×T45×T13×T28×T35):** Superposition of K independent streams gives power-law static decay α_r ordering rigid GUE zeros (2.94) > cyclic-MMPP (2.17) > Hawkes (0.95) > ComCat earthquakes (0.12), while 3-gap χ²_3 erases into noise at strictly smaller K than |Δr| (Bach 370 SATB with random tie-breaking collapses A_3 9× from K=1 to K=4). IBTrACS <r>=0.4112 (+5.57σ) is 100% 6h timestamp quantization (de-quantized 0.3886), BUT its 3-gap ordinal arrow SURVIVES ±3h de-quantization (χ²_3=18.79), DOY-matched seasonal Poisson null (p=0.0040), hemisphere split (NH 12.07, SH 9.44, same 3-sign vector), and 22-yr split-half (10.14 & 10.31) → **H45.13 SURVIVOR (needs full follow-up)**.
  - **LS-3 (L-ARRIVAL & H45.14 SURVIVOR, T08×T10×T13×T45):** Rare-symbol inter-arrival Δr = <r>_obs − <r>_perm separates syntax-repelled symbols (prose function words +24.5..+46.5σ; primes mod 10 +14.6..+22.8σ with 3,7 50% stronger than 1,9) from topic-clustered symbols (prose content words 6/6 negative, −2.8..−6.3σ). Across 7 proteomes, P-3b Proline-clustering prediction FAILED: Proline repels in 6/7 species (mean z=+3.01), revealing **H45.14 SURVIVOR (needs full follow-up)**: basic residues K/R/H cluster in 7/7 species while I/L/N (7/7) and P/G/D (6/7) repel.
- **Structures:** PAIRWISE PROLINE LOCALITY & CYS-RICH METAL-BINDING CP (T08×T45); SUPERPOSITION-ERASURE SCALING LAW L-SUPER (T38×T41×T28×T13×T45); NON-SEASONAL TC 3-GAP BURST-RELAXATION ARROW H45.13 (T35×T45); RARE-SYMBOL INTER-ARRIVAL REPULSION-VS-CLUSTERING LAW L-ARRIVAL / H45.14 (T08×T10×T13×T45)
- **Methods / data on box:** notes/cycle131/: prereg.md, ls1_proline_mechanism.py, ls2_superposition_law.py, ls3_symbol_interarrival.py, diag_tc_bach.py, verify_checks.py, entry.md, update_archive.py
- **Open / unexplained:** H45.13 full follow-up (MJO 30–60d envelope null & usa 19.46 vs any 5.95 gap); H45.14 full follow-up (g>=2 PP-exclusion check & human collagen/zinc-finger repeat masking); PE>EP (+0.604) mechanism in H45.11b.
- **Related:** E168, E167, E166, E163, E161, E170, E171, E172, E174, E175, E176, E177
### E170 (2026-12-25) — Cycle 132: IBTrACS Cross-Basin 34-kt Coupling (H45.13b), 3-Domain Proteome Micro-Clustering vs α-Helix Periodicity (H45.14b), Bach Interior Tonal Cadence Arrow vs Reversible Prose (H45.15b), and Inverse L-SUPER in Primes mod q & 26-Yr ComCat Spatial Scaling (H45.16)
- **Threads:** T45 (L-SUPER, L-ARRIVAL, **H45.13b**, **H45.14b**, **H45.15b**, **H45.16**), T35, T08, T10, T13, T38
- **Core findings:**
  - **F1 (H45.13b transformed, T35×T45):** IBTrACS USA>=34kt 3-gap arrow (χ²_mc=17.74, pure burst-relaxation 012/120/201) survives σ=7..60d Gaussian KDE nulls (p<=0.006), YET vanishes completely on `first_fix` of the exact same 3,920 storms (0.86), drops 3× under WMO>=34kt (5.95), is absent in every single NH basin (WP 1.07, NA 0.40, EP 2.00, NI 1.17 → NH superposed 9.72), and collapses under year-shuffled cross-basin superposition (18.35→2.65). Cross-basin triplets carry χ²_3=16.61 → anti-L-SUPER from same-year cross-basin 34-kt coupling (fast <7d MJO/synoptic vs USA/JTWC operational assignment).
  - **F2 (H45.14b established, T08×T45):** Across 7 proteomes (3 domains), Proline repulsion collapses 73% on g>=2 (+3.46→+0.92, O/E(g=1)=0.940 PP exclusion); G/I/L/D survive g>=2 & repeat-masking (I/L show α-helix g=2 depleted 0.85–0.87, g=3,4 enriched 1.08–1.12); K/R/H/C survive g>=2, repeat-masking, AND 25/30-aa local-block shuffling (short-range <25-aa micro-clusters; C g=3 CXXC O/E=3.79), while M is erased by 25-aa shuffling (-2.11→+0.08). Acidic E diverges from helix-breaker D (E clusters -7.8 in human, -6.0 in M. jannaschii, yet repels +5.1 in halophile H. volcanii).
  - **LS-1 (H45.15, T13×T08×T45):** Prose topic-clustered content words are time-reversible (9/10 null, pooled top-100 χ²_3=5.74); protein N-to-C 3-gap arrows are N/C-terminal boundary effects (M/L collapse 78–80% on N-trim 50; K/R vanish on both-trim 50); Bach 370 Tonic (χ²_3=81.29, interior 15–85% 49.92) & Dominant (49.63, interior 39.83) carry a massive phrase-cadential burst-relaxation arrow (6× stronger in A_3 than modal Josquin), while Leading Tone repels (+15.6σ) and is reversible (3.29) → **H45.15b SURVIVOR**.
  - **LS-2 (H45.16, T10×T38×T45):** Primes mod q (1.85M primes) obey inverse L-SUPER monotonically in O/E(g=1) (0.87→0.68→0.32) & Δr (-0.005→+0.021→+0.048) across φ(q)=2→4→8; q=10 3,7 vs 1,9 split (+41%) is a mod-5 small-gap Hardy-Littlewood singular-series effect (absent at q=8,12), and single residue classes remain time-reversible (11 mod 12 outlier 21.30 drops to 7.52, p=0.057 on disjoint [3e7,6e7]). ComCat M>=4.5 26-yr pooled catalog (N=181,683) obeys spatial L-SUPER with α_A3 = 0.313 = 2.0× α_|Δr| = 0.157 (χ²_3: 592.84 at 0.5° → 1.40 global).
- **Structures:** COUPLED CROSS-BASIN ANTI-L-SUPER (T35×T45); 3-DOMAIN PROTEOME MICRO-CLUSTERING VS α-HELIX PERIODICITY (T08×T45); TONAL CADENTIAL INTER-ARRIVAL ARROW H45.15b (T13×T45); PRIME INVERSE L-SUPER & COMCAT 26-YR SPATIAL L-SUPER (T10×T38×T45)
- **Methods / data on box:** notes/cycle132/: prereg.md, f1_h45_13_ibtracs.py, f2_h45_14_proteomes.py, ls1_h45_15_symbol_arrows.py, ls2_h45_16_inverse_lsuper.py, verify_checks.py, entry.md, update_archive.py
- **Open / unexplained:** H45.13b NHC-only (NA+EP) vs JTWC-only (WP+SI+SP) & satellite-wind test; Glycine broad repulsion mechanism (g>=2, masked, BLK25 all >+5σ); H45.15b harmonic-cadence vs melodic-motif decomposition in Bach/Josquin.
- **Related:** E169, E168, E167, E166, E163, E161, E171, E172, E179
### E171 (2026-12-25) — Cycle 133: IBTrACS 3–7d Cyclogenesis Resonance (H45.13c), Bach Polyphonic Fermata-Cadence Arrow & Tonic Correction (H45.15c), Glycine Local Δr_ord Solved (H45.17), and Universal Rate-Resolution Law L-RES (H45.18)
- **Threads:** T45 (**L-RES**, L-SUPER, **H45.13c**, **H45.15c**, **H45.17**, **H45.18**), T35, T13, T08, T38
- **Core findings:**
  - **F1 (H45.13c survivor, T35×T45):** IBTrACS cross-basin burst-relaxation arrow peaks sharply at cyclogenesis USA>=34kt (χ²_mc=18.24–19.18; 25/30kt ~9.4; 40kt 5.76; vanishes >=45–50kt 0.60/0.38; WMO>=34kt 5.87 matches USA>=40kt 5.76 via 10-min/1-min wind), replicates in 1980–2002 (11.06) & 2003–2025 (8.89), lives strictly within-year (global-year 20.52) across basins (indep-basin-year 2.11, cross-basin z=+4.01, C(6,K) monotonic 2.49→17.70) at mean gap 3–7d (z=+4.77, erased by ±3d jitter: 2.21), strongest in SH Peak Dec–Mar (15.07), with no east/west ordering (|z|<=0.74). Matches Schreck (2015) 3d-before-inhibited / 3d-after-enhanced Kelvin-wave genesis asymmetry (hypothesis to test against OLR/reanalysis).
  - **F2 (H45.15c established + E170 correction, T13×T45):** Collapsing Bach 370 to unique PC time-steps (no 4-voice interleaving, ties excluded) collapses Tonic from 49.92 → 6.57 (87% chord-doubling artifact), while Dominant (32.32) and Major 3rd (21.30) survive as a 100% polyphonic (single voices Dom <=2.75) fermata-cadence arrow: non-bridged intra-phrase fermata splitting collapses Dom from 19.51±6.46 (matched random splits) to 4.01 (incl) / 0.96 (excl, 95% erasure). Modal Josquin (463 works, Dom 2.12) & Dufay (36 works, Dom 2.07) are completely reversible.
  - **LS-1 (H45.17 established + E169/E170 correction, T08×T45):** Exact decomposition Δr_tot = Δr_marg + Δr_ord across 7 proteomes (3 domains) proves 89% of Glycine +6σ Δr (+0.01208) is consecutive-gap correlation Δr_ord (+0.01080, 7/7 species, ρ_1=+0.084), NOT marginal repulsion (+0.00128, negative in 2/7 species). In Bacteria/Archaea, 83–106% of Glycine Δr_ord is ultra-local (<25 aa, enriched consecutive equal gaps (k,k) O/E 1.15–1.42 for k=1–5), contrasting cleanly with pure marginal α-helix repellers I (121% marg) & L (100% marg).
  - **LS-2 (H45.18 / L-RES established, T45×T35×T38):** Unifies L-SUPER (dense erasure) and Anti-L-SUPER (sparse coupled emergence) into a single unimodal rate-resolution curve A_3(μ_B): confirmed in synthetic conditionally-independent inhomogeneous Poisson (K=1→8→80: A_3 0.041→0.086→0.017), IBTrACS C(6,K) sparse branch (K=1→6), and real 26-yr ComCat M>=4.5 thinning at L=1° (p=1.0→0.02→0.005: A_3_mc 0.0509→0.0981→0.0166, S_inc +0.0304→+0.0570→-0.0072 — peak 1.93× higher at p=0.02!).
- **Structures:** UNIVERSAL RATE-RESOLUTION LAW L-RES (T45×T35×T38); 3–7D CROSS-BASIN CYCLOGENESIS RESONANCE H45.13c (T35×T45); POLYPHONIC FERMATA-CADENCE ARROW H45.15c (T13×T45); MARGINAL REPULSION VS LOCAL CONSECUTIVE-GAP CORRELATION Δr_ord H45.17 (T08×T45)
- **Methods / data on box:** notes/cycle133/: prereg.md, f1_h45_13b_ibtracs.py, f2_h45_15b_music.py, ls1_h45_17_glycine.py, ls2_h45_18_envelope_antilsuper.py, verify_checks.py, verify_deep.py, entry.md, update_archive.py
- **Open / unexplained:** H45.13c test against RMM MJO / Kelvin-wave OLR index & objective reanalysis tracks + L-RES thinning of NH Peak (Aug–Oct); structural split of prokaryotic Glycine local Δr_ord (TM GxxxG vs Rossmann vs β-turn); p* optimal thinning as non-parametric burst-multiplicity estimator.
- **Related:** E170, E169, E168, E167, E161, E172, E173
### E172 (2026-12-26) — Cycle 134: Austral-Summer MJO Concentration of IBTrACS 34-kt Arrow & Pressure Null (H45.13d), Gutenberg–Richter p*(M) Scaling Under L-RES (H45.19), 2D (Δr_marg, Δr_ord) Phase Plane & Mod-210 Prime Control (H45.20), and TM-Zipper Falsification (H45.21)
- **Threads:** T45 (**H45.13d**, **H45.19**, **H45.20**, **H45.21**), T35, T38, T36, T24, T04, T08, T13
- **Core findings:**
  - **F1 (H45.13d survivor, T35×T45):** Joining IBTrACS (1980–2025) to NOAA PSL OMI (1979–2026) & ROMI (1991–2026) shows SH Peak (Dec–Mar) 34-kt arrow concentrates 8× into MJO-Active (OMI>=1.0: USA χ²=22.54, A_3=0.1827, S_inc=+0.0709 vs Quiet 0.17, 0.0225, -0.0232; 1,000-rep year-shuffle p=0.004–0.009) and replicates independently in WMO>=34kt (17.82 vs 0.90). L-RES thinning collapses NH Peak, SH Peak, and Global monotonically (all on sparse left branch). Paradoxes: NH Peak inverts on OMI (10.60 Quiet vs 1.03 Active), and WMO_PRES<=1004mb is completely reversible even in SH Peak MJO-Active (0.50).
  - **LS-1 (H45.19 established, T45×T38×T36×T13):** ComCat 26-yr L=1° optimal thinning peak p*(M) scales 25× upward across M>=4.5→5.0→5.5→6.0 (p*=0.02→0.10→0.50→1.00), keeping p*(M)*N(M) nearly invariant (3,492–4,520) as predicted by Gutenberg–Richter + L-RES. Synthetic isolated exp/Omori bursts refine c* to 6–10. Blind thinning finds clean nulls in Sunspot group births (χ²_mc<=0.16) and Wuthering Heights content words.
  - **LS-2 (H45.20 established, T45×T24×T04×T08×T38×T36×T13):** 2D (Δr_marg, Δr_ord) phase plane separates GUE spectral rigidity (Riemann zeros +0.249, -0.035), renewal repulsion (Gamma3/L: +, 0), and bursty envelopes (ComCat -0.149/+0.090, Sunspots -0.051/+0.043, IBTrACS -0.013/+0.013), exposing near-exact 1D r_obs cancellation in IBTrACS & Sunspots. Mod-210 Cramér control proves 85.7% of Primes' Q4 Δr_ord (-0.0197) is small-prime congruence exclusion, not GUE rigidity.
  - **LS-3 (H45.21 falsified, T08×T45):** Prokaryotic Glycine local <25-aa Δr_ord is NOT driven primarily by TM GxxxG zippers: soluble proteins (KD19<1.6) equal or exceed TM proteins across E. coli (+0.0095 vs +0.0070; StrictSol +0.0118, (4,4) O/E 1.62), B. subtilis (+0.0105 vs +0.0093), and M. jannaschii (+0.0087 vs +0.0124).
- **Structures:** GUTENBERG–RICHTER p*(M)*N(M) INVARIANCE UNDER L-RES (H45.19); 2D (Δr_marg, Δr_ord) POINT-PROCESS PHASE PLANE & 1D CANCELLATION (H45.20); AUSTRAL-SUMMER MJO WIND LOCK VS PRESSURE NULL (H45.13d)
- **Methods / data on box:** notes/cycle134/: prereg.md, omi_7921.txt, omi_9126.txt, romi.txt, f1_h45_13c_ibtracs_mjo.py, ls1_h45_19_lres_scaling.py, ls2_h45_20_phase_plane.py, ls3_h45_21_glycine_tm.py, verify_cycle134.py, entry.md, update_archive.py
- **Open / unexplained:** Pressure-drop anomaly (ΔP / dP/dt) test of H45.13d; why NH Peak inverts on OMI (10.60 Quiet vs 1.03 Active); specific soluble-protein motif driving E. coli StrictSol Glycine (4,4) O/E=1.62.
- **Related:** E171, E170, E169, E161, E139, E137, E133, E173, E174, E175, E176, E177
### E173 (2026-12-26 PT, Cycle 135) — T45 (cross-cutting T35, T08, T38, T24, T04)
- **Subject:** IBTrACS SH-basin MJO lock & NH-Quiet non-replication (H45.13e); soluble Glycine bulk persistence & hydropathy-collider catch on Cysteine (H45.22); SPC Tornadoes 2D Q2 twin of ComCat that fails L-RES (H45.23); 100% Eratosthenes sieve convergence of Primes & first Quadrant-III dynamical system (H45.24).
- **Key findings:**
  - **F1 (H45.13e):** Unbroken-stream SH basins (SI+SP only) replicate MJO-Active 34-kt arrow in both USA (χ²=12.15 vs 0.51) and WMO (15.63 vs 1.22), while NH-Peak Quiet inversion fails in WMO (0.88), 3-7d Eastward sweep is null (76 vs 70, z=+0.50), and dynamic dP/24h<=-5/-8 fails (WMO 2.73-5.46).
  - **LS-1 (H45.22):** Soluble Glycine Δr_ord is bulk proteome-wide across 3 prokaryotes (85-97% survives unbiased symmetric 2-5% trim; frac>0 = 53-55%). StrictSol Cysteine Δr_ord = -0.023 to -0.036 exposed as a max_kd19<1.0 selection-collider bias (unfiltered proteome C is -0.008 / +0.002 / -0.0001).
  - **LS-2 (H45.23):** SPC Tornadoes (N=68,998) sit at (-0.162, +0.085) — 2D Q2 twins of ComCat (-0.149, +0.090) — yet are time-reversible under L-RES at all EF thresholds & p (mean χ²=2.0-4.3). Pure daily >=10/day outbreaks (N=1,906) show borderline negative arrow (χ²=12.17, s_inc=-0.0329, p=0.010 vs 300-rep DOY seasonal null).
  - **LS-3 (H45.24):** Cramér–Eratosthenes sieve up to q<=50 (15 primes) explains 100.7% of Primes' Q4 Δr_ord (-0.01920 vs -0.01906) on [10^4, 1.5e6] (q<=300 matches ρ_1=-0.0493 vs -0.0476). Chirikov Standard Map K=1.5 chaotic sea near (0,0) populates Q3 (-0.0687, -0.0409) — first dynamical system in Q3.
- **Structures:** 2+1D (Δr_marg, Δr_ord, L-RES) SEPARATION OF OMORI VS SYNOPTIC OUTBREAKS (H45.23); 100% ERATOSTHENES SIEVE CONVERGENCE OF PRIMES Q4 (H45.24); QUADRANT-III INTERMITTENT HYPERBOLIC REENTRY (H45.24b); HYDROPATHY-COLLIDER BIAS ON Δr_ord (H45.22)
- **Methods / data on box:** notes/cycle135/: prereg.md, f1_h45_13e_ibtracs_deep.py, ls1_h45_22_glycine_soluble.py, ls2_h45_23_tornado_lres.py, ls3_h45_24_primorial_chaos.py, verify_cycle135.py, entry.md, update_archive.py
- **Open / unexplained:** Out-of-sample 1950-1989 vs 1990-2024 split of H45.23b (>=10 tornadoes/day negative arrow); bulk soluble-protein feature driving Glycine Δr_ord=+0.009; why 34-kt wind onset shows SH MJO-Active arrow while pressure/dPdt do not; Q3 intermittent-chaos generality (Pomeau-Manneville).
- **Related:** E172, E171, E139, E133, E086, E174, E175
### E174 (2026-12-26 PT, Cycle 136) — T45 (cross-cutting T37, T38, T08, T04, T44, T36)
- **Subject:** SPC tornado outbreak arrow retired (H45.23b); symplectic R-involution reversibility & Q3 target geometry (H45.25); 3.5-Gyr conserved 20-AA Δr_ord spectrum (H45.26); detrended Collatz 3n+1 5.2σ number-line arrow survivor (H45.27); GOES XRS solar flares full-disk reversibility vs Within-AR >=24h lifecycle arrow (H45.28).
- **Key findings:**
  - **F1 (H45.23b RETIRED):** SPC daily >=10 tornadoes/day fails 1980–2024 (χ²=3.18, p=0.253), 1990–2024 (4.74, p=0.113), EF>=1 >=5/day (3.58), year-detrended top-K/yr (1.74–5.89), and SPC Hail >=50/100/150/day (2.06–3.46).
  - **F2 (H45.25):** Pomeau–Manneville z=2.0 mid-laminar hits Q3 (-0.001, -0.103) with dissipative χ²=281.89; Standard Map Q3 is hyperbolic-saddle-specific; exact R-invariant box |p+0.5K sin θ|<0.35 collapses spurious unsymmetric-box χ² (12.73/12.26) to strictly reversible 0.36–2.10 across K=1.2..5.0.
  - **LS-1 (H45.26):** Unfiltered 20-AA Δr_ord is strongly conserved across E. coli, B. subtilis, M. jannaschii (r=+0.886, +0.825, +0.713; G,A,Q top; C,I,V,L bottom; C<25aa = -0.022..-0.045), unexplained by Chou–Fasman P_turn, |KD|, volume, or TOP-IDP.
  - **LS-2 (H45.27 SURVIVOR):** Detrended Collatz 3n+1 top-2% exceedances on [10^4,10^6] land in Q2 (-0.075,+0.040) with a 5.2σ positive number-line arrow (χ²=35.77, zm=+5.17, s_inc=+0.0108), replicating in [10^4,5e5] (27.89, +4.52), [5e5,10^6] (13.03, +2.89), and odd-only Syracuse (15.15, +3.70).
  - **LS-3 (H45.28):** NOAA GOES XRS 1996–2016 (N=36,534) full-disk flares are Q2 twins of ComCat/Tornadoes and strictly L-RES-reversible (χ²=1.10–3.87), while Within-AR exposes an L-SUPER-hidden >=24h decay arrow (χ²=16.00, zm=+3.58, s_inc=+0.0406; med_g 3.59h→4.46h; Cycles 23 & 24 same sign) with strictly reversible <6h pairs (χ²=0.88, ruling out short-scale Omori triggering).
- **Structures:** SYMPLECTIC R-INVOLUTION BOX REQUIREMENT (H45.25); 3.5-GYR CONSERVED 20-AA Δr_ord HIERARCHY (H45.26); COLLATZ 3n+1 DETRENDED NUMBER-LINE ARROW (H45.27); SOLAR FLARE FULL-DISK L-SUPER ERASURE OF WITHIN-AR LIFECYCLE DECAY (H45.28)
- **Methods / data on box:** notes/cycle136/: prereg.md, f1_h45_23b_tornado_followup.py, f2_h45_25_q3_chaos.py, ls1_h45_26_aa20_phase.py, ls2_h45_27_collatz_2d1d.py, ls3_h45_28_goes_flares.py, verify_cycle136.py, goes/goes-xrs-report_1996..2016.txt, entry.md, update_archive.py
- **Open / unexplained:** 3n-1 sign-reversal test & [10^6,10^7] check for H45.27; sequence mechanism (CxxC + low-complexity tracts) for H45.26 20-AA conservation; |lon|<45° limb-foreshortening control for H45.28 Within-AR >=24h arrow.
- **Related:** E173, E172, E169, E161, E139, E137, E175, E176, E177
### E175 (2026-12-27 PT, Cycle 137) — T45 (cross-cutting T04, T44, T36, T38, T08, T37)
- **Subject:** Collatz 3n+1 vs 3n-1 15σ–16σ mirror-image number-line arrow (H45.27b); GOES Within-AR East–West limb confound catch (H45.28b); 20-AA Δr_ord two-mechanism falsification (H45.26b); multiplicative d(n) & Mertens M(n) controls (H45.29); FAST FRB 20201124A strict reversibility vs Omori crustquakes (H45.30).
- **Key findings:**
  - **F1 (H45.27b ESTABLISHED):** Collatz 3n+1 replicates out-of-sample on [10^6,10^7] (detrended top-2% full χ²=250.49, zm=+12.26; flat-density block-quantile χ²=371.42, zm=+15.15; odd +10.47) and 3n-1 INVERTS PERFECTLY (full χ²=367.85, zm=-14.99; block-flat χ²=407.04, zm=-16.18; odd -11.80) via exact n->-n conjugacy (left-dense clusters z=+10.83 vs right-dense z=-12.19; σ(n) first-drop lands in Q4).
  - **F2 (H45.28b REFINED):** GOES Within-AR East [-60°,0°] is flat (χ²=0.93–0.95, zm=-0.14..+0.46) while West [0°,+60°] is positive (>=C1.0 χ²=8.75, zm=+2.65); symmetric central meridian |lon|<=45° retains modest residual (χ²=6.60–9.04, zm=+1.73..+1.98, med_g 3.68h→4.40h), proving E174's χ²=16.00 was a sum of West-limb visibility loss + modest intrinsic AR decay.
  - **F3 (H45.26b FALSIFIED):** 2-feature model (Fano30 + isolated gap<=5 dyad excess) explains only R²=0.378 (E. coli), 0.523 (B. subtilis), 0.322 (M. jannaschii); G has Fano30<1 yet max Δr_ord; gap<=5 C dyad collapse fails in E. coli (12.5%) and worsens M. jannaschii (-69.4%).
  - **LS-1 (H45.29):** Divisor function d(n) top-2% on [10^4,10^6] is strictly reversible (χ²=2.23 full, 1.15 odd; Q1/Q4 dmarg=+0.120). Mertens M(n)==0 [1,10^7] (N=12,546) raw Q4 Δr_ord=-0.0388 collapses 100% to +0.0030 (matching 1D random walk +0.0027) when removing μ(n)=0 gap=1 stalls.
  - **LS-2 (H45.30 SURVIVOR):** FAST FRB 20201124A (Xu+2022 Nature, N=1,863, 89 sessions) lands in Q2 (-0.070,+0.010) and is strictly time-reversible (raw χ²=3.98, zm=+1.05; published WaitingTime.txt χ²=4.05; SNR>=15/30 χ²=1.22/1.07, zm=-0.42/-0.69; L-RES p=0.50..0.10 mean χ²=2.00–3.26), matching GOES Solar Flares rather than ComCat Omori crustquakes. Arecibo FRB 121102 (N=144, small-N) also reversible (χ²=1.69–4.85).
- **Structures:** COLLATZ 3n+1 / 3n-1 n->-n MIRROR-ARROW CONJUGACY (H45.27b); SOLAR LIMB-FORESHORTENING PARTIAL CONFOUND (H45.28b); MERTENS μ(n)=0 GAP=1 STALL Q4 MECHANISM (H45.29); REPEATING FRB SOLAR-FLARE-CLASS REVERSIBILITY (H45.30)
- **Methods / data on box:** notes/cycle137/: prereg.md, f1_h45_27b_collatz.c/.py, f1_h45_27b_verify.py, f2_h45_28b_goes_lon.py, f3_h45_26b_aa20_mech.py, ls1_h45_29_arith.c/.py, ls2_h45_30_frb.py, extra_checks.py, verify_cycle137.py, frb121102_arecibo.csv, frb20201124a_fast_bursts.txt, frb20201124a_fast_wait.txt, entry.md, update_archive.py
- **Open / unexplained:** Replicate H45.30 FRB reversibility on FAST FRB 20121102A (Li+2021, 1,652 bursts) & FRB 20220912A (Zhang+2023, 1,076 bursts); find actual sequence/structural driver of 3.5-Gyr conserved 20-AA Δr_ord (H45.26); asymptotic scaling of Collatz left-dense cluster skewness as n->∞.
- **Related:** E174, E173, E172, E169, E161, E176, E177, E178
### E176 (2026-12-27 PT, Cycle 138) — T45 (cross-cutting T36, T38, T08, T37, Econophysics)
- **Subject:** Full follow-up of H45.30 across all 3 landmark FAST repeating FRBs (N=4,591) + marked energy cascades vs ComCat & GOES (H45.30b); 20-AA Δr_ord Markov-1 falsification & SS<=5 persistence (H45.31); GFZ 3-hourly geomagnetic storm ap intra-storm arrow (H45.32); daily NASDAQCOM & VIXCLS waiting-time reversibility vs continuous sawtooth (H45.33).
- **Key findings:**
  - **F1 (H45.30b ESTABLISHED):** All 3 FAST repeaters — FRB 20121102A (Li+2021, N=1,652; ms=0/1s χ²=1.68/1.73), FRB 20220912A (Zhang+2023, N=1,076; χ²=1.26/0.85), FRB 20201124A (Xu+2022, N=1,863; χ²=3.98/6.16) — are strictly reversible across all cuts, L-RES thinning, bimodal scales, and marked energy cascades (pooled N=4,591, ms=1s: χ²=3.55, zm=+1.35; M1 top20/10% z=+0.31/+0.99; M2 -1.14), contrasting with ComCat global M>=4.5 (M1 +5.10/+7.71, M2 +6.43). GOES raw M1 -9.50/-11.16σ collapses to +0.53 at dt>6h (soft X-ray decay-tail obscuration; >=M1.0 mild -2.82 open).
  - **LS-1 (H45.31):** Markov-1 dipeptide null FALSIFIED (r=-0.435 E. coli, -0.197 B. subtilis, -0.286 M. jannaschii). Additive gap-pair decomp shows SS<=5 (+62–71% var) and LL>5 (+54–58% var) drive Δr_ord against SL (-20–25%); single statistic excess_adjacent_SS<=5 explains R²=0.788, 0.709, 0.658 across the 3 prokaryotes.
  - **LS-2 (H45.32 SURVIVOR):** GFZ 3-hourly ap (1932–2026, N=277,552) turns ON a strong intra-storm arrow at ap>=48 (χ²=34.79, zm=+5.03, M1=+3.36, M2=+3.90; replicates in 1932–1978 χ²=26.27 & 1979–2026 χ²=10.62) and ap>=80 (χ²=12.54, zm=+2.96, M2=+3.35), while declustered inter-storm peaks (>=24–72h) collapse to reversible (χ²=0.41–2.99, |M1|<=1.54).
  - **LS-3 (H45.33):** Daily NASDAQCOM (1971–2026, N=14,090) & VIXCLS (1990–2026, N=9,345) waiting times are strictly reversible across all 14 thresholds (χ²=0.46–5.33) despite deep Q2 clustering (dord up to +0.122), decoupling from continuous VIX fast-spike/slow-decay sawtooth (z_down=+6.27, big |dVIX|>=3 z_up=+3.91, M2 +3.35).
- **Structures:** 3-FRB UNMARKED+MARKED REVERSIBILITY (H45.30b); GOES X-RAY DECAY-TAIL OBSCURATION CONFOUND; 20-AA SHORT-GAP REGIME PERSISTENCE (H45.31); SUN→EARTH MAGNETOSPHERIC DISSIPATION ARROW BOUNDARY (H45.32); POINT-PROCESS VS CONTINUOUS-AMPLITUDE ARROW DECOUPLING (H45.33)
- **Methods / data on box:** notes/cycle138/: prereg.md, f1_h45_30b_frb_all3.py, ls1_h45_31_aa20_markov.py, ls2_h45_32_gfz_ap.py, ls3_h45_33_markets.py, verify_and_checks.py, li2021_src/ms-nat-current211014.tex, frb20220912a_vizier.tsv, gfz_kp_ap_1932.txt, fred_nasdaqcom.csv, fred_vixcls.csv, entry.md, update_archive.py
- **Open / unexplained:** Full follow-up of H45.32 survivor on hourly Kyoto WDC Dst (CME vs CIR storms); test GOES >=M1.0 dt>6h mild -2.82 residual within-AR |lon|<=45°; biological 3D-structure cause of 20-AA SS<=5 persistence; intraday financial return exceedances for H45.33.
- **Related:** E175, E174, E172, E169, E162, E177, E178, E179, E183
### E177 (2026-12-27 PT, Cycle 139) — T45 (cross-cutting T36, T38, T08, Hydrology, Astrophysics, Linguistics)
- **Subject:** Full follow-up of H45.32 on hourly Kyoto WDC Dst (OMNI2 1963–2025) + sawtooth-noise resonance law (H45.32b); cross-domain dissipative-reservoir test on 6 USGS river hydrographs (H45.34); signed tripartite M1 arrow in Jodrell Bank pulsar glitches & GOES within-AR check (H45.35); 1D symbolic sequence spatial reversibility & SS<=5 universality in E. coli 20-AA vs Moby-Dick (H45.36).
- **Key findings:**
  - **F-1 (H45.32b ESTABLISHED):** OMNI2 hourly Kyoto Dst (N=552,264 h) shows massive continuous sawtooth (z_down=+51.82, |dDst|>=10 z_rise=+40.09), intra-storm arrow at Dst<=-50 (chi2=26.71, zm=+3.44, M1=+5.86, M2=+23.53; replicates 1963–1993 & 1994–2025; CME M2=+19.14/2.97x vs CIR +8.39/1.81x), and strictly reversible inter-storm peaks (chi2=0.39–4.74) & rapid onsets. Synthetic sawtooth+noise sweep proves non-monotonic resonance of unmarked chi2 (0.18 at sigma=0 -> 327.30 at sigma=0.40 -> 19.64 at sigma=1.50), unifying ap/Dst vs VIX/rivers.
  - **LS-1 (H45.34):** 6 USGS rivers (1930–2025) show 6/6 continuous sawtooth (+6 to +70σ), strong marked intra-flood arrows in flashy rain rivers (Guadalupe M2=+17.62, French Broad M1=+8.83/M2=+15.48) vs weak/zero continental/snowmelt, 0/6 unmarked chi2 (tie suppression), and strictly reversible inter-flood peaks (chi2=0.06–5.90).
  - **LS-2 (H45.35 SURVIVOR):** Jodrell Bank pulsar glitches (734 glitches, 226 psrs) establish the M1<0 reservoir-recharge branch: all N>=5 M1_q80=-4.30 (z_rat=+5.53, rho_aft=+0.495 vs rho_bef=+0.028, unmarked chi2=1.64); survives excl J0537 (-3.60), excl top 3 (-3.05), dF/F>=100e-9 (-2.79, z_rat=+5.84), and dt>90 d (-3.88), separating neutron-star glitches (-) from repeating FRBs (0) and earthquakes (+). GOES >=M1.0 dt>6h collapses to -0.65 (17/21) within-AR |lon|<=45°.
  - **LS-3 (H45.36):** Moby-Dick 26 letters are L->R reversible (0/26 chi2>15, P1 falsified) and Q2 (20/26), with excess_adjacent_SS<=5 explaining R²=0.652–0.718 of dord (Markov-1 fails). E. coli's sole N->C arrow ('M' chi2=22.25) collapses to 9.63 when excluding position 0 (start codon).
- **Structures:** NON-MONOTONIC SAWTOOTH-NOISE ARROW RESONANCE (H45.32b); HYDROLOGIC DISSIPATIVE-RESERVOIR REGIME SPLIT (H45.34); SIGNED TRIPARTITE M1 AXIS (+ AFTERSHOCK / 0 ENVELOPE / - RECHARGE, H45.35); HIERARCHICAL SYMBOLIC SS<=5 UNIVERSALITY (H45.36)
- **Methods / data on box:** notes/cycle139/: prereg.md, f1_h45_32b_omni_dst.py, ls1_h45_34_usgs_rivers.py, ls2_h45_35_glitches_goes.py, ls2_glitch_controls.py, ls3_h45_36_symbolic_1d.py, verify_checks.py, omni/omni2_*.dat, usgs/*.rdb, glitches_jb.html, moby_dick.txt, entry.md, update_archive.py
- **Open / unexplained:** Full follow-up of H45.35 survivor on non-astrophysical recharge systems (Old Faithful geyser, volcanic repose) & why pulsar glitches >=500e-9 lose M1<0 (Vela-like characteristic vs scale-free); mild E. coli 'M' residual (chi2=7.13) after pos>=30.
- **Related:** E176, E175, E174, E172, E169, E178, E179
### E178 (2026-12-28 PT, Cycle 140) — T45 (cross-cutting T16, T25, T27, T13, T04, Geothermal, Astrophysics, Climate, Finance, Linguistics)
- **Subject:** Non-astrophysical follow-up of H45.35 survivor on 6 Yellowstone geysers (GeyserTimes 2016–2025) & pulsar CV split (H45.35b); inverted-sawtooth confound test on 6 NOAA GHCN-Daily climate stations & equities (H45.37); SILSO solar dynamo dual-scale test (H45.38); Moby-Dick word-scale reversibility & Collatz marked M1 (H45.39).
- **Key findings:**
  - **F-1 (H45.35b ESTABLISHED & REFINED):** GeyserTimes primary catalog replicates M1<0 outside astrophysics: Old Faithful M1_q80=-15.63σ (exact-triple control -15.45σ, rho_aft=+0.599, rho_bef=-0.408, z_rat=+52.81), Grand -3.97σ (z_rat=+8.61), Beehive -2.23σ (z_rat=+4.04), Daisy null (+0.31σ). Castle Geyser exposes uncentered-M1 bias: strong unmarked major/minor gap sawtooth (chi2=486.14, all-pairs da<db z=+10.39) flips raw M1_q50 to +7.48σ despite true forward recharge (rho_aft=+0.505, z_rat=+8.36σ). Pulsars: broad-CV (>=0.7, 21 psrs) drives M1=-3.73σ (z_rat=+4.61) while narrow-CV excl J0537 (11 psrs, n=70, Vela) drops to -0.89σ (z_rat=+0.47).
  - **LS-1 (H45.37 ESTABLISHED):** 6/6 NOAA GHCN-Daily stations show continuous inverted sawtooth (z_dn=-3.04 to -15.92; Miami strongest, falsifying P2b), giving 6/6 raw M1<0 & M2<0 on [WARM+] (pooled M1=-5.07σ) and 6/6 M1>0 on [COLD-] (pooled +5.25σ), collapsing 12/12 to reversible on 14-d declustering (+0.78 / -1.73σ). NASDAQ confirms equity inverted sawtooth (z_dn=-7.20, M2=-3.36). Yields the 4-way (rho_bef, rho_aft)+declustering taxonomy of M1<0.
  - **LS-2 (H45.38):** SILSO daily SSN (1850–2026) falsifies real-data chi2(W) bell curve (3.5-yr rise quasi-static vs 1-d sampling); inter-cycle N=24 shows Type III Waldmeier backward anti-correlation (rho_bef=-0.648, rho_aft=+0.043).
  - **LS-3 (H45.39):** Moby-Dick top-30 words are L->R 3-gap reversible (0/30 chi2>15, P4a falsified) with scale-invariant SS<=0.5*med explaining R²=0.744 of dord (unifying 20-AA, 26 letters, 30 words); Collatz 3n+1 vs 3n-1 marked M1 is null.
- **Structures:** 4-WAY (rho_bef, rho_aft)+DECLUSTERING DECOMPOSITION OF M1<0 (H45.35b/H45.37/H45.38); UNCENTERED-M1 BIAS CATCH (CASTLE GEYSER); SCALE-INVARIANT SYMBOLIC SS<=0.5*MED UNIVERSALITY (H45.39)
- **Methods / data on box:** notes/cycle140/: prereg.md, f1_h45_35b_geysers_pulsars.py, ls1_h45_37_inverted_sawtooth.py, ls2_h45_38_solar_dynamo.py, ls3_h45_39_words_collatz.py, verify_puzzles.py, data/gt_*.json, data/ghcn_*.csv, data/SN_*.txt, data/fred_sp500.csv, entry.md, update_archive.py
- **Open / unexplained:** Volcanic repose / lab stick-slip placement in the 4-way (rho_bef, rho_aft) taxonomy; cross-symbol bigram lag asymmetry in prose/DNA where single-symbol streams stay reversible.
- **Related:** E177, E176, E175, E106, E100, E077, E065, E046, E179, E180
### E179 (2026-12-28 PT, Cycle 141) — T45 (cross-cutting T08, T10, T13, T28, T41, Volcanology, Molecular Biology, Linguistics, Cardiology, Number Theory)
- **Subject:** Smithsonian GVP volcanic repose & finite-duration onset-to-onset confound (H45.40); cross-symbol directed lag arrow Z_lag(A,B) in 7 three-domain proteome interiors [30,L-30) vs Moby-Dick (H45.41); PhysioNet Fantasia human cardiac RR intervals (H45.42); primes mod 6/10 calibration, discrete-tie detrending confound & Riemann zeros Type 0 symmetric repulsion (H45.43).
- **Key findings:**
  - **LS-1 (H45.40):** On matched Smithsonian GVP eruptions (1850–2026, N=1,866, 80 vols), onset-to-onset rho_aft=+0.1728 vs rho_bef=+0.0675 (spurious Type I) collapses 100% on true end-to-onset repose (rho_bef=+0.0742, rho_aft=+0.0790, rho_lrat_c=+0.0032 p=0.89) because rho(VEI,duration)=+0.2030 (p=3.6e-19); 1500–2026 confirms Castle reporting-completeness bias (P(da<db)=0.4794, z=-3.04); P1a compositional trap falsified.
  - **LS-2 (H45.41 SURVIVOR):** Cross-symbol Z_lag(A,B) exposes 3.5-Gyr conserved N->C detailed-balance breaking across all 7 proteome interiors [30,L-30) (500 protein-reversal null p=0.000 all bands): strongest in d=2..5 (E. coli vs 6 species r=+0.517..+0.789, p<1e-16; 7/7 universal helix N-cap/dipole/C-cap pairs G->T, N->P, T/S/P->E, A/L->G, G->P, E->K) and surviving at d>=6 (r=+0.235..+0.396, p<1e-3), with zero global N->C gradient explanation (R²<=0.008), total collapse on 30-aa window shuffle (rmsZ~1.00), and full survival at [80,L-80). Moby-Dick letters/words calibrate Z_lag.
  - **LS-3 (H45.42):** PhysioNet Fantasia HRV (5 young vs 5 elderly) falsifies P3a/P3b (raw tail M1 null, Young vs Old |z_dn| p=0.73), while 5/5 Young share positive z_dn (+1.77..+2.70) and strong beat-to-beat 3-gap chi2 (12.8–55.1).
  - **LS-4 (H45.43):** Primes mod 6/10 calibrate Z_lag (-48.92; cyclic 1->3->7->9->1) with strictly reversible single residues (chi2 0.14–6.23) and raw gaps (chi2=3.47, rho_bef=rho_aft=-0.0531). Detrending integer gaps by ln(p) creates a +25.48σ discrete-tie uncentered-M1 artifact neutralized by centering (M1_c=+1.20). Riemann zeros (N=2.0M) establish Type 0 (-,-) symmetric level repulsion (rho_bef=rho_aft=-0.3490, chi2=5.59).
- **Structures:** FINITE-DURATION ONSET-TO-ONSET CONFOUND (H45.40); 3.5-GYR CONSERVED PROTEOME INTERIOR CROSS-SYMBOL N->C ARROW (H45.41); DISCRETE-TIE MONOTONIC DETRENDING CONFOUND (H45.43); TYPE 0 (-,-) SYMMETRIC LEVEL-REPULSION QUADRANT (H45.43)
- **Methods / data on box:** notes/cycle141/: prereg.md, ls1_h45_40_volcanoes.py, zlag_fast.c, ls2_h45_41_cross_symbol.py, ls3_h45_42_fantasia_hrv.py, ls4_h45_43_primes_zeros.py, verify_discoveries.py, data/gvp_holocene_eruptions.csv, data/fantasia_Y1..O5.txt, entry.md, update_archive.py
- **Open / unexplained:** Full follow-up of H45.41 survivor (lag-by-lag d=1..30 decomposition, d>=6 supersecondary/cotranslational mechanism, DNA/codon vs protein Z_lag); larger-N validation of young vs elderly cardiac z_dn sign consistency.
- **Related:** E178, E177, E176, E170, E146, E129, E108, E065, E043, E180, E182
### E180 (2026-12-28 PT, Cycle 142) — T47 (new; cross-cutting T05, T10, T17, T22, T28, T33, T39, T41; geysers, cardiology, number theory, the archive itself)
- **Subject:** Archive-wide calibration axes, deliberately non-T45: journal z-value caliper self-audit (H47.1); hidden-clock index Λ(m) across geysers, Fantasia hearts, M≥5.5 quakes, Riemann zeros, primes ('temporal Lindemann' law H47.2; prime-count Fano vs Montgomery–Soundararajan H47.2b); the Moon as a universal placebo with nonsense-period calibration and a decisive moonlight-visibility test (H47.3/H47.3b); conserved-slow-drift law for hearts (H47.4).
- **Key findings (final):**
  - **H47.1:** first-pass caliper 'bunching' above |z|=1.96/3/5 (P 0.0023/0.0027/7e-5) was a parsing artefact of stated thresholds; refined (2-decimal, non-round) and deduplicated values show none (1.96: 14 below vs 7 above; 3.0: 13 vs 15; ±0.2). Reporting regime change: unique decimal z share >5σ 0.05 (E001–E160, n=38) vs 0.36 (E161–E179, n=459).
  - **H47.2 FALSIFIED:** all 11 sequences with CV<0.15 (10 hearts Λ64 7.5–38.4; Old Faithful Λ12 0.712) violate 'CV<0.15 ⇒ Λ<0.5'. Zeros Λ100=0.0124 (hyperuniform), primes Λ100=0.627, quakes Λ100=3.84. Spearman(CV,Λ4)=−0.917 across classes but −0.14 without hearts (composition); within hearts −0.83 (p 0.003).
  - **H47.2b:** prime-count Fano in windows H=h·log x (x 2e6–1.1e8, h 4–1024) matches MS (log(x/H)+B)/log x, B=1−C₀−log2π, χ²=20.1 on 15 cells; Cramér misses by ≥23.5 SE (calibration of known theory; my P2c Cramér prediction was wrong).
  - **H47.3/H47.3b SURVIVOR:** naive Rayleigh FPR at 300 nonsense periods 20–40 d: quakes 0.43 (0.00 declustered), Old Faithful 0.26, Daisy 0.34. Daisy synodic Z=180.6 and Grand 22.4 (rank 0/300) are moonlight-visibility selection: day 10–16 h Z 0.19/0.40, night 21–05 h Z 555.6/49.3 peaking at full moon; Daisy night share 0.120 (new) → 0.337 (full). Old Faithful night share flat 0.198–0.217; tidal null replicates Hurwitz et al. 2014 out of sample.
  - **H47.4 FALSIFIED:** log Λ64 vs log CV slope −0.70 (law −2); slow and fast RR variability covary (r=0.85), both lower in elderly, fast more so.
- **Structures:** SELECT NULL SCALE LONGMEM PERIOD SPEC
- **Methods / data on box:** notes/cycle142/: prereg.md, ls1_archive_specimen.py, ls2_hidden_clock.py, ls3_placebo_and_primes.py, ls3b_moonlight_test.py, ls4_slow_drift.py, *.out, ls2_results.json, ls3_results.json, ls2b_primes.json, quake_times.npy, geyser_*.npy, entry.md, update_archive.py; .venv recreated (scipy 1.18.1).
- **Open / unexplained:** Daisy M2 rank 0.003 (lunar-day visibility alias?); Old Faithful Λ estimator conflict (0.71 block vs 0.95 lag-sum); cause of post-E161 |z| inflation (√N vs effect size); prime Fano residual sign flip between x≈2e7 and 1.1e8.
- **Related:** E142, E143, E144, E080, E095, E043, E058, E108, E123, E124, E122, E119, E120, E125, E126, E178, E179, E029, E181, E182
### E181 (2026-12-29 PT, Cycle 143) — T47 (S-1 settled) & T48 (new; cross-cutting T04, T10, T13, T15, T24, T28, T29, T30, T45 data, T47)
- **Subject:** Decisive survivor follow-up on Daisy M2/webcam moonlight alias (S-1), plus three non-default cross-archive representations: Diophantine Farey ratio locking (LS-1), nonlinear peak-process rigidity Λ_ext(m) vs IAAFT surrogates (LS-2), and scale-free Renyi 'King vs Peer' order-statistic ratio P=D_1/mean(D_2..D_m) (LS-3).
- **Key findings (final):**
  - **S-1 (T47 H47.3b & I2 SETTLED):** GeyserTimes E==1 is Estimated (exact==0), not electronic. Daisy's M2 (12.42h) and synodic signals are 100% nighttime webcam lunar-day (24.84h, Z=569.8) half-wave visibility aliases: Day exact Z_M2=0.21 (rk 0.667), Visual (wc==0,E==0) Z_M2=0.69 (rk 0.333) vs Night exact Z_M2=36.74 (rk 0.000), Webcam Z_M2=10.94 (rk 0.000).
  - **LS-1 (H48.1 FALSIFIED as universal non-orbital law):** Double-controlled (sideband + 100 permutations) Farey locking is null across continuous non-orbital catalogs (Old Faithful +1.00, Fantasia Y1 +0.26, FRB -0.29, USGS +1.14, S&P500 +0.76, Kepler exact-center +0.04; Josquin control +15.72). Prime gaps (+4.63) recover exact mod-3 arithmetic (p+q≡0 mod 3 boosted: 1/2, 1/5, 4/5; p≡q mod 3 suppressed: 1/4, 2/5). Daisy's +14.76σ (1/2, 1/3 only) is 98.7% (1207/1223) drifting 2× missed eruptions (173→110 min secular drift) slipping past global-median filtering (vanishes under local 21-eruption rolling median; caveat to E180 Daisy Λ).
  - **LS-2 (H48.2a/b SURVIVORS):** Tie-breaking kills Collatz strict-peak hyperuniformity (E[L] 7.11→3.15, L16 0.429→0.975); Earth LOD hits IAAFT 1/f^4 convergence floor. **H48.2a SURVIVOR:** Tie-broken Λ_ext(16) vs IAAFT separates Fantasia Young (1.53–1.91, z=+2.5..+8.7) vs Elderly (1.06–1.37, z=+0.6..+2.8) 10/10 (U=0, p=0.00794), opposite of raw Λ(64) overlap. **H48.2b SURVIVOR:** Riemann zero spacings (N=32,768) show monotonically deepening nonlinear peak hyperuniformity beyond IAAFT (E[L] z=-0.14, L4 z=-1.68, L16 z=-2.94, L64=0.537 vs 1.060, z=-3.96).
  - **LS-3 (H48.3):** Scale-free Renyi P vs 200 size-matched pooled regroupings falsifies US state primate-city excess (medP 0.759 vs 0.610, z=+1.19), classifies Kepler 'peas in a pod' as uniform scale contraction (z_D1=-5.49, z_P=-1.56), and finds unconditional USGS M≥5.5 cluster King excess (+3.29σ; +3.20σ >24h STAI-clean; ETAS k≥5 productivity selection untested).
- **Structures:** WEBCAM LUNAR-DAY HALF-WAVE ALIAS; NON-STATIONARY MISSING-EVENT DIOPHANTINE SIGNATURE (1/2, 1/3); NONLINEAR PEAK-CLUSTERING AGE SEPARATION (H48.2a); DETERMINANTAL/ARITHMETIC PEAK HYPERUNIFORMITY BEYOND IAAFT (H48.2b); SCALE-FREE RENYI KING-VS-PEER DECOMPOSITION (H48.3)
- **Methods / data on box:** notes/cycle143/: prereg.md, s1_geyser_electronic.py, ls1_diophantine.py, ls1_deep.py, ls2_peak_rigidity.py, ls2_deep.py, ls3_king_peer.py, ls3_deep.py, ls3_finish.py, *_results.json, entry.md, update_archive.py
- **Open / unexplained:** GUE vs Riemann zeros on Λ_ext(64) vs IAAFT; full Fantasia (n=20 vs 20) + respiration-FM test for H48.2a; synthetic ETAS k≥5 simulation for USGS medP=1.17–1.40.
- **Related:** E180, E179, E144, E129, E113, E108, E099, E095, E075, E058, E046, E043, E182, E183
### E182 (2026-12-29 PT, Cycle 144) — T48 (S-1 survivor, S-2 settled) & T49 (new; cross-cutting T04, T10, T12, T13, T15, T24, T25, T28, T39, T44, T45 data, T48)
- **Subject:** Decisive survivor tests on Riemann-zero peak hyperuniformity vs CUE/GUE (S-1) and USGS Renyi King excess vs branching ETAS (S-2), plus three monotone/projective cross-archive representations: Elder-Rule 0D persistent homology (LS-1), PGL(2,R) 4-point cross-ratios (LS-2), and local forward-vs-backward record asymmetry (LS-3).
- **Key findings (final):**
  - **S-1 (H48.2b′ MAJOR SURVIVOR — ARITHMETIC BEYOND RMT):** Exact CUE (65×512 ×2, 44×768) and GUE (105×512 bulk + 3 zero-boundary single M=3000 matrices) show ZERO nonlinear peak hyperuniformity vs IAAFT (L64=0.974–1.047, z=-0.76..+0.31; single-matrix M=3000 mean 1.356 vs 1.092). Unfolded Riemann zeros (Riemann–von Mangoldt) retain L64 suppression in 6/6 disjoint height windows (t~8.3k..68.3k, L64=0.417–0.788 vs IAAFT 1.054–1.394, z=-2.43..-4.43, Stouffer z=-7.95).
  - **S-2 (H48.3 SETTLED / FALSIFIED as beyond-ETAS):** Branching ETAS (b=1.0, 0.1-mag discretized, k≥5) fully reproduces USGS M≥5.5 Renyi medP excess at α=0.8–1.0 (all: z=+3.66..+4.64; >24h: z=+4.77..+8.24; α=0 null z=-1.63; continuous α=0.8 drops to z=+0.62, proving both α>0 productivity selection and 0.1-mag quantization act jointly).
  - **LS-1 (H49.1 / H49.1a SURVIVOR):** Elder-Rule 0D PH chirality χ_PH detects sign-flipping topological leverage in S&P500 (+0.100, z=+9.8; -r: -0.102, z=-9.9) and NASDAQ (+0.118, z=+9.4; -r: -0.117) along with volatility-clustering persistence suppression (P z=-12.8/-9.9); absent in symmetric GARCH(1,1) (χ=+0.017, z=+1.5), qualitatively matched by GJR-GARCH (+0.049, z=+4.0). Fantasia χ_PH separates only 3/5 Young from Elderly (unlike E181 Λ_ext(16) 10/10).
  - **LS-1 + LS-3 UNIFIED (H49.1/H49.3):** OMNI solar wind speed exhibits dual monotone-invariant fast-rise/slow-decay arrow across 5/5 solar-cycle years (2016–2024): χ_PH=+0.064..+0.117 (z=+4.0..+8.0), A_up=-0.149..-0.239 (z=-6.2..-15.0), A_dn=+0.185..+0.231 (z=+9.4..+14.0). Monthly sunspots show same sign (χ_hi=+0.109 z=+3.5, A_up=-0.063 z=-2.4). Collatz W=64 A_dn=+0.393 (+5.5σ) caught and killed as 2-adic 2^6 block-edge artefact (vanishes at W=63, 65, 67, 100).
  - **LS-2 (H49.2):** PGL(2,R) cross-ratio u=(d1 d3)/((d1+d2)(d2+d3)) vs IAAFT isolates nonlinear 4-point structure beyond linear ρ_1: Old Faithful explodes to +28.3σ at ρ_1=-0.013 (bimodal alternation), Riemann zeros +5.8σ, Daisy -10.1σ, USGS -3.1σ; CNEOS fireballs match exact Poisson 0.28992 (0.2913, z=-0.2).
- **Structures:** RIEMANN-SPECIFIC ARITHMETIC PEAK HYPERUNIFORMITY BEYOND CUE/GUE (H48.2b′); ETAS PRODUCTIVITY+QUANTIZATION RENYI SELECTION (H48.3 SETTLED); ELDER-RULE TOPOLOGICAL LEVERAGE CHIRALITY (H49.1a); MONOTONE-INVARIANT DUAL SHOCK-DECAY ARROW (χ_PH, A_up, A_dn); COLLATZ 2-ADIC POWER-OF-2 WINDOW ARTEFACT; NONLINEAR PGL(2,R) 4-POINT CROSS-RATIO EXCESS
- **Methods / data on box:** notes/cycle144/: prereg.md, s1_s2_survivors.py, s1b_and_t49.py, deep_dive_t49.py, s1_s2_results.json, t49_results.json, deep_dive_results.json, entry.md, update_archive.py
- **Open / unexplained:** Odlyzko high-zero (t~10^12..10^22) test of H48.2b′; MLE-fitted GJR-GARCH/EGARCH test of S&P500/NASDAQ χ_PH (H49.1a); full Fantasia n=20 vs 20 for H48.2a.
- **Related:** E181, E180, E179, E178, E158, E144, E129, E108, E099, E075, E058, E046, E039, E183
### E183 (2026-12-29 PT, Cycle 145) — T48 (S-1 resolved), T49 (H49.1a → H49.1b), cross-cutting T10, T28, T45
- **Subject:** Decisive tests of E182's two survivors (Riemann-zero nonlinear peak rigidity at Odlyzko heights; equity Elder-rule chirality vs MLE GJR-GARCH) plus a prime-gap "dual" long shot.
- **Key findings (final):**
  - **D-1:** Λ_ext(64)−IAAFT deficit D ≈ −0.5..−0.76 at t 2.5e3–6e4, shrinking to −0.29 at 6.9e5 and 0.00 at 1.13e6 (Spearman +0.69, p=0.0065); 10^12 −0.02, 10^21 +0.45 (z +2.4, single-window outlier), 10^22 +0.14; matched CUE −0.05±0.15. Low-height finite-N_eff transient; corrects E182 generality.
  - **D-2:** S&P 500 χ_PH=+0.107 inside GJR-FHS (frac 0.135) → killed; NASDAQ +0.118 exceeds GJR-FHS and AR(1)-GJR-FHS (0/200, z +2.9/+3.2), excess in low-persistence merges → H49.1b survivor.
  - **LS-1:** prime gaps 1e6–1e12 show no peak-rigidity deficit (D −0.32..+0.25, no trend).
- **Structures:** FINITE-HEIGHT NONLINEAR PEAK-RIGIDITY TRANSIENT (zeros); VOLATILITY-MODEL-CALIBRATED CHIRALITY; NULL
- **Methods / data on box:** notes/cycle145/: prereg.md, c145.py, ls1_primes.py, followup.py, D1/D2/LS1_results.json, *.log, entry.md, update_archive.py
- **Open / unexplained:** decay exponent (1/log vs 1/log²); 10^21 overshoot; NASDAQ excess under EGARCH/HAR and matched window.
- **Related:** E182, E181, E129, E108, E043, E058, E167, E179, E176, E177, E180
### E184 (2026-12-29 PT, Cycle 146) — T50 (new; cross-cutting T47, T39)
- **Subject:** Moonlight and reported aurora colours in Aurorasaurus citizen-science reports (Zenodo 16783265, 2014–2025); GVP eruption start-date lunar check.
- **Key findings (final):**
  - **H50.1 CANDIDATE:** among positive night reports with colours, excluding May 10–12 and Oct 10–11 2024 superstorm nights (n=9,421), moonlight proxy M beta −1.28 (se 0.23, night-clustered z −5.63) for listing red, controls Kp, |mlat|, photo flag, sun altitude, year and month FE. Raw red share 0.429 (M≈0) → 0.246 (M 0.5–1). Holds in photo (z −5.8) and non-photo (z −4.0) reports, all year splits, both latitude halves. Illumination slope strong when moon up (z −3 to −5), weak when moon >15–20° below horizon (placebo alt<−15 z −1.76). Pink null; green share rises.
  - Superstorm nights: moonlight range tiny, May and October disagree; unresolved.
  - GVP 1900+ start dates: synodic Z 4.12 (p=0.016) in 1900–1949 but 0.59 (p=0.55) in 1950+; day-of-month heaping on 1st/15th.
- **Structures:** MOONLIGHT-DEPENDENT COLOUR REPORTING (candidate); OBSERVER-LIGHT SELECTION
- **Methods / data on box:** notes/cycle146/: aurora_*.csv, *_prep/logit/decisive/placebo/robust scripts, *.out, entry.md, update_archive.py; ephem 4.2.1 installed in .venv
- **Open / unexplained:** mechanism (perception vs camera vs labelling); novelty not exhaustively checked; superstorm nights.
- **Related:** E180, E181, E142, E179
### E185 (2026-12-30 PT, Cycle 147) — T50 (C1 momentum)
- **Subject:** Direction test of the Aurorasaurus moonlight red-report deficit using Krisciunas–Schaefer moonlit sky brightness toward poleward / equatorward / east / west sky.
- **Key findings:** KS sky brightness fits better than M (ll −5742.6 zenith, −5746.1 pole vs −5752.3); joint S_pole −1.61 (z −3.16) vs S_eq +0.90 (z +2.18); same sign in 8/8 splits (latitude bands, photo/non-photo, target alt 5/30/50°); E/W placebo z −1.72/−0.24; no directional green effect. Image URLs empty in the public release (photo-level test impossible).
- **Structures:** DIRECTIONAL SKY-CONTRAST MASKING of faint red emission in observer reports (candidate)
- **Methods / data on box:** notes/cycle147/: geom.py, geom2.py, *.out, base_az.csv (moon az, S_* columns), entry.md, update_archive.py
- **Open:** magnetic azimuth; ADS novelty search; independent replication.
- **Related:** E184, E180, E181
### E186 (2026-12-30 PT, Cycle 148) — T50 (C1 momentum)
- **Subject:** Camera-free replication of the C1 moonlight red-report deficit in the Kyoto historical aurora database; display-brightness interaction in Aurorasaurus.
- **Key findings:** Historical red candidates (n=87 with phase) uniform in lunar phase (mean illuminated fraction 0.501, z +0.02; red−white p=0.30). Aurorasaurus ml×E z +0.33, ml×Kp z +1.48 (not significant); terciles −1.56/−1.63/−0.72. Silverman catalogue lacks colour fields. Lunar-age filtering of aurora records is already standard in historical studies.
- **Structures:** BRIGHTNESS-REGIME DEPENDENCE of observer masking (suggested only)
- **Methods / data on box:** notes/cycle148/: kyoto/*.csv + analyze.py, silverman/*.txt, bright.py, entry.md, update_archive.py
- **Open:** H50.3 with independent 630 nm intensity; ADS search.
- **Related:** E184, E185, E180
### E187 (2026-12-30 PT, Cycle 149) — T51 (T45 × T08 × T35)
- **Subject:** Six reading frames and synonymous layer of coding DNA; simultaneous tropical cyclone intensity changes.
- **Key findings:** 7 organisms, 26,052 coding interiors. Canonical cross-species arrow r +0.687 at d=2–5; alternative frames vs canonical −0.104 to +0.180 across all bands. Adjacent alternative-frame conservation largely reproduced by whole-codon shuffling. −1 at d=2–5 predicted by canonical projection r +0.631. Synonymous third bases: no consistent shared arrow. Distant same-hemisphere cyclones (≥4,000 km): daily intensity-change r +0.043 vs null +0.014.
- **Structures:** INHERITED DIRECTIONALITY UNDER RESEGMENTATION
- **Methods / data on box:** notes/cycle149/: frames.py, summarize.py, check.py, decompose.py, final_control.py, projection.py, cyclones.py
- **Open:** origin of canonical protein arrow; viral or noncoding frames untested.
- **Related:** E020, E098, E132, E160, E164, E168, E179
### E188 (2026-12-31 PT, Cycle 150) — T52 (T45 × T13 × T16 × T36 × T35)
- **Subject:** Structural-boundary model of directional order in proteins, Bach chorales and prose; universality of the Waldmeier effect in physical pulses.
- **Key findings:** 993 PDB chains, split into training and test halves. Independent emissions conditioned on secondary structure and distance to segment ends predict seven-proteome asymmetry with r +0.269 (d=1), +0.675 (d=2–5), +0.450 (d=6–12). Boundary model projection onto music and prose asymmetry ≤0.177 across reported bands. Rise-time correlations with amplitude: cyclones +0.231, rivers +0.244, geomagnetic storms +0.029, sunspots +0.105; no universal Waldmeier effect.
- **Structures:** PARTIAL STRUCTURAL-POSITION EXPLANATION OF PROTEIN DIRECTIONALITY; DOMAIN-DEPENDENT PULSE TIMING
- **Methods / data on box:** notes/cycle150/: prereg.md, fetch_pdb.py, pdb/, proteins.py, protein_followup.py, combined.py, language_music.py, pulses.py, pulse_controls.py
- **Open:** remainder of protein arrow, especially d=1 and d=6–12.
- **Related:** E077, E135, E164, E168, E170, E177, E179, E187

### E189 (2026-12-31 PT, Cycle 151) — T53 (T01 × sieve/covering)
- **Subject:** Computational extension of A389839 (Erdős #854): smallest even difference that does not occur between consecutive integers coprime to p_n#.
- **Key findings:** Restricted-covering solver reproduces OEIS a(2..12) and h(n). Computed a(13)=76, a(14)=86, a(15)=98, with three-way agreement. The values were already in Ziller 2020 (arXiv:2007.01808), which is exhaustive to k=44, so the result is not new. The OEIS entry lacks that reference.
- **Structures:** RESTRICTED CRT COVERING (known)
- **Methods / data on box:** scratch/e189/: gap.c, gap2.c, direct.c, indep.py, chunk_*.json (OEIS metadata of 326 Erdős-linked sequences), entry.md
- **Open:** H53.1 A343507 × A375077 shared k.
- **Related:** E006–E013, E183

- E190 (2026-12-31, T54): Erdős #307 weakened coprime no-1 variant. Null search (K≤9), reciprocal-mass bound |U|≥59, two-final-element linear reduction x=(b0²+n_b a0)/D, y=(a0²+n_a b0)/D, D=d(P0)d(Q0)−n(P0)n(Q0). Sylvester-greedy defect recursion. scratch/e190/.

- E191 (2027-01-01, T55): Open circulant weighing matrices CW(n,s²), n≤1000 — arbitrary-subgroup orbit search (cyclic + 2-generated, 3–28 orbits), 520/1,730 open cases touched, no proper matrix; improper CW(609,49) lift only. Structures: ORBIT-UNION SEARCH (known method, broader subgroup sweep). Methods/data: scratch/e191/ (orb.c, run.py, run2.py, proper.py, stats.py, cwm.json, run*.log). Related: E189, E190.


- E192 (2027-01-01, T56): LJCR covering records vs Z_v-cyclic orbit simulated annealing (cyc.c/cyc2.c). Wayback table snapshot last updated 2026-04-21 (9,482 entries; 4,527/8,759 improved since 2022 GitHub data). 652 targets (t 3–5, k 5–10, v 22–64), 141 runs — no record beaten; closest C(32,5,3) 17 orbits=544 vs 568, 3/155 uncovered. Structures: CYCLIC ORBIT COVERING SEARCH (known method). Methods/data: scratch/e192/ (cyc.c, cyc2.c, parse.py, targets.py, drive.py, round2.py, pilot.txt, long_*.txt, table2026.html, cur2026.json). Related: E189–E191.


- E193 (2027-01-01, T56): Exact orbit ILP (HiGHS via uv venv) for group-invariant coverings: Z_n + 0–2 fixed points, multiplier subgroups of order 2–6; 157 LJCR cases (t 3–4, k 5–8, v 20–45), 34 proven symmetric optima, none ≤ record (min ratio 1.014). Retrieved: LJCR Zenodo v1.2 (2026-04-24); github luizbizzio/covering-designs v1.3.0 (2026-12-28) large-k t=3 records beyond LJCR. Structures: ORBIT ILP / KRAMER–MESNER-STYLE COVERING (known method). Methods/data: scratch/e193/ (orbilp.py, sweep.py, sweep.jsonl, .venv with highspy). Related: E191, E192.


### E194 (2027-01-02 PT, Cycle 156) — T57 (rivers × phylogenetics tree shape)
- **Subject:** Aldous β-splitting trees vs Tokunaga self-similar river networks and the critical Tokunaga model.
- **Key findings:** β-splitting with −2<β<−1.5 is numerically Tokunaga: (a,c) = (1.015, 2.19) at −1.55, (1.04, 2.40) at −1.6, (1.077, 2.657) at −1.65, (1.12, 2.98) at −1.7, (1.26, 3.92) at −1.8; ln c/ln R_B ≈ −1−β. Yule (β=0) not Tokunaga, R≈3. US river average (a≈1.1, c≈2.6–2.7) on the curve at β≈−1.65; critical Tokunaga a=c−1 off by ~0.5.
- **Structures:** ONE-PARAMETER BRANCHING CURVE SHARED BY PHYLOGENY MODELS AND RIVERS (candidate C2)
- **Methods / data on box:** scratch/e194/: bs.py (β-splitting sampler + Strahler/Tokunaga counts; args beta N seed), sweep.jsonl, fine.jsonl
- **Open:** H57.1 junction split law in DEM networks; H57.2 per-basin (a,c).
- **Related:** E146, E153, E188
