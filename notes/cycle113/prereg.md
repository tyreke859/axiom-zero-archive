# Cycle 113 pre-registration (written ~8:02 AM PST 2026-12-16, after downloading files and reading headers only; no fits, no counts near thresholds)

Data: E150 rows (CBP 2021 MSA totals × PEP 2021). New: BEA CAEMP25N 2021 county total employment (apps.bea.gov/regional/zip/CAEMP25N.zip) summed to CBSAs via PEP 2023 county rows (cbsa_pop.csv STCOU); Census 2020 UA list (cycle75/ua2020.csv, POP) + UA–county relationship file (tab20_ua20_county20_natl.txt; land area only, so each UA is assigned to the county holding its largest land part); CBP 2019 MSA file; PEP sub-est2023 places (SUMLEV 162).
Overlap sample = E150 definition (metro min pop to micro max pop). OLS log10, HC1.

FU1 (H42.3 core-size reading): CBSA core = largest 2020 UA population among UAs assigned to the CBSA's counties. On the overlap sample with a core found, fit log(payroll/pop) ~ log pop + metro, then + log core. PASS (core explains step) if metro coef with core < 0.5 × metro coef without core (same sample).
FU2 (H42.3 coverage reading): same sample, BEA total employment 2021. Compare metro coef for log(BEA emp/pop) vs log(CBP emp/pop). PASS (coverage explains step) if BEA step < 0.5 × CBP step.
FU3 (pandemic year): CBP 2019 payroll with PEP 2021 pop (2019 pop not in file → noted). LS3 repeat: PASS if metro coef > 0, P < 0.05.
LS-A (designation step = core artefact, window flattening): metros with core found; split at median CBSA pop. Δβ = β_high − β_low for payroll on CBSA pop vs payroll on core pop. PASS if Δβ_core < 0.5 Δβ_cbsa.
LS-B (bunching at the 50,000 place threshold, CDBG-entitlement/"metro principal city" incentive): incorporated places SUMLEV 162 (unique by STATE+PLACE). Statistic R(T) = N[T, 1.04T) / N[0.96T, T). Placebo thresholds T = 20,000…100,000 step 2,500 excluding 50,000 (and excluding 100,000? no: included). PASS if R(50k) exceeds all placebo R (rank 1) for ESTIMATESBASE2020. Report also POPESTIMATE2023 (secondary, same rule).
LS-C (estimate-era drift toward threshold): places with ESTIMATESBASE2020 in [47,500, 50,000): fraction with POPESTIMATE2023 ≥ 50,000 vs fraction of places in [45,000, 47,500) crossing 47,500 (+5.6% growth equivalent). PASS if the 50k crossing fraction exceeds the control with one-sided Fisher P < 0.05.
Nothing else registered; everything else post hoc.

## Addendum (~8:14 AM PST, after FU1–3 and LS-A–C results, before downloading CAINC4)
LS-D (workplace/residence unit mismatch inflates superlinearity; motivated post hoc by payroll-on-core β 0.988): BEA CAINC4 2021 by county summed to CBSAs (PEP 2023 delineation), metros. β_work = slope of log(earnings by place of work, line 35) on log CBSA pop; β_res = slope of log(personal income, line 10, residence basis). PASS if β_work − β_res ≥ 0.03 with the difference's bootstrap 95% CI (1,000 resamples of metros) excluding 0. Note the confound: personal income also contains transfers and dividends, so this is a mixed test.
