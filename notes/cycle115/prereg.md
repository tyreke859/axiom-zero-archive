# Cycle 115 pre-registration (written 7:58 PM PST 2026-12-16, before downloading CAINC4 or reading any non-2021 values)

Question: does E152's LS-1 survivor (county-level work-basis exponent inflated ~+0.085 over CBSA level; residence-basis not) replicate in held-out years and other components, and does it behave as commuting redistribution in time and within CBSAs?

Data: BEA CAINC4 (https://apps.bea.gov/regional/zip/CAINC4.zip), lines 10? no: line 20 population (persons), 35, 36, 45, 46, 47; NW = L35 - L36, NR = L45. Employment by place of work: cycle113/CAEMP25N line 10 (2021). County->CBSA mapping fixed: cycle112/cbsa_pop.csv (2023 delineation), metro CBSAs only (LSAD Metropolitan). Population for both levels = CAINC4 line 20 of the same year (differs from E152 which used PEP 2021; so 2021 is recomputed as a consistency check, not a test). OLS of log10(Y) on log10(pop). d = beta(county) - beta(CBSA).

FU1 (held-out years): in 2010 AND 2019, dNW >= 0.03 and |dNW| >= 2|dNR|. PASS only if both years pass. (E152 cluster-boot dNW 95% [0.054,0.119] width ~0.065; 0.03 threshold sits below the interval, so precision suffices.)
FU2 (components, 2021): workplace-basis employment (CAEMP25N L10) dEmp >= 0.03; residence-basis components L46 (dividends/interest/rent) and L47 (transfers) each |d| < dEmp/2. PASS if all three.
LS-A (bold; rising intercounty commuting): over all years 1969-2021, Spearman(year, dNW) > 0 with P < 0.05 AND dNW(1970) < dNW(2019). (direction test, no magnitude threshold)
LS-B (T41 within-stratum diagnostic; pure redistribution): counties in multi-county metros, CBSA fixed effects (2021): within slope beta_NW >= 1.25 and beta_NR in [0.95, 1.15]. Precision unknown at registration: CBSA-cluster bootstrap reported, and if bootstrap 95% CI straddles a threshold the verdict is 'inconclusive', not pass/fail.
LS-C (T29 x T42 tails; bold): Hill tail index over top 200 counties (all counties, 2021): zeta_NR - zeta_NW >= 0.05 with paired bootstrap 95% CI excluding 0 (work-basis tail heavier).
LS-D (T37/T40 processing fingerprint; probably wrong): in the annual dNW series, |Delta dNW| at 2001->2002 or 2008->2009 (BEA JTW benchmark transitions) exceeds 3x the median |year-to-year Delta|. PASS if either does.
