# Cycle 112 pre-registration (written ~7:58 PM PST 2026-12-15, after feasibility counts in load.py, before any exponent was fitted)

Data: Census CBP 2021 MSA file (cbp21msa.txt, naics '------' totals: emp, annual payroll ap ×1000 USD, est) merged on CBSA code with Census PEP cbsa-est2023-alldata (POPESTIMATE2021). Matched 872 CBSAs (377 metro, 495 micro). State = first state in the CBSA name.
Feasibility (printed before registering): metro/micro population overlap 57,683–203,875 (157 metro, 153 micro); 42 states with ≥5 CBSAs.

All fits OLS on log10; SE HC1 (state-clustered SE reported as secondary).

LS1 (T41 × T29 × T06 — composition): metros only. β_pooled = slope of log payroll on log pop. β_within = same with state fixed effects (states with ≥3 metros). PASS if (β_within − 1) ≤ 0.5 (β_pooled − 1) [at least half of the superlinear excess is between-state]. Also report the T41-style ratio (β_within−1)/(β_pooled−1).
LS2 (top-heavy superlinearity): metros split at median pop. PASS if β_low's 95% CI includes 1.0 AND β_high − β_low > 0 with one-sided P < 0.05.
LS3 (designation step, T37/T38 × T29): CBSAs in the overlap range; log(payroll/pop) on log pop + metro dummy. PASS if metro coefficient > 0 with P < 0.05 (two-sided).
LS4 (all excess in firm size): metros. PASS if β_est ∈ [0.95, 1.05] AND β(emp/est) > 0.05 with 95% CI excluding 0.
No other tests are registered; anything else is post hoc.
