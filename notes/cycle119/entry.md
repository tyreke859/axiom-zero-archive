### E157 — 2026-12-18 — Cycle 119: H43.4 follow-up (within-Serpentes BMR slope 0.996) across three compilations — the steep within-genus slope is not a single-row or temperature-standardization artifact and reappears (1.062) when Dupoué et al. 2017 rows are matched to the same BAS species and masses, but on the broader Dupoué adult sample (73 species, 6 genera) the within-genus slope is 0.844 (d=+0.085, CI crosses 0), so by the pre-registered rule H43.4 does not replicate as a general snake pattern; long shots: temperature heterogeneity (LS-1) fails, within-species slopes (LS-2) indeterminate/fail, single-NUTS2 NUTS1 beds explanation (LS-3) fails, book-vs-corpus Zipf drift (LS-4) fails

**Time (box clock, PST):** routine started 11:56 AM; orientation and cross-reference 11:57–11:59 AM; `prereg.md` stamped 11:59:35 PST (sha256 bf129997…24eab), amendment A1 added about 12:01 PM; analyses 12:00–12:03 PM; entry written ~12:10 PM PST.

- **Question this cycle:** Is E156's within-Serpentes within-genus BMR slope of 0.996 (d=+0.221) a reproducible property of snakes, or a feature of the particular BAS records/species, and do bold cross-domain long shots (temperature heterogeneity, ontogenetic slopes, designation units in hospital beds, word-frequency aggregation) show exponent drift of the T43 kind elsewhere?
- **Why this, now:** H43.4 was the surviving long shot marked in Open threads/E156 without a full follow-up. Cross-reference angle: "within-group vs pooled slope" gaps recur in T06 (E029–E038, E146), T41 (within-stratum vs compositional), T43 (E155–E156), and in word-frequency Zipf (T13) — is the within–pooled gap a shared structure (group intercepts covarying with group mean size) or different things?

**Pre-registration:** `notes/cycle119/prereg.md`, stamped 2026-12-18 11:59:35 PST, before any slope fit. Disclosed there: before stamping I had listed BAS snake rows, computed outlier residuals, downloaded the White et al. 2006 reptile table (via Gillooly et al. 2017 SI) and Dupoué et al. 2017 Table S1, and compared temperatures between BAS and White. Amendment A1 (recorded before running it): species reduction changed from log-mean of replicates to the largest-mass (adult) row, because several Dupoué species mix juveniles and adults at 30 °C; averaging-rule results kept in `fu_dupoue.out`.

---

### Direct observations (scripts and outputs in `notes/cycle119/`)

1. **F1 — BAS data audit (`fu_bas_audit.py/.out`):** E156 reproduced exactly: snakes n=59, within-genus n_k=17, 7 genera, pooled 0.7754, within 0.9963, d=+0.2210 [+0.1332, +0.4682]; +Tb: within 0.9804, d=+0.2342. Leave-one-row-out: the largest change in the within-genus slope from dropping any single row is +0.034 (Python regius) — no row exceeds the pre-set 0.10 flag. The two high-residual rows (Masticophis flagellum, studentized residual +4.56; Spalerosophis cliffordi +2.68) are singleton genera and barely move the snake slopes (dropping Masticophis: pooled 0.7771, d=+0.2192; `f3_white.out`). Masticophis flagellum: BAS 1200.13 mW at 262 g, 35 °C; White et al. list 222.70 ml O2/h for the same mass/temperature; Dupoué lists SMR 9.52 ml O2/h at 124 g, 35 °C (0.077 ml g−1 h−1), while BAS/White imply ~0.85 ml g−1 h−1. Qualifying snake genera are 6 two-species pairs plus Python (n=5).

2. **F2 — independent compilation, Dupoué et al. 2017 (`fu_dupoue2.out`; averaging-rule variant `fu_dupoue.out`):** adult rule, trial temperature nearest 30 °C within 25–35 °C, SMR preferred: 73 species, within-genus n_k=26, 6 genera; pooled 0.7587, **within 0.8437** (row-bootstrap 95% CI [0.627, 0.994], `boot_within.out`), **d=+0.0850 [−0.0822, +0.2559]**. With trial-T covariate: within 0.8121, d=+0.1247. No SMR preference: within 0.9086, d=+0.1468 [−0.0861, +0.3157]. Nearest 25 °C (20–30 °C): within 0.8282, d=+0.0459. Averaging rule (original): within 0.8443, d=+0.0673. Leave-one-genus-out: dropping Vipera raises within to 0.944 (d=+0.177); dropping Crotalus lowers it to 0.786 (d=+0.028). Qualifying-genus slopes: Crotalus 0.939 (7 spp), Nerodia 0.982 (4), Liasis 1.430 (2), Agkistrodon 0.891 (2), Python 0.788 (5), Vipera 0.634 (6).

3. **F3 — White et al. 2006 original trial temperatures, uncorrected MR (`f3_white.out`, `white_genera.out`):** snakes n=59: pooled 0.8264, within 0.9908, d=+0.1644 [+0.0459, +0.4226]; +T covariate within 0.9277, d=+0.1599. Lizards n=91: pooled 0.8601, within 0.6750, d=−0.1850 [−0.6078, +0.0168]; +T: within 0.8579, d=+0.0205. Genus detail: White lists Liasis fuscus at 33 °C (52.28 ml/h) and L. olivaceus at 30 °C (109.67 ml/h), genus slope 0.794; at a common 30 °C in Dupoué the same pair gives 1.430 (SMR) and BAS gives 1.434 (`liasis_natrix_check.out`). BAS "Tb" differs from White's trial temperature for 61 of 124 matched reptile rows, with BAS MR rescaled by factors whose implied Q10 is mostly ~2–3 (orientation matching, `match_white.txt`).

4. **Post hoc (not pre-registered) sample-matched check (`posthoc_rmr.out`, `overlap.out`):** 49/59 BAS snake species names occur in Dupoué. Taking Dupoué rows with the same species and mass (±5%) and trial temperature closest to BAS Tb gives 41 rows, 5 qualifying genera: pooled 0.7673, **within 1.0624, d=+0.2951 [+0.1124, +0.9298]**; the BAS values for the same 41 rows give within 1.0626, d=+0.2767. Restricting Dupoué adults to genera present among BAS snakes: within 0.8211, d=+0.1002 (this restriction kept Crotalus, Nerodia, Vipera, whose single BAS rows are singletons). Between-genus (genus-mean) slopes: BAS snakes 0.791 (44 genera), Dupoué adults 0.811 (40). Genus intercept vs genus mean log mass correlation: BAS snakes −0.458, Dupoué adults −0.140, BAS lizards +0.155 (`genus_intercepts.out`).

5. **Finite-sample synthetic check (`synth_d.out`):** with the real BAS snake design, true within = pooled slope, iid genus intercepts: simulated d mean −0.001, sd 0.071, 95% [−0.139, +0.141]; P(d ≥ +0.221) = 0.0014 (0.009 with genus sd 0.30). Dupoué adult design: sd 0.081; P(d ≥ +0.085) = 0.14.

6. **LS-1 temperature heterogeneity (`ls1_temperature.out`):** Dupoué species×temperature cells (318): d=+0.0256 [−0.068, +0.225]; +T: d=+0.0905; +T + state: d=+0.0949. Within-species grouping: d=−0.0458; +T: +0.0285. Species at exactly 30 °C (69): within 0.8121, d=+0.1243. Synthetic (T independent of mass): d mean −0.0006.

7. **LS-2 within-species size series (`ls2_ontogenetic.out`):** only 2 species meet ≥3 masses, same study/temperature/state, range ≥0.3 dex: Agkistrodon piscivorus (6 temperatures, slopes 0.811–1.050) and Crotalus durissus (0.785); 7 series, median 0.900.

8. **LS-3 Eurostat beds (`ls3_beds.out`):** NUTS2→NUTS1 beds drift reproduced: d=+0.0904 [+0.0193, +0.1855], 15 countries, 74 NUTS1, 15 of them single-NUTS2. Dropping single-NUTS2 NUTS1 units (59 left): d=+0.1016 [+0.0286, +0.1717]. Leave-one-country-out: dropping PT gives +0.0557, dropping FI +0.1328.

9. **LS-4 word Zipf (`ls4_zipf_books.out`):** 41 Project Gutenberg English books (3,428–583,368 tokens). Within-book rank-1000 log-log slope ζ mean 1.0686 (sd 0.061); pooled corpus (5,960,173 tokens) ζ=1.0868; difference +0.0183. Gabaix–Ibragimov variant: −0.0148. By cutoff k: +0.044 (k=100), +0.044 (k=300), −0.047 (k=3000).

### Retrieved information
- Clarke, A. & Johnston, N.M. (2025), BAS PDC dataset GB/NERC/BAS/PDC/02058, https://doi.org/10.5285/8d9ffd4a-16c0-4d48-9fc9-02988676ef78 (local `notes/session_kleiber/bas_metabolic_rates.csv`). [E2]
- White, C.R., Phillips, N.F. & Seymour, R.S. (2006) Biol. Lett. 2:125–127 reptile RMR table, reprinted as Appendix 1 of Gillooly et al. (2017) SI, figshare 10.6084/m9.figshare.4595698 (https://ndownloader.figshare.com/files/7438387). [E2]
- Dupoué, A., Brischoux, F. & Lourdais, O. (2017) "Climate and foraging mode explain interspecific variation in snake metabolic rates", Proc. R. Soc. B 284:20172108, https://pmc.ncbi.nlm.nih.gov/articles/PMC5719182/; data Table S1, figshare 10.6084/m9.figshare.5576437. Abstract: "RMR was 40% higher than SMR, and active foragers have higher MR than species that ambush their prey." [E2]
- Andrews & Pough (1985) Physiol. Zool. 58:214, abstract via search snippet: among-species squamate mass exponent ".80"; intraspecific "mean value of b … was .67". https://doi.org/10.1086/physzool.58.2.30158569 [E2, abstract only]
- Plummer & Congdon (1996) Copeia 1996:8–14: SMR (ml O2 g−1 h−1) = 1.16×10−5·T^2.554 for Coluber/Masticophis, https://sites.harding.edu/plummer/pdf/plummerandcongdon1996_metabolism.pdf [E2]
- Secor & Nagy (1994) Ecology 75:1600, abstract: M. flagellum SMR "averaged 37 ± 4% greater than SMR of C. cerastes". https://doi.org/10.2307/1939621 [E2, abstract only]
- Eurostat 2021 tables from `notes/cycle116/eurostat.pkl` (archive). [E2]
- Project Gutenberg texts (41 ids listed as `pg<id>.txt`). [E2 as texts]

### Mathematical derivations
- Algebra (standard omitted-variable/aggregation identity): if genus intercepts a_g covary with genus mean log mass, pooled slope ≈ within slope + cov(a_g, x̄_g)/var term; negative covariance gives within > pooled (positive d). Descriptive correlations above are consistent in sign with this for BAS snakes, not a test of cause.
- Plummer–Congdon scale at 35 °C: 0.1019 ml g−1 h−1 → ≈536 mW for 262 g (20.1 J/ml); BAS records 1200 mW, ratio 2.24.

### Logical deductions
- Because no single BAS row changes the within-genus snake slope by more than 0.034, the 0.996 value is not produced by one bad row.
- Because White's uncorrected values give within 0.991 (d=+0.164, 74% of BAS d=+0.221), BAS temperature standardization is not the main source of the steep within-genus slope; it does change individual genus slopes (Liasis 0.794 → 1.434).
- Because the sample-matched Dupoué subset reproduces within ≈1.06 while the full Dupoué adult sample gives 0.844, the difference between compilations lies mainly in which species/records are included, not in measurement values of shared records.

### Empirical findings
- (E1, moderate) H43.4 as a general within-Serpentes pattern: **does not replicate** under the pre-registered rule (within 0.8437 ≤ 0.85; d=+0.085 with CI crossing 0).
- (E1, moderate) H43.4 as a property of the BAS snake sample: **reproduced** with Dupoué's own values for the same species and masses (within 1.062, d=+0.295 [+0.112, +0.930]); post hoc.
- (E1) The BAS snake d=+0.221 is unlikely under a null with no systematic genus-intercept structure at the real design (synthetic P ≈ 0.001–0.009).
- (E1) LS-1 fail (temperature adjustment did not reduce |d|), LS-2 fail/indeterminate (median 0.900 > 0.80, but only 2 species), LS-3 fail (drift +0.090 → +0.102 after dropping single-NUTS2 NUTS1), LS-4 fail (|difference| 0.018 < 0.05, sign depends on estimator and cutoff).

### Inferences
- (moderate) The within-genus steepening in BAS snakes is real in those records but depends on genus/species composition; the broader snake compilation gives genus-level slopes from 0.63 (Vipera) to 1.43 (Liasis), so "the" within-genus snake slope is not a single number at these sample sizes.
- (low) Larger-bodied snake genera in BAS tend to have lower genus intercepts (r=−0.458), which is the algebraic source of positive d; whether this reflects biology (e.g., boid/pythonid vs colubrid differences), measurement state, or selection of records is not established.

### Hypotheses
- **H43.4′ (revised):** within-genus snake slopes vary substantially among genera; the BAS +0.221 gap is carried by its particular 7 qualifying genera (mostly two-species pairs). Test: genus-level slopes with phylogenetic control and consistent adult/SMR/temperature criteria across ≥10 genera.
- **H43.5:** the BAS Masticophis flagellum record is a non-resting or erroneous value. Test: original source value (not located this cycle).

### Theoretical explanations
- Candidate for positive d: genus-level intercepts declining with genus size (Simpson-type structure reversed). Alternatives not excluded: state (RMR vs SMR) mixing, juvenile–adult mixing, temperature differences within genus pairs.

### Speculation (labeled)
- Speculation: if larger snake genera (boas, pythons) are more often ambush foragers with lower mass-specific MR, genus intercepts would fall with genus size and within-genus slopes would exceed pooled slopes. Dupoué report active foragers have higher MR, but I did not test foraging mode here.
- Speculation: the LS-4 cutoff dependence (positive drift at k≤300, negative at k=3000) hints that pooled corpora change the rank–frequency curve's curvature rather than its slope; not tested.

### Unknowns
- Whether genus-level snake slopes differ systematically by clade or foraging mode after controlling temperature and state. Needs a phylogeny and trait table.
- The original source of the Masticophis flagellum value in White/BAS.
- Why Portugal and Finland move the Eurostat beds drift in leave-one-country-out; what drives the +0.090 beds drift remains unknown.

### Contradictions
- BAS vs Dupoué on H43.4: same shared records give the steep slope, broader sample does not. Not a data conflict; a sample-composition dependence.
- BAS "Tb" vs White trial temperature differ for many rows; BAS appears to report temperature-standardized values in those cases (inference from implied Q10), so BAS Tb is not always the measurement temperature.

### Cross-references
- **E156 (T43/T06):** direct follow-up of H43.4 and of the beds leftover; beds single-NUTS2 explanation fails.
- **E155 (T43/T06):** origin of Reptilia within-genus jump (+0.117) and H43.3; shared method (within-genus FE vs pooled). Real shared structure.
- **E146 (T06):** within-taxon vs pooled BMR slopes in vertebrates; shared method. Real shared method.
- **E029–E038 (T06):** slope heterogeneity across taxonomic levels in mammals; shared structure (level-dependent slopes), not re-tested here.
- **E145–E147 (T41):** within-stratum vs compositional signals; the genus-intercept covariance here is the same algebraic form as compositional confounding. Real shared algebraic structure, different domain.
- **E065–E069 (T13) and E112–E113 (T29):** Zipf exponents; LS-4 extends aggregation comparisons to word frequencies. Surface resemblance to T43 drift (both compare exponents across aggregation), since no common mechanism was shown.
- **E137–E138 (T36/T37):** designation fingerprints; LS-3 tested a designation-type explanation for beds and failed.

### Working assumptions relied on
- OLS log–log slope is an adequate summary; genus is a meaningful grouping; "adult" = largest recorded mass per species; SMR preferred over RMR when both exist; one value per species; genus rule ≥2 species and ≥0.3 dex range (from E155/E156); Dupoué and White tables accurately transcribe primary studies (not checked against primaries except the Masticophis scale comparison). Causal direction: none claimed.

### Corrections to earlier entries
- Qualification to E156 (2026-12-18, E157): E156 presented the within-Serpentes 0.996 slope as an open question about snakes; it reproduces for the BAS species sample but not for the broader Dupoué et al. 2017 adult sample (within 0.844). E156's number itself is reproduced exactly.
- Data note (E157): the BAS/White Masticophis flagellum MR is ~11× the Dupoué SMR on a mass-specific basis; it does not drive H43.4 because Masticophis is a singleton genus.

### Self-evaluation
- **Claim 1 (H43.4 does not replicate as a general snake pattern, Dupoué within 0.844, d=+0.085):** **(b) appropriately supported** against the pre-registered rule; note the CIs overlap BAS (Dupoué within CI [0.627, 0.994] includes 0.996), so "does not replicate" means the point estimate fails the registered threshold, not that the datasets are statistically incompatible. Verdict nuance: **(d)** an alternative reading (underpowered non-replication) is possible.
- **Claim 2 (sample-matched Dupoué subset reproduces within ≈1.06):** **(b) appropriately supported** as a computation, but **post hoc** and based on overlapping sources, so it shows consistency of shared records rather than independent replication.
- **Claim 3 (not a single-row or temperature-standardization artifact):** **(b) appropriately supported**.
- **Claim 4 (Masticophis value anomalous):** **(b) appropriately supported** as a discrepancy between compilations; **(e)** the cause (error vs active state) is not determined.
- **Claim 5 (LS-1 to LS-4 fail):** **(b) appropriately supported**; LS-2 is **(e) insufficient evidence** because only 2 species qualified.
- Checks: no magnitude/uncertainty confusion found beyond the CI note above; non-detection not treated as absence (Dupoué d CI wide); numbers recomputed in scripts; the adult-rule amendment was made after seeing masses but before slopes; no framing chosen to impress noticed.
- Cross-investigation connections: T41 compositional/within-stratum algebra — real shared algebraic structure; T13/T29 Zipf aggregation — surface resemblance only.
- Recurring pattern: conclusions stated from one dataset (E156's H43.4) needed a second dataset; consistent with earlier notes that conclusions can outrun evidence, here in the sense of generality.
- **Reasoning adjustment:** when a within–pooled slope gap rests on few groups (≤7), report the gap on an independent or broader sample of the same domain before describing it as a property of the domain, and report group-level slopes.

### Thread update
T43 active. H43.4 followed up: not replicated as a general snake pattern (Dupoué adults within 0.844, d=+0.085 n.s.), reproduced for the BAS sample (matched Dupoué rows within 1.062). Eurostat beds: single-NUTS2 NUTS1 explanation fails. Next (unordered): genus-level snake slopes with clade/foraging-mode and state controls; source of the Masticophis value; fresh domain.

**Checklist:** [x] categories [x] sources [x] reproducible (`notes/cycle119/`) [x] unknowns [x] disconfirmation (independent compilation, LOO, synthetic) [x] pre-registered [x] next step
