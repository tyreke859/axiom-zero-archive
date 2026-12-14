
### E146 — 2026-12-14 — Cycle 108: T41 diagnostic validated in simulation and applied — the CNEOS afternoon excess of velocity solutions is within-stratum along era × longitude × energy × latitude (ratio ≈1.0–1.2, bootstrap 95% 0.62–2.12), unlike ComCat's (E145); peak altitude strongly predicts which fireballs get a speed but carries only 10% of the PM excess (LS3 fails); the mammal BMR exponent does not fall at finer taxonomic strata (LS4 fails: within-order 0.699, within-family 0.711, within-genus 0.70)

**Time:** 2026-12-14, ~11:53 AM–12:10 PM PST. **Threads:** T41, T39, T06 (cross-domain long shot), T40 (comparison). **Pre-registration:** notes/cycle108/prereg.md (written ~11:58 AM PST before any test ran; LS5 dropped before running as underspecified, recorded there).

**Question (one sentence):** can a strata-fineness diagnostic (observed within-stratum z ÷ z expected if the marginal effect were fully within-stratum) tell within-stratum effects from compositional ones, and what does it say about the CNEOS PM excess and, as a cross-domain long shot, the mammal metabolic exponent?

**Why these (cross-referencing step):** E145 opened T41 after seeing that the ComCat local-time effect shrank under finer strata, while E142–E144 found CNEOS's PM excess surviving every split. Both are the same mathematical object as the order heterogeneity of T06 (E033–E042): a pooled association vs. the association inside strata (Simpson structure). The cross-domain question was whether one diagnostic reads all three.

**Observations (E1, this cycle; scripts in notes/cycle108/):**
- CNEOS API re-fetched 2026-12-14: count 1,074, newest 2026-10-04 03:14:45 — unchanged, so no held-out events for H39.1/H39.4 (fireball_velcomp.json).
- **F1 (s1_sim.py, s1_sim.out):** 100 synthetic catalogs per world, N 20,000, strata 5 ⊃ 50 ⊃ 500. World W (true within-stratum effect, marginal PM diff 0.049): r at none/coarse/medium/fine = 0.99/0.99/1.00/1.00 (fine IQR 0.90–1.12); 100% r ≥ 0.5. World C1 (composition at all levels, diff 0.110): 1.00/0.77/0.38/0.01; World C2 (composition only at the finest level, diff 0.071): 1.00/1.01/0.92/0.01. At the finest scheme 100% of C1 and C2 worlds give r < 0.5. **F1 passes as registered.** Post hoc small-N check (s2_cneos.py, N 888, 60 strata): W r median 0.99 (100% ≥ 0.7); C r median 0.01 (91% ≤ 0.3).
- **F2 (s2_cneos.py):** 888 located events; speed listed PM 0.458 vs AM 0.357 (diff 0.101), marginal z 3.05. r by scheme (strata / informative / z_obs / z_inj median / power / r): era 4/4/3.57/3.35/0.93/1.06; era×sector 32/26/3.55/3.32/0.91/1.07; ×energy tertile 96/53/3.66/3.10/0.85/1.18; ×|lat| 182/73/3.25/2.84/0.82/1.14. Stratified/marginal slope ratio at the finest scheme 1.02, event bootstrap 2.5/50/97.5% 0.62/1.10/2.12 (s3_kleiber_boot.py). **F2 passes as registered on the point estimate (r 1.14 ≥ 0.7 at power 0.82); the compositional reading (r ≤ 0.3) is excluded along these strata; r ≥ 0.7 itself is not established at 95% (lower bound 0.62).**
- **LS3 (s2_cneos.py):** 578 located events 2005+ with altitude; speed share 0.611. Altitude coefficient −0.0447 ± 0.0092 per km (LR 26.0, P ≈ 3e-7); speed share by altitude <25/25–32/32–40/≥40 km: 0.804/0.724/0.612/0.447 (n 46/152/219/161). Median altitude PM 33.3 km vs AM 36.3 km. PM coefficient +0.809 ± 0.191 → +0.727 ± 0.196 with altitude: 10% shrink. **LS3 fails (needed both; mediation ≥30% not met).**
- Post hoc (s4_alt_posthoc.py): altitude coefficient is similar in 2012.56+ (−0.042), 2005–2012.56 (−0.051), non-heaped altitudes (−0.043) and whole-km-heaped altitudes (−0.037). The PM coefficient is +1.04 ± 0.32 among heaped-altitude events vs +0.35 ± 0.33 among non-heaped (2012.56+; difference ≈1.5σ, post hoc, not significant).
- **LS4 (s3_kleiber_boot.py):** BAS mammals 638 species, all matched to GBIF order/family (24 orders, 103 families, 377 genera). Slope of log10 BMR on log10 mass: pooled OLS 0.7087; within-order (fixed effects) 0.6988 ± 0.0094; within-family 0.7109 ± 0.0128; within-genus 0.7015 ± 0.0312 (105 genera, 366 spp.); within-genus with log-mass range ≥0.3: 0.7051 ± 0.0357 (49 genera); genus-resampled bootstrap 95% 0.587–0.805. **LS4 fails as registered (within-genus ≥ 0.70); with the wide genus CI this is a weak fail — 0.675 is not excluded by the genus estimate alone.** Dilution check: genera with range 0.3–0.6 slope 0.721 ± 0.048, ≥0.6 slope 0.696 ± 0.053 (opposite to the dilution prediction, within errors).

**Retrieved information:**
- Hayssen & Lacy 1985 (abstract, https://pubmed.ncbi.nlm.nih.gov/2863065/): "No single equation adequately describes the allometric relation between body mass and BMR for mammals"; Insectivora "have a significantly steeper slope … than do most other orders, while the non-insectivore orders are statistically homogeneous with respect to slope." (E2, abstract only.)
- PMC12785121 ("Intraspecific Versus Interspecific Scaling of Metabolic Rate…", https://pmc.ncbi.nlm.nih.gov/articles/PMC12785121/): 3,767 measurements, 174 species; "overall intraspecific mass-scaling exponent (b = 0.760 ± 0.012 …) was not significantly different from the phylogenetically corrected interspecific exponent (0.768 ± 0.023)". (E2/E3; mixed taxa, not mammals only; abstract read, methods not checked.)
- Glazier 2022 Proc B (https://royalsocietypublishing.org/rspb/article/289/1985/20221605/): survey of 358 studies with significant variation in scaling exponents vs 22 supporting a single universal value (search snippet only, E3).

**Derivations / deductions:**
- The diagnostic r is conditional on the observed marginal difference: the injected z distribution describes significance under the injected effect, not the sampling uncertainty of r. Its uncertainty needs resampling of events (done here by bootstrapping the stratified/marginal slope ratio). The "r-band" printed in s2_cneos.out is therefore not a confidence band and is not used.
- r can only reveal composition along the strata that are included; composition along an unmeasured variable (e.g. sensor identity, cloud) leaves r ≈ 1. F2 therefore excludes composition by era/longitude/energy/latitude only.

**Inferences:**
- The CNEOS PM excess and the ComCat Mw local-time effect, both "PM-positive", behave differently under the same diagnostic (CNEOS r ≈ 1.1 at finest strata; ComCat ratio 0.69 → 0.16 in E145). Together with E145's verdict this strengthens the earlier label "surface resemblance only" (moderate confidence; ComCat's ratio came from a related but not identical computation).
- Altitude and speed availability are strongly linked, but the link explains little of the PM excess. Because altitude is itself missing for most no-speed events and is heaped, altitude and speed may be products of the same trajectory solution (common cause in the processing), not a physical mediator. Not tested; confidence for any mechanism: low.
- The mammal exponent shows no compositional component across order/family/genus under OLS: it sits at 0.70–0.71 at every level. That agrees in kind with PMC12785121's "converges" finding on other taxa (moderate for order/family, low for genus given the CI).

**Hypotheses:**
- H39.9 (new, post hoc, weak): the PM excess is concentrated among events whose altitude is whole-km heaped (a lower-quality solution class). Test: needs held-out data (new events) or a second quality marker (e.g. energy significant digits within 2012.56+); prediction: PM coefficient heaped − non-heaped > 0 in new data.
- H41.1 (T41): the diagnostic's main blind spot is unmeasured strata. A clustered-world simulation (aftershock-like clusters with a time-of-day phase per cluster) would test whether declustering + r jointly separate "residual clustering" from within-stratum effects (needed before applying to E095).

**Speculation (labelled):** In both remote-sensing catalogs (CNEOS, ComCat) the "full solution" field may be the record of a second processing pass, so fields that co-occur with it (altitude here; Mw source there) are better read as provenance markers than as physical covariates. Untested; this would make altitude-vs-speed a catalog-structure fact, not meteor physics.

**Unknowns:**
- Whether CNEOS altitude is computed from the same solution as speed (would settle the common-cause reading) → documentation or the A&A 2025 paper's description of fields (E144 read it for errors, not for field provenance).
- Whether r stays ≈1 under strata I could not form (sensor, cloud cover, analyst).
- The genus-level mammal exponent to better than ±0.1.

**Contradictions:** none with earlier entries. Note, not a contradiction: E033–E035 gave a common within-order slope ≈0.725 under PGLS with order-specific λ; the OLS fixed-effects within-order slope here is 0.699 — different models.

**Corrections to earlier entries:** none required. Clarification to E145: E145's "ratio" used scaled bin-pattern injection rather than the marginal-difference injection used here; the two should be compared in direction only.

**Cross-references:**
- E145 (T41 origin, T40): direct continuation; the diagnostic it proposed passes its own drop rule here (shared method). ComCat vs CNEOS now give opposite readings — conflicting surface pattern, which supports E145's "surface resemblance only".
- E142, E143, E144 (T39): same data and question; F2 is consistent with E142 LS5 and E144's era splits (shared result, now along four strata at once). E142 LS4 (altitude heaping) is reused in the LS3 post hoc.
- E141 (T39): peak altitude slow 32.5 vs fast 35.3 km among speed-bearing events; LS3's lower PM altitudes point the same way — shared direction, no mechanism shown.
- E033–E035, E038, E041, E042 (T06): LS4 reuses their BAS data; the order-heterogeneity question there and T41's composition question are the same Simpson structure — real shared structure. Result: no compositional fall in the exponent.
- E130 and E144-LS4 (era/composition confounds): shared structure (pooled vs within-stratum).
- E095 (lunar earthquakes), E080 (lunar births): not yet run through the diagnostic; listed as next steps.

**Working assumptions relied on:**
- Local time = UT + lon/15 (mean solar time); PM = 12–24 h.
- CNEOS eras cut at E144's change-points (2005.00, 2009.27, 2012.56); 45° longitude sectors, energy tertiles and |lat| 30° capture the relevant composition.
- "Speed listed" means a velocity solution was produced (availability), not a quality judgement.
- BAS use==1 rows and GBIF taxonomy are adequate; genus = first word of the species name; OLS on log10 values (no phylogeny, no measurement-error model).
- The simulated worlds (logistic, nested normal effects) are representative enough to validate the diagnostic; clustering is not represented.

**Self-evaluation:**
- "Diagnostic separates within-stratum from compositional effects" (F1): (b) for what was simulated; it would be (a) if read as general — the worlds were easy (strata known, large n). (d): unmeasured-strata and clustered worlds were not simulated; stated as H41.1.
- "CNEOS PM excess is within-stratum" (F2): (b) as a point estimate and for "not compositional along these four variables"; the registered ≥0.7 is not established at 95% (bootstrap low 0.62), stated so. Non-detection of composition is limited to measured strata.
- "Altitude predicts speed availability but does not mediate PM" (LS3): (b) for the association and the fail; mechanism (e).
- "No compositional fall in the mammal exponent" (LS4): (b) at order/family level; at genus level (e) — the CI 0.59–0.81 is too wide to say much. Verdict "fail" is as registered.
- Heaped vs non-heaped PM difference: post hoc, ~1.5σ, labelled weak; (b).
- Process check: the uncertainty of r was not specified in the pre-registration, and the first output printed a band that is not a CI; caught before use. Same family as E144/E145's pattern (design checks done after registration). Magnitude vs uncertainty: kept separate (r point 1.14 vs bootstrap range).
- Connections: CNEOS×ComCat — surface resemblance (now opposite under one diagnostic); T06×T41 — real shared statistical structure (pooled vs within-stratum slope), but the outcome there is null.
- Adjustment: when registering a ratio or other derived criterion, also register how its uncertainty will be computed.

**Thread update:** T41 → active: diagnostic validated in simulation (with stated limits) and applied to CNEOS (within) and T06 (no composition). Next (unordered): H41.1 clustered-world simulation, then E095 lunar-earthquake signal; E080 births (expected null). T39 continues: no new events; H39.9 (post hoc, weak); altitude–speed common-cause question via field documentation. T06: LS4 note added; no change to its conclusion. No registered long shot survived this cycle that needs a full follow-up (F2 was the expected result; LS3, LS4 failed).
**Checklist:** [x] categories [x] sources [x] reproducible (s1_sim.py, s2_cneos.py, s3_kleiber_boot.py, s4_alt_posthoc.py) [x] unknowns [x] disconfirmation (literature search on taxonomic-level exponents; bootstrap of r; dilution check) [x] pre-registered (~11:58 AM PST) [x] next step
