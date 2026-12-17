# Cycle 116 pre-registration — written 2026-12-17 15:50:13 UTC (clock read by date at write time)
Question: does T43's co-location speculation (exponent vs population moves with unit size only when the numerator is counted where the activity happens, not where people live) hold out of the US, in Eurostat NUTS regions, and in a non-economic quantity?
Design: within-country (country fixed effects) OLS slope beta of log(X) on log(population) at NUTS levels 1, 2, 3; d = beta(finer) - beta(coarser). Year 2021 (fallback 2019 if missing). Exclude extra-regio (ZZ) codes. Countries with >=2 units at both levels.
LS-A: d21_GDP (GDP at current prices, place of production; nama_10r_2gdp/nama_10r_3gdp) minus d21_HHI (household disposable income, residence; nama_10r_2hhinc) >= 0.03, one-sided cluster(country) bootstrap P<0.05 for d_GDP - d_HHI > 0.
LS-B: d32_GDP (NUTS3 vs NUTS2) > 0 with one-sided bootstrap P<0.05.
LS-C (non-economic): hospital beds (facility-located; hlth_rs_bdsrg2 or hlth_rs_bdsrg) d21_beds >= 0.03 and deaths (residence; demo_r_magec/demo_r_deaths) |d21_deaths| < 0.03.
LS-D (magnitude carry-over from US E152/E153 d_work 0.08-0.11 at ~3x unit shrink): d21_GDP in [0.03, 0.15].
Expected-interval note: with ~25 countries and ~100 NUTS2 the bootstrap SE of d is unknown before running; if the SE > 0.03 any LS-A pass is impossible and the test is declared underpowered, not failed.

## Addendum 1 — written 2026-12-17 15:51:56 UTC (after run.out; before any births/age data fetched)
run.out results: LS-A diff +0.0302 SE 0.0314 P 0.097 (2021) -> underpowered per the expected-interval note (SE>0.03), point estimate meets 0.03 by a hair; LS-B d32_GDP +0.0227 P 0.21 fail; LS-D point 0.0357 in band (CI includes 0); LS-C beds produced no output (dataset coverage, to check). Unexpected: residence-based deaths d32 = -0.0945 (SE 0.025), not ~0.
Post hoc reading: unit-size dependence also arises from any within-coarse-unit gradient correlated with population (age structure: small NUTS3 are older). Registered tests of that reading:
LS-E: live births (residence-based; demo_r_births) d32 > +0.03 (younger cities -> births exponent rises at finer units), one-sided P<0.05.
LS-F: adding log(share aged 65+) (demo_r_pjanind3, PC_Y65_MAX) as a within-country covariate shrinks |d32_deaths| by >=50%.
LS-G: same covariate shrinks d32_GDP by <50% (GDP gap is not age composition).

## Addendum 2 — written 2026-12-17 15:52:59 UTC (after run2.out; before commuting/2019-age data fetched)
run2.out: LS-E births d32 +0.0792 SE 0.029 PASS; LS-F deaths d32 -0.0945 -> -0.0060 with log share65 PASS (94% shrink); LS-G GDP d32 0.0227 -> 0.0261 PASS (not age); LS-C beds d21 (NUTS1 = sum of NUTS2 children) +0.0904 SE 0.043 P 0.016 PASS and deaths same units d21 +0.0065 PASS.
New registered tests:
LS-H (commuting mechanism in Europe): adding log(E_work/E_res) at NUTS2 and NUTS1 (E_work = nama_10r_3empers EMP TOTAL; E_res = lfst_r_lfe2emp, sex T, age Y15-74 or nearest) as covariate shrinks d21_GDP by >=50% and the covariate coefficient is > 0.
LS-I (held-out year): LS-E, LS-F, LS-G replicate in 2019 with 2019 share65 (same thresholds).
LS-J (unification, bold): across the four NUTS3/NUTS2 quantities (deaths, births, GDP, and household-composition-free population itself trivially 0), d32 without covariates equals sum over covariates of (coef_k x [gradient_k(N3) - gradient_k(N2)]) within 0.02 for deaths and births (an omitted-variable identity check; expected to hold approximately by OLS algebra, so it is a consistency check, not a discovery).

## Addendum 3 — written 2026-12-17 15:54:00 UTC (after run3.out; before working-age share or physician data fetched)
run3.out: LS-H passes as registered (2021 shrink 0.91, 2019 0.98; coef on ratio > 0) but the gap it shrinks is itself not significant (P 0.10/0.09) and the ratio coefficient exceeds 1 (1.15-1.85: ratio also proxies productivity; E_work and E_res come from different sources). LS-I replicates (deaths shrink 0.95, births 0.81, GDP -0.24). LS-J: OVB identity holds to 0.0007 (consistency only).
New registered long shots:
LS-K (bold, expected to fail): at NUTS3 (within country, 2021), adding log share65 and log share aged 15-64 (demo_r_pjanind3 PC_Y15_64) reduces (beta_GDP - 1) by >=50%.
LS-M (facility-located, second quantity): physicians (hlth_rs_physreg, NR, 2021 or latest common) d21 (NUTS1 = sum of NUTS2 children) >= 0.03 with one-sided P<0.05.
Addendum 3a — 2026-12-17 15:54:25 UTC: PC_Y15_64 does not exist in demo_r_pjanind3; substituting PC_Y20_64 (nearest working-age share) for LS-K before any fit.
