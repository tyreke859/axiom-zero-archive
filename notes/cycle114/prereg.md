# Cycle 114 pre-registration (written before downloading CAINC4 2021 values or gazetteer; only line descriptions seen, in cycle113/lsd.out)

Question: is E151's metro/micro step in work-basis earnings (0.068) net cross-boundary commuting (H42.5), and does the unit-boundary mismatch (work vs residence basis) behave as a general source of exponent instability?

Data: BEA CAINC4 2021 (lines 35 earnings by place of work, 36 contributions for govt social insurance, 42 adjustment for residence, 45 net earnings by place of residence, 46 dividends/interest/rent, 47 transfers). NW = L35 - L36 (net, work basis); NR = L45 = NW + L42 (residence basis). County->CBSA from cycle112/cbsa_pop.csv (PEP 2023 delineation), population POPESTIMATE2021. Same row set and overlap definition as cycle113 (rows from fu.py).

FU-A (H42.5 strongest prediction): in the overlap sample, metro step in log10(NR/pop) <= 0.4 x metro step in log10(NW/pop) (controls log10 pop), with the NW step > 0. PASS if both. 
FU-B: metro coefficient on L42/NW (controls log10 pop) < 0 with one-sided P < 0.05 (micros receive relatively more net commuter earnings).
LS-1 (unit-boundary theory): beta of NW and NR vs population fitted (i) over metro CBSAs and (ii) over all counties lying in metro CBSAs. PASS if |dBeta_NW| >= 0.03 and |dBeta_NW| >= 2 x |dBeta_NR| (d = county minus CBSA).
LS-2 (capital captures agglomeration): over metro CBSAs, beta(L46) - beta(NR) > 0 with bootstrap 95% CI excluding 0 (1000 resamples). LS-2b: beta(L47) < 1 with CI upper < 1.
LS-3 (gravity drain): among micros, Spearman rho between L42/NW and log gravity potential G = sum over metros of pop/d^2 (d great-circle km between CBSA internal points, 2021 Gazetteer) >= 0.3, P < 0.01.

## Addendum (written after FU-A..LS-3 results, before running anything below; ~11:52 AM PST)
Planned robustness (not new tests): cluster bootstrap by CBSA of LS-1 dNW and dNR (1000 resamples, counties resampled as whole CBSAs, CBSA-level fit on the resampled CBSAs); LS-3 partial Spearman controlling log10 micro pop.
LS-4 (commute-budget decay length, bold): among micros, fit ADJ/NW = a*exp(-d/lam) + c, d = great-circle km between Gazetteer internal points of the micro and its nearest metro (any size). PASS if fitted lam in [30, 120] km (a one-hour daily-travel budget, Marchetti, implies tens of km, inflated by centroid-to-centroid distance) and the fit's lam 95% bootstrap interval lies inside [15, 200] km.


## Addendum 2 (written 11:52:03 AM PST after LS-4 result; before running anything below)
Note: the first addendum says "~11:52 AM PST"; its true save time is the file mtime recorded in the entry (estimated, not read; E151 lesson).
LS-5 (E150 suppression is commuting): over metro CBSAs, state fixed effects (state = state of the CBSA's first listed county in cbsa_pop.csv). Ratio (beta_within-1)/(beta_pooled-1). PASS if ratio for NW >= 1.10 and ratio for NR <= 1.05.
LS-6 (processing-side fingerprint, T40/T41 analogy): micros with nearest-metro centroid distance < 80 km (2021 Gazetteer, current geography). Mean ADJ/NW by year 1980-2021 from CAINC4. (a) |mean share 2021 - mean share 2019| < 0.005 (BEA's residence adjustment tracks fixed commuting matrices, not pandemic behaviour). (b) the largest absolute year-on-year change over 1981-2021 falls in a year within +-1 of 1990, 2000 or 2010 (base rate 9/41 = 0.22). Each scored separately.


## Addendum 3 (after LS-5/LS-6 results and after reading BEA LAPI methodology ch. VII; before downloading MARPP)
LS-7 (suppression is price levels): BEA MARPP 2021 all-items RPP by MSA (line 1? whichever line is 'RPPs: All items'). Real NR = NR / (RPP/100). Over metro CBSAs with RPP, state FE ratio (beta_within-1)/(beta_pooled-1) for real NR. PASS if ratio <= 1.05 while nominal NR ratio on the same sample stays >= 1.10.

