R={}
R['E086']=("T19 sea-level acceleration (NOAA LSA altimetry 1992-2025)",
 "Quadratic acceleration 0.078 mm/yr² (0.072 for 1993-2018; 1σ≈0.007-0.013) vs published 0.08; rate ~2 -> ~4.5 mm/yr; >0 for TOPEX drift d in [-1,+2] mm/yr (min 0.056); zero only at d≈-2 mm/yr. E087 corrects comparator (Nerem raw 0.097).",
 "CHANGE SYSCORR","notes/cycle48/fit1.py.","NOAA TOPEX handling; post-Feb-2025 data.","E087")
R['E087']=("T19 hinge vs quadratic null",
 "Hinge/quadratic RSS ratio 0.802; p≈0.005-0.01 against quadratic+realistic noise; preference concentrated in 2010-12 La Niña dip/rebound and TOPEX-A calibration; EOF-ENSO removal -0.033 vs linear ONI -0.003; Nerem raw 0.097/final 0.084 (Pinatubo +0.020).",
 "CHANGE LONGMEM WINDOW SYSCORR","notes/cycle49/hinge_null.py; notes/cycle48/merged.npy.","Second altimetry series.","E086,E119,E120")
R['E088']=("T20 Arctic September sea-ice 'pause'",
 "2005-2024 trend -0.356 Mkm²/decade (p≈0.08; paper -0.35); 2007-2026 -0.03 (p≈0.84). Pre-specified final-window flat p 0.0013-0.0016 (φ 0.19), any-window 0.027 under linear+AR(1).",
 "CHANGE WINDOW","data/N_09_extent_v4.0.csv.","0803 vs 0051 homogeneity.","E089,E090,E122")
R['E089']=("T20 forced-response nulls",
 "Expected 2007-2026 slope -0.92 to -0.99 Mkm²/decade (vs -0.74 linear); P(final-20-yr slope≥-0.034) 0.0002-0.002; linear-in-time fits best by AIC (-59 vs -56 cumCO2, -54 smoothed GMST, -40 raw GMST). Contrast with England 2025 ≈20% was attributed to noise memory -- corrected in E090 (different event definition).",
 "CHANGE LONGMEM WINDOW","(inline).","","E090")
R['E090']=("T20 how much low-frequency noise makes the pause unremarkable",
 "P≈0.2 for flat 2007-2026 window (slope -0.034) needs τ=10-40 yr AR(1) component sd ≈1.0-1.5 Mkm² (≈90% of residual variance); REML-best (τ20, sd 0.53) gives P≈0.05/0.02; England's 2005-2024 definition gives 0.02-0.07 (short-memory), 0.11-0.23 (with multidecadal). Corrects E089 gap attribution.",
 "LONGMEM WINDOW SPEC CHANGE","notes/cycle52/lowfreq.py.","England SI model spread.","E089,E119,E120,E122")
R['E091']=("T21 steadiness of geomagnetic dipole decay",
 "IGRF-14 1900-2025: 8.32->7.69 ×10²² A m² (-7.6%; LS -6.3%/century); recent -4.2...-5.5%/century since 2005 (-4.8..-5.2 since 2000/2010); 5-yr rates -2.6 to -9.7%/century; non-dipole power share 3.3%->7.1%; Gubbins g10 slope 2.28±2.72 nT/yr vs Finlay 2.74±42.32 nT/yr; Suttie ≈11.9 nT/yr.",
 "WINDOW CHANGE","notes/cycle53/dipole.py.","Pre-1840 slope under error treatments.","E092-E094")
R['E092']=("T21 modern decay vs Holocene field models",
 "Modern century -6.0% (gufm1 1890-1990) at/beyond fastest in CALS10k.2 (max -5.7%, 0% as fast) and HFM; ARCH10k.1 2.0%; smoothing gufm1 sd 50-100 yr -> -3.5...-4.7% (inside 1-5th percentile): conclusion depends on model resolution.",
 "WINDOW SCALE SPEC","notes/cycle53/korte2006.pdf.","Effective resolution.","E091,E093")
R['E093']=("T21 ArchKalmag14k.r ensemble",
 "256 members: ≈6.6% of pre-1590 centuries ≤-6.03% (3.5% for 1000-1500 CE); own 1850-1950 -6.85±2.40%; smoothed models 0%. ~78% of spread = posterior uncertainty.",
 "SPEC SCALE","(inline).","","E092,E094")
R['E094']=("T21 prior vs posterior",
 "Downloadable .r model uses different hyperparameters (alpha_dip 39.00, tau_dip 171.34 yr, gamma -38.00) than the paper's Table 2 (γ01 -426.33 µT, αDP 28.66, τDP 183.22 yr); .r prior alone gives P(≤-6.03%)=7.0%, so pooled 6.6% is essentially the prior; data-rich 1000-1500 CE posterior sd(g10) 0.92 vs prior 3.31 µT, fraction 3.5% vs prior 7-8.5%. Corrects E093 (2.2% prior check).",
 "SPEC","notes/cycle56/ak_paper.md.","Generation of the .r ensemble.","E093")
R['E095']=("T22 lunar phase vs global M≥5.5 earthquake timing",
 "1973-2025, 15,718 GK mainshocks: fortnightly Schuster p 0.88, monthly 0.49; cosine amplitude >≈3-4% of mean excluded (~95%); undeclustered iid-Schuster fortnightly p 0.007 reduced to 0.065 by cluster-phase null; b difference +0.014 (-0.015...+0.042).",
 "NULL PERIOD CLUSTER","(inline cluster bootstrap).","M≥5.0 power; tidal stress per event.","E080,E121,E122")
R['E096']=("T23 Mauna Loa CO2 seasonal amplitude",
 "Amplitude +15-17% (range 13-17%) 1960-2025 (0.15±0.03 ppm/decade; Graven 15±5%); 0.30±0.08 (1959-85) vs 0.13±0.07 ppm/decade (1986-2025); hinge not preferred (p≈0.5-0.6); PDO r≈0.5; 1959-2019 slope 0.178±0.033 vs Jin 0.22±0.034 unresolved.",
 "CHANGE WINDOW PERIOD","data/ccgg/trends/co2/co2_mm_mlo.txt; notes/cycle58/amp_thoning.csv.","Scripps-only record.","E097")
R['E097']=("T23 PDO covariate, Barrow",
 "MLO amplitude vs PDO r 0.53 (random-phase p<2e-4); with PDO the post-1985 slowdown disappears (0.065->0.182 ppm/decade; break p 0.19; forking-path caveat); Barrow +34% 1975-2025 (0.96 ppm/decade ≈0.096 ppm/yr), ~2.6× MLO's relative rate, no slowdown, late acceleration p 0.08-0.41.",
 "CHANGE WINDOW LONGMEM","notes/cycle59/placebo.py; cycle58/pdo.txt.","Placebo covariates.","E096")
R['E098']=("T24 'peas in a pod' vs detection thresholds",
 "689 KOI systems / 1,027 pairs: adjacent log-radius r=0.573 (Weiss 0.65); hard-cut detection null r≈0.07-0.20; universal power law needs α=3 (marginal KS D 0.31); non-adjacent r 0.561; adjacency adds +0.026 once period separation controlled; |Δlog R| grows 0.17 dex per dex period ratio. Null range revised in E099.",
 "SELECT POWER SPEC","(inline).","DR25 completeness.","E099")
R['E099']=("T24 flexible radius distribution, soft threshold",
 "Flexible universal distribution r≈0.17; soft completeness ramps give r≈0.24-0.39 (gap 0.18-0.33, ≥6σ), so E098's 0.07-0.20 understated detection; valley-straddlers halve period-separation slope (0.172->0.087). Detection may contribute ½-⅔ of r.",
 "SELECT SPEC","notes/cycle60/koi.csv.","True completeness for multis.","E098")
R['E100']=("T25 record-breaking temperatures, Central England",
 "1772-2025: record highs 1990-2025 3.2× iid (181.5 vs 55.7 per 365 days; perm null 56.2±13.6), lows 0.18× (10); 2016-2025 4.5×/0.07×; smooth mean shift + permuted residuals reproduces both (P 0.13-0.58) -- Gaussian version gives 137; light/negative-skew tails make records drift-sensitive.",
 "CHANGE WINDOW POWER","notes/cycle62: records.py, drift_null.py; data/meantemp_daily_totals.txt.","HadCET homogeneity.","E101,E102,E122")
R['E101']=("T25 empirical vs Gaussian drift, out-of-sample trend",
 "Empirical-residual 169.6 vs Gaussian 137.2; winter GPD ξ -0.26 vs -0.13; NH-scaled β (1850-1989) underpredicts local warming (0.58-0.67 vs 0.91 °C) and highs (139-154 vs 180, P 0.02-0.09). 'Mean shift sufficient' holds only for the locally observed shift.",
 "CHANGE WINDOW SPEC","notes/cycle63 + HadCRUT5 NH series.","","E100,E102")
R['E102']=("T25 regional predictors",
 "Europe/France predictor fitted 1850-1989 predicts 0.65-0.85 vs observed 0.82 °C and reproduces 1990-2020 highs (P 0.27-0.90); every predictor collapses with 1900-1989 fits (shift 0.32-0.56, P≤0.09); regions warmed 0.10-0.53 °C more than own pre-1990 NH scaling. Fit window dominates.",
 "WINDOW SPEC","notes/cycle64/h255_*.py.","Regional series through 2025.","E101")
R['E103']=("T26 neutron lifetime beam-bottle gap",
 "UCN traps 878.3±0.4 s (χ² 24/7, mostly SEREBROV 18); proton beam 888.0±2.0 s; gap +9.6±2.1 s (4.6σ); J-PARC electron beam 877.2±4.2 s (2.3σ from proton beam); λ route splits same way (A-asymmetry predicts 877.5-880.3 s; a-correlation 884-890 s; λ groups differ 3.0σ); magnetic traps ~2.2 s below material (2.9σ).",
 "SYSCORR SPEC","notes/cycle65/tau.py.","Contested J-PARC systematics.","E104,E105")
R['E104']=("T26 τ-λ constant",
 "τ(1+3λ²)=5172.3±3.1 s (HT2020; E103's ±1.1 was before δ_NS); no input variant moves λ-route τ by >0.5 s; PERKEO III within 0.1-0.4 s of 878.3, aSPECT 2024 within 1.6-1.8 s of 888.0.",
 "SYSCORR","notes/cycle66/constant.py.","","E103,E105")
R['E105']=("T26 detected particle vs side; aCORN",
 "Proton-counting beams 888.1±2.0 s; electron-detection pattern rests on J-PARC alone (P=0.05 floor; 0.65σ without) -- H26.1 retired untestable; aCORN λ shift 0.0084 (≈11 s τ-equivalent); A-vs-a λ gap 3.0σ (3.3σ with aSPECT 2024; 2.5σ old treatment).",
 "SYSCORR SELECT","notes/cycle67/h261.py.","Nab first a; BL2.","E103,E104")
R['E106']=("T27 solar cycle: clock or random-walk phase",
 "Dicke ratio SILSO cycles 1-25: maxima 1.09, minima 2.22 vs clock ≈0.46, random walk ≈1.65-1.72; clock+iid rejected (MC P 0.001 maxima, <2e-5 minima; 2ΔNLL 5.5, 22.4); walk σ_w ≈0.5-0.7 yr + ≈0.6 yr jitter fits maxima within ~1.5σ.",
 "PERIOD LONGMEM","notes/cycle68/dicke.py.","Random-walk formula 4-9% below sim.","E107,E077,E122")
R['E107']=("T27 clock with correlated jitter",
 "Clock+AR(1) jitter fits as well as walk (2ΔNLL -1.33 at ρ 0.66 maxima; -0.06 at ρ 0.92 minima) but needs ρ≳0.3 (maxima), ≳0.6 (minima); N=25 cannot separate ρ≈0.9 clock from walk; N=84 rarely (18% of sims).",
 "PERIOD LONGMEM","notes/cycle69/ar1_fit.py.","14C epochs.","E106,E120")
R['E108']=("T28 Riemann zeros vs GUE (BBLM correction)",
 "First 2,001,052 zeros (t≤1.13e6, N_eff 2.0-2.7): BBLM 1/N_eff² correction has right shape/sign (χ² vs GUE drops ~3×) but amplitude A=0.61-0.73 (many σ below 1); Λ=1.573151, C=1.47211 reproduced; spacing variance 0.1609->0.1671 vs GUE ≈0.180.",
 "SCALE","notes/cycle70/spacing.py.","","E109-E111")
R['E109']=("T28 BBLM windows; block scatter",
 "BBLM windows E=2.504e15 (N_eff 7.74) and 1.307e22 (N_eff 11.30) -- corrects E108 conflation. Block sd of A is 0.185 (B=2e4) of multinomial sd vs GUE sim 1.13: specific to zeros; Σ²(L) plateau 0.36-0.44 (Berry 0.392) vs GUE ≈1.05 at L=1000.",
 "SCALE","notes/cycle71/h282.py.","","E108,E110")
R['E110']=("T28 height dependence of block suppression",
 "s² block-variance ratio at B=1000 rises 0.0065 -> 0.0122±0.0017 over 22 windows (t 1e4->1.1e6; Spearman +0.89 vs L_max); toward GUE (≥0.087); adjacent-spacing corr zeros -0.356/-0.350/-0.347 vs GUE -0.310 and CUE -0.309 (not remembered -0.27).",
 "SCALE LONGMEM","notes/cycle72/h283.py.","","E109,E111")
R['E111']=("T28 trend not marginal drift",
 "Quantile-matching to common p(s) leaves ρ +0.88 vs +0.89; var(s) 0.1615->0.1676 (Spearman +0.99); B·ratio for s² keeps growing through B=3000 (low 7.4->10.5, high 13.1->18.8; GUE ×2.4 per 3×B) -- no plateau; corrects E110's prediction.",
 "SCALE LONGMEM","notes/cycle73/h284_marginal.py.","Stationary high-t sample.","E110")
R['E112']=("T29 Zipf exponent for US cities depends on unit",
 "135 largest MSAs: Gabaix-Ibragimov ζ 1.11±0.14, Hill 0.99±0.09; 135 largest incorporated places ≈1.44±0.18 (Hill 1.47±0.13); 19,476 places: lognormal rejected (KS D 0.043), 322 vs 240 places >100k; power law vs truncated lognormal indistinguishable above ~58k (Vuong z -0.33).",
 "POWER SPEC SCALE","notes/cycle74/zipf_cities.py.","Eeckhout sample; historical delineations.","E113,E065,E044")
R['E113']=("T29 Urban Areas and range-matching",
 "2,611 UAs: above 402k Hill ζ=0.994 (UA ±0.098 n=103; MSA ±0.086 n=134) vs places 1.50±0.22; UA slope flattens (0.94 >191k, 0.82 >100k, 0.74 >12k, 0.70 >5k) vs Rozenfeld 0.97±0.06 (verified AER); single PL passes KS (p≈0.16) but fails tail (P≈0.001); H29.3 not supported.",
 "POWER SPEC SCALE WINDOW","notes/cycle75: ua.py, ua_fix.py, curv.py.","Rozenfeld data year.","E112")
R['E114']=("T30 Atlantic tropical-storm counts by duration (HURDAT2 1851-2025)",
 "Landsea 2010 split reproduces for 1878-2008 (short ≤2 d +2.89/century p<0.001; longer +1.51 p 0.11; theirs +2.79, +1.13); extending to 2025: longer-lived +2.57 (p 0.002); VK11-adjusted hurricanes 1878-2025 -0.30 (p 0.62), 1900/1903 starts +1.3-1.4 (p≈0.03). Era means short-lived 0.59->4.81/yr, >2 d 8.09->11.81/yr.",
 "WINDOW SELECT CHANGE","notes/cycle76/dur.py, trend.py, hu.py, scan.py; data/hurdat/.","Adjusted >2-day series past 2008.","E115,E116,E122")
R['E115']=("T30 where the post-2005 rise lives",
 "Rise +3.27/yr (2005-25 vs 1966-2004): +1.47 TS-peak, +1.80 hurricanes, subtropical flat; with block bootstrap >2-day trend survives (1878-2022 +2.41/century p 0.005-0.011; AMO covariate +1.67 p 0.003) but VK11-adjusted hurricane trend from 1900 does not (p 0.05-0.11; AMO +0.30 p 0.57). 1966-2025 >2 d +8.43/century (p 0.004).",
 "CHANGE LONGMEM WINDOW SELECT","notes/cycle77: split.py, amv.py, sens.py, k90.py.","Detection-adjusted >2d series.","E114,E116")
R['E116']=("T30 threshold-crossing test",
 "Counts rose by similar factors at every duration 1-10 d (1.24-1.72 per bin; >2/3/4/6 d ×1.38/1.43/1.34/1.30); duration distribution unchanged (KS p 0.95); only ≤1 d bin stands out (×2.46); threshold crossing ≲0.7 storms/yr (≲20% of +3.27/yr).",
 "SELECT SCALE","notes/cycle78/h303.py, share.py.","Scatterometry revisions.","E115,E122")
R['E117']=("T31 football home advantage without crowds",
 "35,053 matches, 10 leagues, 2015-16 to 2023-24: closed-door home goal difference -0.11±0.03 vs ~0.33 baseline; away-home yellows 0.295->0.012->0.271 (pre/ghost/post); yellows per foul home/away ratio 1.115 -> 1.026 -> 1.113; goal diff 0.340->0.203->0.295.",
 "WINDOW HETERO","notes/cycle79/ha.py, ha2.py, ha3.py, data/*.csv.","Per-match attendance.","E118")
R['E118']=("T31 heterogeneity and permitted-crowd windows",
 "DL RE -0.116±0.034 (τ 0.068, Q 15.1/9 df, p≈0.09, I² 0.40; placebo Q 2.8-11.3); card effect homogeneous (RE -0.269±0.027, Q 7.4); window matches +0.045±0.075 vs closed -0.136±0.029 (diff +0.18±0.08, ~2.2σ).",
 "HETERO WINDOW","notes/cycle80/h313.py, h312_windows.py.","Attendance.","E117")
R['E119']=("T32 recent acceleration in global surface warming (GISTEMP)",
 "Hinge 2013-14, slope ≈0.16 -> ≈0.37-0.40 °C/decade (ENSO lag 3, AOD lag 7 removed); bootstrap p≤0.003; annual no-covariate p 0.13 (to 2023), 0.027-0.029 (2024-25); covariate trend 0.190 °C/decade; p vs fixed φ: 0.114 (φ 0.7), 0.25 (0.8) -- header 'fails at φ≥0.7' corrected by E120 (fixed-φ test, not data-driven).",
 "CHANGE LONGMEM WINDOW","notes/cycle81: load.py, lags.py, hinge.py, annual.py, memory_sens.py.","Beaulieu-model raw rerun.","E120,E087,E090,E122")
R['E120']=("T32 acceleration vs long-memory nulls",
 "Survives fractional d 0.36 (p 0.010), AR(1)+20-40-yr component (p 0.015-0.04), worst case found ≈0.07; AR(1) φ 0.47; hinge LR 21.3-21.5; solar term moves post-2013 rate 0.372->0.366 °C/decade; 2023-25 ≈0.11 °C above hinge model (joint p 0.26). Corrects E119.",
 "CHANGE LONGMEM WINDOW","notes/cycle82: reml_models.py, lr_longmem.py, profile_oos.py, solar.py.","Independently constrained low-frequency null.","E119,E090,E122")
R['E121']=("T33 global M≥7 rate vs Shearer & Stark 2012",
 "ComCat 1900-2026 (1,621 events M≥7): declustered counts to 2011-08-13 M≥7 738 (paper 759), M≥7.5 338 (330), M≥8 83 (75), M≥8.5 14 (16); K bins (3,12),(1,7) match; no declustered test rejects at 0.05 except M≥8 multinomial 0.026 (0.38 to 2026); out of sample M≥8 0.744->0.784/yr (12 events vs 11.4); burst 1.445/yr (2004.97-2011.2) not persisting; M≥7 6.61->7.77/yr (×1.18, P 0.058), M≥7.5 3.03->3.92 (×1.29), ×1.06 vs 1990 baseline.",
 "CLUSTER WINDOW SELECT NULL CHANGE","notes/cycle83: usgs_m7_1900_2026.csv, poisson_tests.py, rates.py, baseline.py.","Power; magType audit (H33.1).","E074,E095,E122")
R['E122']=("T34 cross-archive 'window-position' (Haar τc) and coupling long shots",
 "Haar crossover τc: GMST 8 yr (H -0.07/+0.53), sea ice 6 yr (-0.41/+0.76), LOD none (H +0.42), CET none (H -0.28), sunspots none, Niño3.4 none (-0.56), storms none, quakes none (-0.55); pre-registered P1a holds 6/8 (fails CET, storms), P1b 2/3 (sea-ice 20 yr vs τc 6); GMST H_above 0.53 vs linear+AR(1) 0.17-0.37 and quadratic 0.26-0.67; five coupling long shots null (LOD->quakes lag 0 r +0.28 p 0.12; sunspots<->quakes r -0.15 p 0.59; sunspots<->storms -0.15 p 0.22; LOD->GMST +0.31 p 0.29); quake counts Poisson-like (dispersion 0.97).",
 "SCALE LONGMEM WINDOW NULL CHANGE","notes/cycle84: haar.py, couple.py, ls3b.py, ls7.py, prereg.md, load.py.","Monthly τc for sea ice and storms; longer LOD series.","E081,E088,E090,E100,E106,E114,E119,E121")
