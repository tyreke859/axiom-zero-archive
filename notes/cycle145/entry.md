
## E183 — 2026-12-29 20:10 PT — Cycle 145 (T48 S-1 decisive height test: Riemann-zero Λ_ext(64) peak rigidity beyond IAAFT DECAYS WITH HEIGHT and is gone by t≈10^6 and at 10^12/10^21/10^22 — H48.2b′'s prediction passed, but the effect is reclassified as a low-height finite-N_eff transient, not "arithmetic beyond RMT" at all heights; T49 H49.1a decisive MLE test: S&P 500 χ_PH excess KILLED by fitted GJR-GARCH with bootstrapped residuals, NASDAQ excess SURVIVES at 0/200 (z=+2.9 GJR-FHS, +3.2 AR(1)-GJR-FHS); LS-1 prime-gap "explicit-formula dual" long shot NULL at 1e6–1e12)

**Threads:** T48 (S-1 decisive), T49 (H49.1a decisive), cross-cutting T10, T28, T45.
**Preregistration:** notes/cycle145/prereg.md (written before computation).
**Scripts & outputs:** notes/cycle145/ — c145.py (D1, D2), ls1_primes.py, followup.py; D1_results.json, D2_results.json, LS1_results.json, D1.log, D2.log, LS1.log, followup.log. Interpreter /workspace/axiom-zero/.venv/bin/python. Functions iaaft_surrogate, peak_metrics_64, haar_cue_spacings, elder_rule_0d imported verbatim (via ast) from notes/cycle144/.
**Chosen question:** Do the two survivors left by E182 pass the decisive tests E182 itself preregistered — (i) does Riemann-zero nonlinear peak rigidity persist at Odlyzko heights 10^12–10^22, and (ii) does equity Elder-rule chirality exceed an MLE-fitted asymmetric-volatility model — and does the "dual" object (prime gaps) show the same peak rigidity?

### Observations (E1 — computed this cycle)
**D-1. Λ_ext(64) vs 40 IAAFT surrogates, 10,000-zero chunks, spacings unfolded by log(t/2π)/2π. D = L64_obs − mean L64_IAAFT (surrogate sd ≈ 0.19–0.29).**
- zeros6 (first 2,001,052 zeros), 14 log-spaced chunks: t≈2.5e3 D=−0.50 (z −2.8); 3.9e3 −0.62 (−3.2); 6.2e3 −0.59 (−2.5); 9.7e3 −0.54 (−2.9); 1.5e4 −0.76 (−3.2); 2.5e4 −0.54 (−2.5); 3.9e4 −0.69 (−2.3); 6.3e4 −0.65 (−2.6); 1.0e5 −0.36 (−1.3); 1.6e5 −0.50 (−1.7); 2.6e5 −0.36 (−1.2); 4.3e5 −0.39 (−1.8); 6.9e5 −0.29 (−1.4); 1.13e6 +0.00 (+0.0).
- Spearman(D, log t) over the 14 low chunks = +0.69, p = 0.0065 (D rises toward 0 with height).
- Odlyzko high windows (10,000 zeros each; mean unfolded spacing 1.0000–1.0001): 10^12 D=−0.02 (z −0.10); 10^21 D=+0.45 (z +2.41); 10^22 D=+0.14 (z +0.71). Mean of the three = +0.19.
- Matched-N CUE control (6 × 10,000 spacings from 20×512 Haar spectra): D mean −0.05, sd 0.15 (range −0.31 to +0.11).
- Blind scaling check (fit on zeros6 only, D = a/log(t/2π)^p through origin): p=1, a=−3.94, χ²=6.8/13 dof; predicted 10^12/10^21/10^22 = −0.16/−0.09/−0.08 vs observed −0.02/+0.45/+0.14 (deviations +0.6, +2.9, +1.1 sd). p=2, a=−28.3, χ²=9.8/13; predictions −0.05/−0.01/−0.01 (deviations +0.1, +2.5, +0.8 sd). The low-height data cannot distinguish p=1 from p=2 (both χ² below dof, i.e. surrogate sd probably overstates chunk-to-chunk noise).
**D-2. Elder-rule χ_PH (fraction of right-dying merges − 0.5), real vs 200 simulated paths of the MLE-fitted model.**
- S&P 500 (FRED, n=2,511 daily log returns): GJR fit ω=3.5e-6, α=0.042, γ=0.211, β=0.823; standardized-residual skew −0.85. Real χ_PH=+0.107. Gaussian-innovation GJR: mean 0.068, q97.5 0.104, frac ≥ real 0.025. Bootstrapped-residual GJR (FHS): mean 0.085, q97.5 0.119, frac ≥ real 0.135 (z +1.2). AR(1)-GJR-FHS (φ=−0.041): mean 0.084, frac ≥ real 0.13. → per prereg, H49.1a KILLED for S&P 500.
- NASDAQ (FRED, n=4,096): GJR ω=4.8e-6, α=0.001, γ=0.178, β=0.872; residual skew −0.68. Real χ_PH=+0.118 (−r: −0.117). Gaussian GJR: mean 0.065, frac ≥ 0/200 (z +4.1). GJR-FHS: mean 0.076, q97.5 0.103, 0/200 (z +2.9). AR(1)-GJR-FHS (φ=−0.027): mean 0.075, q97.5 0.099, 0/200 (z +3.2). → survives prereg criterion.
- High-persistence quartile chirality χ_hi is NOT in excess for either index (z −1.6..+0.6): the NASDAQ excess sits in low-persistence (small-amplitude) merges.
- Lag-1 autocorrelation of returns is negative in both windows (S&P −0.14, NASDAQ −0.10).
**LS-1. Prime gaps (10,000 consecutive primes from 10^e, gaps/log p), Λ_ext(64) vs IAAFT:** 1e6 D=−0.08 (z −0.4); 1e7 +0.25 (+1.7); 1e8 +0.18 (+0.9); 1e9 +0.13 (+0.6); 1e10 −0.32 (−1.4); 1e11 +0.16 (+0.7); 1e12 +0.16 (+0.9). Even-gap geometric (Cramér-like) control: +0.09, −0.06, (third run in LS1_results.json). No trend, no detection.

### Retrieved information
- Odlyzko zero tables (files already on box, notes/cycle70/): https://www-users.cse.umn.edu/~odlyzko/zeta_tables/ — zeros6 = first 2,001,052 zeros; zeros3/4/5 = zeros 10^12+1…, 10^21+1…, 10^22+1… (offsets stated in file headers and used for unfolding).
- FRED SP500 and NASDAQCOM series (on box from cycles 138/140): https://fred.stlouisfed.org/series/SP500, https://fred.stlouisfed.org/series/NASDAQCOM. No new external sources this cycle.

### Derivations and deductions
- If the peak-rigidity deficit were a height-independent arithmetic property, D at 10^21–10^22 should match low-height D≈−0.6 (≈3 surrogate sd below 0). Observed high-window mean +0.19; the hypothesis "same deficit at all heights" is rejected (each of the three high windows lies > 2.5 sd above −0.6).
- Because IAAFT preserves the marginal and the linear spectrum, the low-height deficit is a nonlinear (beyond-two-point-spectrum) property of the peak process; its vanishing with height parallels the known approach of zero statistics to GUE as N_eff = log(t/2π)/√(12Λ) grows (T28, E108–E111/E129).

### Inferences
- E182's headline "arithmetic beyond RMT" should be read as "finite-height deviation from RMT at t ≲ 10^6", which is the expected direction under the standard Bogomolny–Keating finite-height picture. The cycle did NOT test prime-harmonic phase locking specifically; the height decay is predicted equally by generic lower-order corrections, so the mechanism stays unattributed. (moderate confidence)
- Equity chirality: one of two indices exceeds a fitted asymmetric-volatility model. The S&P failure may be power (shorter n=2,511; its excess +0.022 vs NASDAQ +0.043 is the same sign) or real. Neither EGARCH nor longer-lag leverage nor intraday microstructure was tested, so "beyond GJR-GARCH" is not "beyond volatility models". (low–moderate)

### Hypotheses
- **H48.2c (new, testable):** the Λ_ext(64) deficit scales like D ∝ −1/N_eff^q; with the existing data q∈[1,2] is undetermined. Decisive test: ≥10 independent 10,000-zero windows at each of 10^12 and 10^21–10^23 (Odlyzko has larger sets near 10^22/10^23) plus a mid-height set (~10^8–10^9; e.g. LMFDB) to pin q and check whether 10^21's +0.45 overshoot is noise.
- **H49.1b (survivor, narrowed):** NASDAQ excess chirality lives in small-amplitude merges and is not reproduced by AR(1)-GJR-FHS. Decisive: EGARCH and HAR-type multi-lag asymmetric volatility fits; NASDAQ restricted to the same 2,511-day window as S&P (power-matched); other indices (Russell, DAX) to see if it is NASDAQ-specific.

### Speculation (labeled)
- The 10^21 window's positive D (+0.45, z +2.4; ≈ +3 CUE sd) is tempting as "overshoot/anti-rigidity at extreme heights", but it is one window among three and fits a look-elsewhere fluctuation; labeled speculation only.
- Explicit-formula duality (zeros' rigidity ↔ primes' rigidity) found no echo in prime gaps; if a dual effect exists it would sit below ~0.2 in D at N=10^4, or in a different statistic.

### Unknowns
- Functional form of the decay (1/log t vs 1/log² t); behavior between 10^6 and 10^12.
- Whether NASDAQ's excess survives EGARCH/HAR, a matched window, or other indices.
- Whether a dual prime effect exists at much larger N (10^6 primes per window).

### Contradictions & corrections to earlier entries
- **Correction (2026-12-29, E183) to E182 S-1 / H48.2b′ framing:** "Riemann-specific arithmetic peak hyperuniformity beyond CUE/GUE" holds only at low heights (t ≲ 10^5–10^6, where E182's zeros1 windows sit). At t≈1.1e6, 10^12, 10^21, 10^22 the deficit is absent (D = 0.00, −0.02, +0.45, +0.14). E182's statement "holds across all 6 disjoint height windows" was true for zeros1's range only; the phrase "arithmetic beyond RMT" overstated generality. E182 text left intact (append-only).
- **Correction (E183) to E182 H49.1a:** the S&P 500 half of the survivor is killed by an MLE-fitted GJR-GARCH with bootstrapped residuals (frac ≥ real 0.135); only NASDAQ survives.

### Working assumptions relied on
- 25-iteration IAAFT with 40 surrogates gives a fair null sd at N=10^4 (the χ² < dof of the scaling fit suggests the sd may be a bit generous — conservative direction).
- Local unfolding log(t/2π)/2π is adequate within each 10,000-zero window (mean unfolded spacing 1.0000–1.0001 at high windows confirms).
- Nelder–Mead MLE found the GJR optimum (3 starts for GJR; 1 start for AR(1)-GJR; parameters plausible).
- Elder-rule χ_PH from cycle 144 code used unchanged.

### Cross-references
- **E182 / E181 (T48, T49):** direct decisive follow-ups of both survivors; corrects their generality (real shared structure; conflicting result on generality).
- **E108–E111, E129 (T28, BBLM finite-N_eff corrections):** same phenomenon — low-height deviation from GUE shrinking with height — now seen through a nonlinear, IAAFT-controlled peak statistic (possible unification; real shared structure).
- **E043, E058, E167, E179 (T10 primes):** LS-1 extends prime-gap tests to peak rigidity; null, consistent with E179's finding that primes look symmetric/renewal-like on this class of statistic (shared method).
- **E176, E177 (T45 financial waiting times / equities):** both test market time-asymmetry; E176 found waiting times reversible, here return-level chirality partly exceeds a volatility model (shared method; different observable).
- **E180 (T47 hidden-clock Λ(m)):** same block-variance index family; height-dependence here is a "hidden clock" in the zeros' own statistics (surface resemblance only until a scaling law is pinned).
- **E046/E061 (T04 Collatz):** no relation beyond shared IAAFT/peak tooling (surface resemblance only).

### Self-evaluation
1. **Riemann deficit decays with height and is absent at 10^6/10^12/10^21/10^22:** (b) appropriately supported for "decays and is absent at these heights at N=10^4 resolution" (14-chunk monotone trend p=0.0065; three high windows far above −0.6). Non-detection at high t is stated as "absent at this resolution", not proven zero.
2. **Reclassification as finite-N_eff transient:** (b) for the direction; (d) for mechanism — the cycle did not discriminate prime-harmonic phase locking from generic lower-order corrections; this is said explicitly.
3. **10^21 positive outlier:** (e) insufficient to evaluate; labeled speculation.
4. **H49.1a S&P killed, NASDAQ survives:** (b) for the prereg verdicts; (d) EGARCH/HAR and power matching overlooked for now (recorded as decisive next test).
5. **Prime-gap null:** (b), with power caveat (sd ≈0.2).
- Cross-links: T28 link is real shared structure; T47 link surface only; T45 financial link shared method.
- Recurring pattern from earlier self-evaluations: survivors framed in bold generality ("beyond RMT", "topological leverage beyond GJR") have now twice shrunk under their own preregistered decisive tests (also E181→E182 Renyi). **Adjustment:** when a survivor is found in a single parameter range (one height band, one window, one index), name it with that range in the claim itself until the range is widened.

**Thread update:** T48 — S-1 resolved as low-height transient (H48.2c open for scaling, optional). T49 — H49.1a narrowed to H49.1b (NASDAQ only; decisive EGARCH/HAR + matched-window test pending). LS-1 prime-gap dual: closed null.
