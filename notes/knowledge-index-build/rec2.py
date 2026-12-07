R={}
R['E043']=("T10 prime gaps up to 1e9: Cramér vs Hardy-Littlewood",
 "Full HL inclusion-exclusion predicts every consecutive-gap count 2-212 to residual spread 0.8-1.0×√N (Poisson-like) in 5 decades; Brent 1974 Table 2 39/40 exact; OEIS records ≤1e9 30/30; one-term ORW 9-19% low at g≤40 (obs/pred 1.10-1.23), 2-10× high at g≥120; CSG max ratio 0.9206.",
 "SCALE","tos_full.py (HL integrals); notes under notes/cycle*? see paths.","Beyond 1e9 (E058); phase-transition preprint arXiv 2605.23014.","E058")
R['E044']=("T05 Benford: which datasets conform",
 "USGS energies 2020-24 M≥4.5 MAD 0.089 (continuous GR α=5/3 still 0.032); country pops N=217 compatible (χ² p 0.47); CODATA 2022 N=355 MAD 0.017 (χ² p 0.11); log-uniform/wide products pass, linear-uniform/narrow fail.",
 "POWER SPEC SELECT","notes/cycle6/benford_test.py.","Cities, rivers not fetched.","E045,E053,E062,E112")
R['E045']=("T05 MAD(α) and CODATA rescale",
 "MAD minimised at α=1 (exactly 0), grows with |α-1|; integer SI rescale leaves CODATA MAD 0.017216 (355/355 digits unchanged); continuous 10^U rescale MAD mean ≈0.0125; stacked non-decade factors 0.005187; bootstrap tail prob ≈0.10 (soft fail).",
 "POWER SCALE","h51_mad_alpha.py, h53_codata_rescale.py.","","E044,E053")
R['E046']=("T04 Collatz total stopping times vs random-walk heuristic",
 "n<1e7: σ_T/ln n within ~0.3-1.3% of Lagarias 6.95212; σ_C 10.428 (~1.5% deficit); maxima (837799,524),(8400511,685) match published; mod-8 residue bias; frac(σ_T≥avg heuristic)≈0.46; σ_C/σ_T≈1.497. 1-1.5% is an offset, not a rate gap (E051).",
 "PERIOD SCALE","notes/cycle8/collatz_stopping.py.","","E051,E060,E061")
R['E047']=("T09 Landauer bound confirmation",
 "Landauer energy at 300 K 2.870979 zJ = 0.693147 kT; Jun 2014 0.71±0.03 kT (control 0.05±0.03); Hong 2016 nanomagnets ~1.5σ (best) to ~2.3σ (5-trial mean) above bound.",
 "SCALE","landauer_bound.py.","Norton no-go vs Jun parameters; quantum margins.","E056,E057")
R['E048']=("T11 subcritical branching mimics criticality",
 "σ=0.95 Poisson GW: log-log OLS slopes -1.51 (s≤50), -1.49 (s≤20), -1.52 (s≤60) vs Beggs -1.50±0.008; Clauset KS rejects pure PL at σ=0.95 (p=0.00), passes σ=1.00 (p=0.98, α̂≈1.49); Beggs σ̂=1.04±0.19 includes 0.95.",
 "POWER MIMIC WINDOW","branching_avalanches.py, truncated_array.py.","Beggs raw histograms.","E054,E055")
R['E049']=("T03 SH0ES vs CCHP: calibrator subset effect",
 "CCHP 11-SN subset lowers H0 by ~1.1 km/s/Mpc (17th percentile of random subsets; Riess 2024 Table 4 implies -1.3, 72.54->71.2); M_B-distance slope |≤0.023| (Freedman 0.082 not reproduced). Subset null later matched on distance (E070: P 0.27-0.37; 'ivw 73.37' was a weighting artefact).",
 "SELECT SPEC","notes/cycle11/subset_h0.py.","","E070")
R['E050']=("T12 Earth-size HZ planets in the confirmed catalog",
 "16 conservative (24 optimistic) 0.5-1.5 R⊕ HZ planets, 14/16 Teff<4000 K, 9 RV 7 transit; Bryson 2021 η⊕ 0.37(+0.48,-0.21)-0.60 cons., 0.58-0.88 opt.; literature spans >order of magnitude. 16 later corrected (E059): excluded TRAPPIST-1 e/f/g by 2600 K floor -> ~16 (13-19).",
 "SELECT SPEC","notes/cycle12/hz_catalog.py, catalog_rade.csv, hz_counts.json.","","E059,E064")
R['E051']=("T04 Collatz offset vs slope",
 "σ_T(n) = 6.952 ln n - 1.39 (±≈0.02) for 1e4-1e18, leading coefficient agrees with 6.95212 to 0.02%; variance slope 101.1 vs BRW 101.9; departure sits below ~1e6. Excess decade scatter later shown real (E060).",
 "SCALE PERIOD","notes/cycle13/collatz_big.c.","","E046,E060")
R['E052']=("T07 Cogitate IIT vs GNWT scorecard",
 "Both theories 'substantially challenged'; 256 collected, 25 duration-tracking posterior electrodes, 0/655 PFC electrodes onset+offset, 12 vs 472 V1/V2 vs PFC electrodes for connectivity; φ itself not computed.",
 "NULL","notes/cycle14: scorecard.md, PDFs.","ROI audit (E071).","E071")
R['E053']=("T05 power-law Benford span",
 "Truncated power-law Benford MAD does NOT vanish with decade span; depends on window start (E045's MAD_th specific to start 10^11.55).",
 "WINDOW POWER","h55.py, h55b.py.","","E045,E062")
R['E054']=("T11 lifetime exponent and crackling relation",
 "Critical GW on short windows: τ_t≈1.5-1.66, γ≈1.5-1.7 (not 2,2); crackling fails by ~0.4-0.5; σ=0.95 vs 0.90 indistinguishable; separation needs windows beyond ~1/(1-σ) generations.",
 "POWER MIMIC WINDOW","crackling.py, exact_lifetime.py.","","E048,E055")
R['E055']=("T11 frame binning",
 "Binning k generations/frame steepens lifetime slope -1.5 (k=1) -> -2 (k=2) -> -2.3...-5 (k=4-8) for critical and subcritical; crackling mismatch ≤0.07 at k=2 for σ 0.95-0.99.",
 "POWER MIMIC SPEC","isolated_binning.py.","Continuous-time delays.","E054")
R['E056']=("T09 Jun 2014 vs finite-time optimum",
 "Proesmans '3.11× optimum' = conversion of Jun's a=1.39; idealised sim of Jun's protocol a≈1.75-1.99 (25-43% above measured), control 1.49 vs 1.48 measured; with update/delay erasure 1.60-1.66 but control 1.27-1.29. See E057 correction.",
 "SPEC","notes/cycle18/bounds.py.","","E057")
R['E057']=("T09 deterministic Fokker-Planck check",
 "Modelled a≈2.0-2.15 (τ 2-16), control 1.49-1.54, two methods agree within 1-2%; tilt stage 1.08 of 2.07; barrier lowering ≈0.74; no tilt amplitude brings a below ≈1.44-1.49; τ(⟨W⟩-ln2) levels at 2.044±0.06 (τ=16). Corrects E056 range.",
 "SCALE","notes/cycle19/fp_jun.py.","Jun Fig. 4 digitisation; tilt calibration.","E056")
R['E058']=("T10 HL at 1e12, 1e15, 4e18",
 "Full HL predicts all 106 even gaps ≤212 within residual sd 0.95-0.96 √obs at 1e12 and 1e15 (own sieves) and 0.94 using TOS counts to 4e18 (|z|<2.5); 9/10 cross-range correlations p>0.1 (one p=0.007 not surviving 10 tests).",
 "SCALE","notes/cycle20/wsieve.c.","Spot-check near 1e18.","E043")
R['E059']=("T12 Kopparapu coefficients and error-bar MC",
 "Count 13-19 (5-95%), means 14-18; 4800-6300 K window ~1 (0-2); E050's 16 silently excluded TRAPPIST-1 e,f,g (Teff 2566 K, 34 K below floor; extrapolation gives 19); RV radii as lower bounds -> ~14.",
 "SELECT SPEC","hz_catalog.py (note: .venv no longer exists).","Polynomial validity below 2600 K.","E050,E064")
R['E060']=("T04 excess scatter is structure",
 "Mean dev σ_T-K ln n oscillates with frac(log2 n): 'dominant harmonic 12, amplitude 3.0->0.46->0.06 steps' (retracted in E061: only harmonics <40 searched); small drift -0.0013±0.0003 per ln n (≈3σ) for 1e6-1e18; C≈-1.41.",
 "PERIOD SCALE","notes/cycle22/h45.c.","","E061,E051")
R['E061']=("T04 harmonic 53",
 "From 2^30-2^62 profile dominated by harmonic 53 (amplitude 1.63->1.39 steps, peak-to-peak ~9 at 2^60); dominant harmonic moves 12 -> (94/82) -> 53 along convergents of log2 3; carried by odd-step count; c-law mean 0.153 sd 0.053; narrow-landing walk reproduces pattern but not amplitude (real/predicted median ×3.3).",
 "PERIOD SCALE","notes/cycle23/h47.c, cycle22/analyze_fine.py.","Amplitude law; harmonic 306.","E060")
R['E062']=("T05 lognormal Benford rate",
 "MAD ≈ C(μ)exp(-2π²s²) (s=log10 sd; C 0.109-0.141); Berger-Hill 1/3 bound ratio 0.955 at μ=0 but up to 6/π ≈1.91× when scaled.",
 "SCALE POWER","h56.py, bh.txt.","","E053")
R['E063']=("T02 intensity-noise model",
 "No new α. Intensity-only model gets survival-weighting term ≈ -6e-11 (β=0.05) matching Morel's 7.8e-11 scale (-6e-11 to -37e-11 for β 0.05-0.3) but overstates uniform k shift by ≈+6e-10 if noise structure entered the Gouy MC.",
 "SYSCORR","notes/cycle25/speckle_recoil.py.","Whether 2%/50 µm noise in Gouy MC (H2.6).","E016,E018")
R['E064']=("T12 measured-radius count",
 "Measured-radius conservative-HZ count 7 (5-10) of E059's 15.7; ~8.5 RV with inferred radii; 112 skipped small planets hide no HZ members among 91 recoverable.",
 "SELECT","data/hwc_table_all.csv.","Archive insolations vs papers.","E050,E059")
R['E065']=("T13 random typing vs English Zipf",
 "Monkey matches mid-rank slope (-1.11 vs -1.10) only through geometric word lengths; vocabulary off 6-10×, hapax 0.92 vs 0.39-0.44; with real lengths slope -0.82...-0.95.",
 "POWER MIMIC","notes/cycle27: seeds.py, zipf.py, zipf2.py.","Formal goodness of fit.","E066-E069,E112")
R['E066']=("T13 Simon model",
 "Constant-rate Simon: hapax 0.52 (vs 0.39-0.44), linear Heaps (V at N/64 5-8× too small), top word 34-51% of tokens; schedule-matched fails on hapax, slope, head.",
 "POWER MIMIC","simon.py, robust.py.","","E065,E067")
R['E067']=("T13 stopwords and two-component models",
 "Stopword removal flattens s(10-1000) from -1.0...-1.13 to -0.62...-0.82; Simon on content words -0.49...-0.63; splices -0.90...-1.00 but hapax 0.32-0.38; ZM2005's mechanism ≈ already tested (corrects E066).",
 "POWER MIMIC SPEC","data/gh-pages/.../stopwords.zip, pg766.txt, zm.pdf.","","E066,E068")
R['E068']=("T13 intrinsic-rate (order-free) model",
 "Shuffled text reproduces early-born hapax rate (first-quartile P(hapax) 0.17-0.22 vs real 0.18-0.26 vs Simon 0.09-0.11); i.i.d. lexicon slope -1.12...-1.15, V off -13% to +76%; no order-free/Simon model bursty (gap CV>1.5: 0.00-0.01 vs real 0.10-0.20). Narrows E067's interpretation.",
 "POWER CLUSTER MIMIC","notes/cycle30/lexicon.py.","Lexicon corpus size dependence.","E067,E069")
R['E069']=("T13 local-cache burstiness",
 "Cache q≈0.2 gives median gap-CV 1.14-1.16 vs real 1.06-1.15 and leaves slope unchanged, but cannot give real spread (p90 short by 0.2-0.8) and overshoots late-born hapax drop by ~0.1-0.2. Corrects E068's 'cache changes counts'.",
 "CLUSTER POWER","notes/cycle30/lexicon.py.","Heterogeneous per-word cache.","E068,E095")
R['E070']=("T03 CCHP subset matched on host distance",
 "Subset ordinary given distance (P 0.27-0.37); near-far M_B slope 0.017±0.018 (p 0.47); E049's 'ivw 73.37' artefact (full-sample ivw 72.96); '16.9%' unmatched null -> 27-37%.",
 "SELECT NULL","(script not stored).","Full covariance fit; DESI H0.","E049")
R['E071']=("T07 Cogitate ROI audit",
 "Main-test IIT ROIs = 15 occipito-temporal-parietal Destrieux parcels, no PFC; identical in prereg v4 (Dec 2022) and publication; 'IIT extended' tier (13 parcels incl. orbital gyri, IFS, precentral) real but confined to pNCC and #1b; G_front_sup in published PFC list but untagged in v4. Partly resolves E052's H7.4.",
 "NULL","notes/cycle33/roi_compare.py.","Precuneus/PCC; Exp 2.","E052")
R['E072']=("T14 hot hand reproduced from GVT raw data",
 "k=3: raw +3.4 pp, null -9.1 pp, corrected +12.5 pp (perm p≈0.003, null sd 4.7 pp); k=2 p 0.04 (0.13 without shooter 109); 5/25 shooters p<0.05 (1.25 expected). 'Carried by ~5 shooters' retracted (E073).",
 "HETERO WINDOW","notes/cycle34/gvt_perm.py.","","E073")
R['E073']=("T14 heterogeneity and regime models",
 "Per-shooter spread Q=25.4 (perm p≈0.38) -> heterogeneity undetermined, k-dependent (k=2,4 p≈0.05-0.08); proper k=4 +10.4 pp p≈0.075; k2 effect 42% of k3 in data vs 70-90% in regime models (observed ordering in 0-39% regime, 66-70% threshold-feedback datasets).",
 "HETERO WINDOW","simulation (stored with E073 text).","Larger panels.","E072")
R['E074']=("T15 Båth's law in USGS catalog",
 "M≥7 1995-2024 (203,422 events M≥4.5): mean gap 1.26±0.03 (2×rupture-length, 365 d; N=384, sd 0.63-0.67, slope vs M 0.02); 1.12-1.61 across windows (GK 1.34, slope 0.52; 2L/30 d 1.52; GK/30 d 1.61); Mw-only 1.12-1.32; b=1.12±0.01 (11,371 aftershocks≥5.0). Predicted slope: see E075 correction.",
 "WINDOW SPEC CLUSTER POWER","notes/cycle36/bath.py.","","E075,E076,E121")
R['E075']=("T15 GR+productivity prediction vs Båth gap",
 "Per-sequence GR max prediction matches M7-8 (obs-pred +0.01...+0.07), overshoots at M≥8 (-0.09...-0.19, n=28); day-1 b 0.99 vs 1.18; productivity α 0.92/0.94 (Poisson), 0.863/0.869 (NB, 0.75-0.97); predicted slope 1-α/b ≈0.1-0.3 vs observed 0.02 (corrects E074).",
 "POWER CLUSTER SELECT","notes/cycle37/h152_h153.py.","M≥8 deficit real (n=28)?","E074,E076")
R['E076']=("T15 incompleteness and magnitude scale",
 "Incompleteness explains ≤0.03-0.04 of ≈0.19 M≥8 deficit (day-1 7-9% missing); b by type: mb-only 1.84/1.72/1.69/1.88 vs Mw-only 0.81/0.94; low-M positive residual = untruncated GR null vs truncating selection.",
 "SELECT SPEC POWER","(inline).","Magnitude-scale relation at M5-6; n>28.","E075,E121")
R['E077']=("T16 Waldmeier effect in SILSO v2",
 "r(T,A) -0.751 cycles 1-25 (p~1e-4), -0.603 cycles 10-25 (p 0.014), -0.567 cycles 12-25; smoothing alone moves -0.540 (13-mo) to -0.782 (Gaussian a=18); rise times 2.92 yr (cycle 3) to 6.83 yr (cycle 5); rise rate vs A r +0.94...+0.99 but null mean +0.80...+0.96.",
 "WINDOW SPEC PERIOD","notes/cycle39/we_table.py.","","E078,E106")
R['E078']=("T16 Waldmeier in sunspot area",
 "Area peak-based r -0.28 (13-mo, p 0.33; reproduces Kitchatinov 2026) to -0.55 (a=18) vs SN -0.54...-0.78; threshold profile area ≈-0.4 for f 0.3-0.8, so E077's 'flat' prediction H16.2 not supported; cycles 16/21 peak dates differ by -2.0/+2.1 yr.",
 "SPEC WINDOW","notes/cycle40/we_area.py.","","E077,E079")
R['E079']=("T16 hemispheric areas, double humps",
 "N-S peak offset mean |1.48| yr (≈17.8 months, 12 cycles); |N-S| vs |area-SN peak| r 0.51 (Spearman 0.57); cycles 16,21 double-humped (≥0.88) and indices rank humps oppositely, also within hemispheres. MSFC vs solarcyclescience areas differ in 392 months from 1982.",
 "PERIOD SPEC","notes/cycle41: splice.py, humps.py.","1976 splice.","E078")
R['E080']=("T17 lunar phase vs US daily births",
 "1994-2014, 7,274 days (≈84M births): no signal; first-harmonic amplitude 0.086% (83-84th percentile of 780 placebo periods); effect ≳0.1-0.3% excluded.",
 "NULL PERIOD","notes/cycle42/prep.py.","Spontaneous-labor data.","E095")
R['E081']=("T18 Earth's rotation and negative leap second",
 "365-day mean LOD: -0.30 ms (min, ending Aug 2022) -> +0.37 ms (ending Oct 2026); UT1-UTC peaked +0.095 s (2025-10-17); Agnew 2024's central projection (negative leap second by 2029) not tracked.",
 "CHANGE","data/html/bulletinc-072.html; notes/cycle43/a1.py.","Agnew curve digitisation.","E082,E122")
R['E082']=("T18 cause of 2026 LOD rise",
 "+0.478 ms rise: zonal tide model +0.005 ms; surface fluids 0.179/0.473 ≈38% (mostly winds), residual ≈62% (≈0.29 ms); tide amplitude 0.1495 ms verified.",
 "CHANGE","notes/cycle43/eopc04.txt.","AAM-product dependence.","E083")
R['E083']=("T18 AAM vs ENSO",
 "Wind-term AAM vs ONI r≈0.70-0.73, slope ≈0.12 ms/K, ONI leads ~1 month; JAS 2026 anomaly +0.47-0.52 ms, second only to early 1983; ONI-linear explains ≈0.10 of ≈0.23 ms (40-45%).",
 "","data/indices/*.","","E084")
R['E084']=("T18 convexity and 1997 analogue",
 "Quadratic +0.009 ms/K² (CI includes 0), hinge at ONI=1 P≈0.02; peak AAM per unit ONI 0.21 (2026) vs 0.26 (1982-83), 0.17 (1997), 0.15 (2015-16); ENSO share of JAS anomaly 31-56% over 12 fits.",
 "SPEC","notes/cycle46/d1_convex.py.","","E083,E085")
R['E085']=("T18 El Niño flavour",
 "2026 is the most cold-tongue El Niño since 1982 (N_CT +3.23 vs +2.75 in 1997, +2.43 in 1982); after flavour JAS 2026 AAM still +0.22...+0.26 ms (2.3-2.7 residual sd); flavour+SST disagreement account for ≈0.06-0.08 ms.",
 "SPEC","notes/cycle47/e1_flavour.py.","Third SST product; second AAM product.","E084")
