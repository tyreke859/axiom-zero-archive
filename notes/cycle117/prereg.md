# Cycle 117 (E155) Pre-Registration
Timestamp: 2026-12-17 19:52:51 PST (from box clock, TZ=America/Los_Angeles)
Threads: T43 (primary), T42, T06

## Motivation & Context
E154 refuted the co-location criterion (T43) when Eurostat NUTS3->NUTS2 showed residence-based deaths drifted by d32 = -0.0945 (SE 0.025) and births by +0.0792, both collapsing near zero when controlling for log(share65), whose population gradient flipped sign across levels (-0.076 at NUTS3 vs +0.020 at NUTS2). E154 proposed H43.1: scaling-exponent drift across nested unit levels is the omitted-variable term of covariates whose population gradients depend on unit level.

E154 self-evaluation adjustment applied here: when testing a criterion/mechanism claim, include at least one registered counter-case where the claimed covariate does NOT explain the drift (or where a different mechanism applies).

---

## Test 1 (FU-1 / LS-1): H43.1 Out-of-Sample Replication on US Counties vs CBSAs (Census PEP 2021–2023)
Data (not yet fetched):
- https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/totals/co-est2023-alldata.csv
- https://www2.census.gov/programs-surveys/popest/datasets/2020-2023/counties/asrh/cc-est2023-agesex-all.csv
- Fixed 2023 OMB Metropolitan Statistical Area (CBSA) delineation already on box: /workspace/axiom-zero/notes/cycle112/cbsa_pop.csv (Metropolitan CBSAs and their constituent counties).

Method:
- For each year y in {2021, 2022, 2023}, compute county-level OLS slope beta_county and CBSA-level OLS slope beta_CBSA of log10(Y) on log10(POPESTIMATE), and drift d = beta_county - beta_CBSA.
- Uncertainty: CBSA-clustered bootstrap (2,000 resamples of CBSAs with their constituent counties, relabelling resampled CBSAs).
- Covariates: share65 = AGE65PLUS_TOT / POPESTIMATE; share_f1544 = females aged 15–44 / POPESTIMATE (aggregated by summing numerator and denominator to CBSA level).

Predictions:
- **LS-1a (Deaths drift & age collapse):** In 2023 (and 2021, 2022), d_deaths <= -0.04 with 95% CI entirely < 0; adding log10(share65) reduces |d_deaths| by >= 60% (and |d_deaths_adj| <= 0.03).
- **LS-1b (Births drift & covariate specificity):** In 2023 (and 2021, 2022), d_births >= +0.03 with 95% CI > 0; adding log10(share65) reduces |d_births| by >= 50%; replacing log10(share65) with the direct at-risk denominator log10(share_f1544) achieves |d_births_adj| <= 0.02 (at least as strong collapse as share65).
- **LS-1c (Covariate gradient shift):** s65 = slope of log10(share65) on log10(pop) satisfies s65_county - s65_CBSA <= -0.03 (95% CI < 0).
- **LS-1d (Registered counter-cases):**
  1. Negative control: TOT_FEMALE (female population) has |d_female| <= 0.01.
  2. Non-age-driven counter-case: INTERNATIONALMIG (restricted to counties with > 0 in 2023, and their CBSAs where CBSA sum > 0) exhibits |d_intmig| >= 0.05, AND controlling for log10(share65) FAILS to collapse it (retains >= 50% of |d_intmig|).

---

## Test 2 (LS-2): Organism-Side T43 x T06 — Metabolic Rate Scaling & Body Temperature (Tb) Across Taxonomic Levels
Data (already on box, uninspected for this test):
- /workspace/axiom-zero/notes/session_kleiber/bas_mammals_used.csv (638 mammals with M, Tb, W) + gbif_orders.csv (order, family, genus).
- /workspace/axiom-zero/notes/session_kleiber/bas_metabolic_rates.csv (all classes: mammals, birds, reptiles, fish, invertebrates).

Method:
- Within-stratum fixed effects (demeaned log10(W), log10(M), Tb, and 1000/T_K) at pooled, order, family, genus levels (stratum size >= 2, log10(M) range >= 0.3 as in E146, plus >= 0.0 sensitivity check).
- Cluster bootstrap by genus (or family/order) for 95% CIs on drift d = beta_within - beta_pooled.

Predictions:
- **LS-2a (Mammals — why BMR is invariant across strata):** In mammals with Tb present, |gamma_Tb * (s_Tb_within_family - s_Tb_pooled)| <= 0.02, quantitatively explaining why E146 found < 0.015 drift across pooled -> order -> family -> genus. If |beta_within - beta_pooled| > 0.01, adding Tb reduces the drift.
- **LS-2b (Ectotherms — bold cross-class prediction):** In ectotherm classes in bas_metabolic_rates.csv (specifically teleost fish and/or reptiles, pooled vs within-genus FE), ambient/body temperature Tb has a level-dependent mass gradient |s_Tb_genus - s_Tb_pooled| >= 1.0 degC/decade, producing raw MR exponent drift |beta_genus - beta_pooled| >= 0.04, and controlling for Tb (or 1000/T_K) reduces |d| by >= 50%.

---

## Test 3 (LS-3): Pure Aggregation Convexity (Herfindahl Fragmentation Artifact)
Theory:
- If fine units obey an exact power law Y_i = P_i^beta (zero commuting, zero covariates, zero noise), aggregating to coarse units G gives log10(Y_G) = beta * log10(P_G) + log10(sum_{i in G} (P_i/P_G)^beta). Because larger CBSAs / NUTS2 regions are partitioned into more fine units, the generalized Herfindahl term correlates negatively with log10(P_G) for beta > 1 (forcing d = beta_fine - beta_coarse > 0) and positively for beta < 1 (forcing d < 0).

Method:
- Compute exact deterministic d_convex(beta) = beta - beta_coarse(Y_i = P_i^beta) on:
  (a) Real US 2023 county->CBSA population partition (metro CBSAs)
  (b) Real Eurostat 2021 NUTS3->NUTS2 population partition (country-FE, from eurostat.pkl)
  for beta in {0.80, 0.90, 1.00, 1.10, 1.15, 1.25}.

Predictions:
- **LS-3a:** On US counties->CBSAs, d_convex(beta=1.15) >= +0.025 (a first-order effect >= 20% of E152-E153's observed +0.085 to +0.11 workplace drift, structurally independent of commuting and omitted variables). Fail if d_convex(1.15) < +0.015.
- **LS-3b:** On Eurostat NUTS3->NUTS2, d_convex(beta=1.15) >= +0.020. Fail if < +0.010.
- **LS-3c (Sign-flip check):** For beta = 0.90, d_convex < 0, and for beta = 1.00, d_convex = 0 exactly.

---

## Test 4 (LS-4): H43.2 Hospital Beds Catchment Check (Eurostat eurostat.pkl, NUTS2 vs NUTS1)
Data: /workspace/axiom-zero/notes/cycle116/eurostat.pkl (2021 beds, pop, old, ework2021, eres2021).
Prediction:
- Raw d21_beds is ~+0.090 (from E154). Adding log(share65) leaves d21_beds >= +0.06, AND adding log(E_work/E_res) leaves d21_beds >= +0.05 (supporting a distinct specialized-facility catchment mechanism H43.2 rather than age or ordinary labor-market commuting). Fail if commuting collapses d21_beds to < +0.03.


---

## Addendum 1 (Pre-Registered Follow-Ups to LS-1 & LS-3)
Timestamp: 2026-12-17 19:57:15 PST (from box clock, TZ=America/Los_Angeles)

### Test 3d (LS-3d): Herfindahl Generator-Scale Test on Real Data
Theory:
- Under pure fine-unit power-law aggregation Y_i = c P_i^beta, coarse-unit log10(Y_G) = log10(c) + beta * log10(P_G) + theta * H_beta(G), where H_beta(G) = log10(sum_{i in G} (P_i/P_G)^beta) and theta = +1.0.
- Under coarse-unit generation (Y_G = c P_G^beta independent of internal fragmentation), theta = 0.0.
- Test on: (1) US 2023 Deaths (raw and +share65), (2) US 2023 International Migration (>0), (3) Eurostat 2021 Deaths & GDP (NUTS3->NUTS2, country-FE).
Predictions:
- For US 2023 Deaths (+share65, where beta_cty = 0.918 and residual d = -0.0259): adding H_0.918(G) to the CBSA regression yields theta in [+0.5, +1.5] (95% CI > 0) AND collapses residual |d_deaths| by >= 60% (to <= 0.010).
- For US 2023 International Migration (>0, beta_cty = 1.453, d = +0.0962): adding H_1.453(G) yields theta > 0 and collapses |d_intmig| by >= 50%.
- For Eurostat 2021 Deaths (raw, beta_N3 ~ 0.93, d32 = -0.0945): H_beta(G) alone explains < 40% of d32 (confirming Eurostat deaths drift is dominated by age structure H43.1, not pure concavity).

### Test 5 (LS-5): Territorial-Coverage / Rural-Exclusion Test (All US Counties -> US States, 2023)
Hypothesis:
- US County->CBSA showed tiny share65 gradient shift (diff = -0.0087) and small deaths drift (-0.0301, only 14% explained by share65) because OMB metro CBSAs exclude ~1,950 rural non-metro counties, whereas Eurostat NUTS3->NUTS2 covers 100% of territory (urban + rural).
Predictions (on all US counties -> 51 states/DC in co-est2023-alldata.csv & cc-est2023-agesex-all.csv):
- **LS-5a:** s65_county - s65_state <= -0.04 (95% state-cluster bootstrap CI < 0).
- **LS-5b:** d_deaths (county vs state) <= -0.05 (95% CI < 0), AND adding log10(share65) collapses |d_deaths| by >= 50%.
- **LS-5c:** d_births (county vs state) >= +0.04 (95% CI > 0), AND adding log10(share65) collapses |d_births| by >= 50%.
