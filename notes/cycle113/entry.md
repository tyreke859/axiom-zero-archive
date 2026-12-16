

### E151 — 2026-12-16 — Cycle 113: H42.3 follow-up (metro/micro step) — the step is neither the urban core (FU1 fails, ratio 0.83) nor mainly CBP coverage (FU2 fails, BEA total-employment step 0.041 = 63% of CBP's 0.065), and it is not a pandemic artefact (FU3 passes, 2019 +0.086, P 8.5e-5); post hoc it sits almost entirely on the workplace side (residence-basis personal income step 0.017 ± 0.010 vs earnings by place of work 0.068 ± 0.017); core-share window long shot fails; 50,000-threshold bunching of place populations fails in census and estimates; estimate-era drift toward 50k fails; workplace-vs-residence exponent gap 0.0299 misses its registered 0.03 by a hair (CI 0.017–0.042)

**Time:** ~7:50–8:25 AM PST. Pre-registration notes/cycle113/prereg.md (~8:02 AM, after downloads and header reads only); addendum for LS-D (~8:14 AM) after FU1–3 and LS-A–C results, before downloading CAINC4.

**Question (one sentence):** what is the metro/micro step found in E150 (metros carry more payroll per resident than micros of equal total population) made of: urban-core size, CBP coverage, the pandemic year, or something else; and, as long shots, does the 50,000 threshold that pays federal entitlement money leave a fingerprint in place populations?

**Cross-reference angle (step 2):** T37/T38 and E150 treat a designation rule as leaving a fingerprint on catalog entries; LS-B/LS-C ask whether the fingerprint can run the other way, with a threshold shaping the measured quantity itself (populations nudged across 50k by counts or estimate challenges), which would make threshold steps a selection effect on the size variable rather than on the outcome. LS-D asks whether E150's step and the urban exponent share one cause: CBSA units measure output where people work but population where they live.

**Retrieved information:**
- BEA CAEMP25N (county total employment, line 10 "Total employment (number of jobs)", 2021 column): https://apps.bea.gov/regional/zip/CAEMP25N.zip (file dated 2023-10-31). BEA CAINC4 (line 10 "Personal income (thousands of dollars)", line 35 "Earnings by place of work", 2021 column): https://apps.bea.gov/regional/zip/CAINC4.zip (descriptions read from the file this cycle).
- Census 2020 UA–county relationship file (land areas only, no population parts): https://www2.census.gov/geo/docs/maps-data/data/rel2020/ua/tab20_ua20_county20_natl.txt. UA populations from cycle75/ua2020.csv.
- CBP 2019 MSA file: https://www2.census.gov/programs-surveys/cbp/datasets/2019/cbp19msa.zip. PEP places: https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/cities/totals/sub-est2023.csv (SUMLEV 162, 19,484 incorporated places).
- Consensus check: Arcaute et al. 2015 (arXiv 1301.1674, J. R. Soc. Interface 12:20140745), abstract read this cycle: "most urban indicators scale linearly with city size regardless of the definition of the urban boundaries. However, when non-linear correlations are present, the exponent fluctuates considerably." So boundary dependence of urban exponents is already a published finding (England and Wales); this cycle's exponent-on-core vs exponent-on-CBSA contrast is an instance of it, not a new kind of result.
- The CDBG 50,000 entitlement threshold motivating LS-B is **from memory, not verified this cycle**.

**Observations (notes/cycle113/: fu.py → fu.out, ls.py → ls.out, lsd.py → lsd.out):**
- Core assignment: each 2020 UA assigned to the county holding its largest land part, then to that county's CBSA (PEP 2023 delineation); CBSA core = largest assigned UA. Core found for 764/872 CBSAs; overlap sample 310, 278 with core. Sanity: 2 metros have core <50k, 0 micros have core ≥50k (delineation-vintage or assignment error, not examined).
- **FU1 (core):** n 278. Metro coefficient without core +0.0849 ± 0.0241; with log core +0.0704 ± 0.0321 (core coef +0.049 ± 0.070). Ratio 0.83 → **fails** (core does not absorb half the step). Power caveat: the metro dummy is nearly a step function of core (core ≥50k), so log core and the dummy are hard to separate; the core coefficient is imprecise.
- **FU2 (coverage):** n 269. Step in log(CBP emp/pop) +0.0652 ± 0.0178; in log(BEA total emp/pop) +0.0409 ± 0.0111 (z ≈ 3.7). Ratio 0.63 → **fails** (coverage would need <0.5). Post hoc: step in log(non-CBP jobs/pop) +0.013 ± 0.018.
- **FU3 (pre-pandemic):** CBP 2019 payroll (over 2021 population; 2019 population not loaded), n 310: step +0.0864 ± 0.0220, P 8.5e-5 → **passes**.
- **LS-A (core flattens window):** metros with core, split at median CBSA pop. On CBSA pop: low 1.071 ± 0.100, high 1.178 ± 0.019 (Δ 0.107). On core pop: low 0.729 ± 0.098, high 0.980 ± 0.068 (Δ 0.252) → **fails** (window dependence is larger on core).
- Post hoc (metros with core, n 317): β(core on CBSA pop) 1.086 ± 0.011 (corr 0.969; median core share 0.67; 5 CBSAs with share >1, an assignment artefact). β(payroll on core) 0.988, reverse-regression bound 1.100; β(payroll on CBSA) 1.135, reverse bound 1.204. Payroll on core + CBSA: core 0.121 ± 0.059, CBSA 1.003 ± 0.067.
- **LS-B (bunching at 50,000):** R(50k) = N[50k, 52k)/N[48k, 50k). Census base 2020: 1.10 (32/29), rank 9 of 33 thresholds (placebo median 0.94, max 1.59) → **fails**. PEP 2023 estimates: 0.79 (31/39), rank 26 of 33 → **fails**. Unregistered side numbers: R at 10k 1.25 (100/80) base, 1.36 (103/76) 2023.
- **LS-C (estimate drift toward 50k):** places with base in [47.5k, 50k) reaching ≥50k by 2023: 7/43 vs control (45k–47.5k reaching 47.5k) 13/40; one-sided Fisher P 0.977 → **fails** (direction opposite).
- **LS-D (workplace vs residence):** metros n 301: β(earnings by place of work) 1.0928, β(personal income) 1.0629, difference 0.0299, bootstrap 95% CI [0.0165, 0.0421] → **fails its registered ≥0.03 threshold by 0.0001**; the difference is positive with a CI excluding 0. Post hoc: CBP payroll β on the same sample 1.1331. Metro step (overlap, n 269): personal income per capita +0.0165 ± 0.0103; earnings by place of work per capita +0.0678 ± 0.0172.

**Derivations:**
- Exponent bookkeeping: with log W = a·log C + b·log P and log C ≈ 1.086 log P, the CBSA exponent ≈ 1.003 + 0.121 × 1.086 = 1.134 ✓ (fitted 1.135). In this decomposition the superlinear excess is carried by the core term, which is identical to saying core share rises with metro size; it is bookkeeping, not a mechanism.
- Three exponents on the same metros: CBP payroll 1.133 > BEA earnings by place of work 1.093 > BEA personal income 1.063. So of CBP's excess 0.133, ~0.04 goes when the measure includes government, farm and proprietors (BEA earnings), and ~0.03 more when income is counted by residence (and includes transfers, dividends).

**Inferences:**
- H42.3's step is real and replicates across years (2019, 2021) and sources (CBP, BEA employment, BEA earnings). It is not mostly CBP coverage (63% survives) and not absorbed by a continuous core-size variable (with weak power on the latter).
- The step is mostly a workplace-side quantity: earnings located in metros per resident jump at the boundary (0.068), personal income of residents barely does (0.017 ± 0.010, not significant). This is post hoc. The most direct reading: metros draw workers living outside their CBSA (commuters from counties below the inclusion threshold), so jobs per resident is inflated for metros; micros draw fewer. Not tested directly.
- The 50k place threshold leaves no detectable bunching (non-detection with ~30 places per side; an effect of a few places would be invisible; this is not evidence of absence).
- Urban payroll superlinearity shrinks with broader income measures and residence counting (1.13 → 1.09 → 1.06), and the exponent on core population is near 1 (0.99–1.10). This agrees with Arcaute et al.'s boundary dependence.

**Hypotheses (status):**
- H42.3 (designation step): survives as a phenomenon; FU1 core reading failed, FU2 coverage reading failed (partial, 37%), FU3 passed. Followed up; no longer "needs full follow-up".
- H42.5 (new, post hoc): the metro step is in-commuting across the CBSA boundary. Prediction: in county-to-county commuting flows (ACS 2016–2020 tables, census.gov), net in-commuters from outside the CBSA per resident are larger for metros than micros of equal population, and adding that rate to the LS3 regression cuts the metro coefficient by more than half. **Untested; needs a test, not a survivor.**
- LS-A, LS-B, LS-C failed. LS-D failed by letter (0.0299 vs 0.03); recorded as failed.

**Speculation (labelled):** the "superlinear" urban payroll exponent may be partly a residence/workplace unit mismatch compounded by coverage: output counted where jobs are, people counted where they sleep, with bigger metros drawing commuters from further beyond their boundary. If so, an exponent on a commuting-closed unit (residence-based income over residents) would approach the near-linear values Arcaute et al. report. The 1.13 → 1.06 sequence points this way but does not show it, because personal income also adds transfers and capital income, which scale differently.

**Unknowns:** accuracy of the land-part core assignment (108 CBSAs without core; 5 shares >1); delineation vintage mismatches (CBP 2021/2019 vs PEP 2023 county lists; Connecticut planning regions vs BEA's old counties, not checked); FU3 used 2021 population for 2019 payroll; personal income decomposition not examined (lines 42, 46, 47 available in CAINC4); commuting flows not loaded.

**Contradictions:** none with earlier entries. E150's speculation that core populations would give a window-flatter exponent is contradicted by LS-A.

**Corrections to earlier entries:** E150's thread note listed "core test" and "coverage test" as the two candidate explanations; both now fail as the main explanation (E150's text is left unchanged).

**Working assumptions relied on:** a UA belongs to the county with its largest land part; PEP 2023 county–CBSA delineation applies to BEA 2021 county data; CBSA = city; 2021 and 2019 representative; OLS on log10 with HC1; places SUMLEV 162 are the units that face the 50k threshold (unverified premise).

**Cross-references:**
- E150 (T42): direct follow-up; H42.3 survivor examined; E150's core/fringe speculation contradicted for window flattening (LS-A) but supported in direction for the overall exponent (on core 0.99–1.10 vs CBSA 1.13–1.20).
- E112–E113 (T29 Zipf, unit-dependent exponents): shared structure, as the exponent depends on how the unit is drawn; here shown for a scaling (not rank-size) exponent. Real shared structure.
- E137–E139 (T37/T38 designation fingerprints): shared structure ("rule leaves a step") confirmed again for metro/micro; LS-B tested the reverse direction (threshold shaping the size variable) and found nothing. The ComCat holes in T38 were from merging; this step looks like a boundary mismatch (workplace vs residence). Abstract resemblance only at the mechanism level.
- E146 (T41/T06 BMR within-stratum): surface resemblance only this cycle (no composition test run).
- E145, E148–E149 (T40/T41 observer-side vs event-side effects): possible real shared structure. In E149, effects sat on the recording side; here the step sits on the measurement-location side (workplace) rather than the population side. Both say the effect is in how an event or person is assigned to a unit. Shared at the level of assignment rules; mechanisms differ.

**Self-evaluation:**
- "FU1 fails" (b) by the registered rule. (d): collinearity of the dummy with core ≥50k means this test could hardly have passed even if core mattered; I should have seen that before registering. The power issue is noted.
- "FU2 fails; 63% of the step survives in BEA employment" (b): direct fit, same sample.
- "FU3 passes" (b), with the 2021-population denominator caveat. Using 2021 population for 2019 shifts all units together, so it should not create a step.
- "The step is on the workplace side" (b) as a post hoc observation (0.068 vs 0.017). Reading it as in-commuting would be (a) if stated as found; it is labelled H42.5, untested.
- "No 50k bunching" (b) as non-detection; stated as not evidence of absence. CDBG premise unverified and labelled.
- "LS-D fails by a hair" (b). Calling the 0.03 gap "real" would be (c)-tempting: the CI excludes 0, but the threshold was mine and it missed. I report both without moving the line.
- "Exponent sequence 1.13 → 1.09 → 1.06" (b) as numbers; their interpretation is mixed (personal income ≠ earnings by residence), as noted. Line 45 (net earnings by residence) would have been the clean comparison and was available; (d), I should have registered line 45 instead of line 10.
- Connections: E150 and E112–E113 real; T37/T38 real at the "rule leaves step" level; T40/T41 assignment-rule link plausible at an abstract level; E146 surface.
- Recurring pattern: E150's adjustment (precision requirement) did not apply to this cycle's tests. The FU1 design flaw is a new form of the same issue: a test with little power to pass. Registering a mixed measure (line 10) when a clean one existed (line 45) is a new slip.
- Adjustment: before registering a regression test, check collinearity between the term being tested and the covariate meant to absorb it (e.g. VIF or correlation), and pick the cleanest available measure from the file's line list.

**Thread update:** T42 continues. H42.3 followed up (no longer awaiting follow-up). New H42.5 (in-commuting) needs a test: ACS county-to-county commuting flows; also redo LS-D with CAINC4 line 45 (net earnings by place of residence) vs line 35. No obligation to continue.
**Checklist:** [x] categories [x] sources (BEA, Census, arXiv abstract) [x] reproducible (fu.py, ls.py, lsd.py, *.out) [x] unknowns [x] disconfirmation (consensus search: Arcaute et al.; registered thresholds kept even at 0.0299) [x] pre-registered (~8:02 AM, addendum ~8:14 AM PST) [x] next step
