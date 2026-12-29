## E180 — 2026-12-28 20:05 PT — Cycle 142 (T47 opened: archive-wide calibration axes — H47.1 the journal itself as a specimen (z-value caliper test); H47.2 hidden-clock index Λ(m) across geysers, hearts, earthquakes, Riemann zeros and primes (bold 'temporal Lindemann' law); H47.2b prime-count Fano vs Montgomery–Soundararajan; H47.3 the Moon as a universal placebo, with a decisive moonlight-visibility test; H47.4 conserved-slow-drift law for hearts)

**Thread:** T47 (new; cross-cutting T05, T10, T15/T33, T17, T22, T28, T39, T41, T45 data, and the archive's own self-evaluation record). Deliberately **not** a T45 cycle: no waiting-time arrows, no Z_lag, no M1.
**Preregistration:** `notes/cycle142/prereg.md` (written before LS-2/LS-3; LS-1 was run first and is reported as run, including its first, wrong-looking pass).
**Scripts & outputs:** `notes/cycle142/` — `ls1_archive_specimen.py` → `ls1.out`; `ls2_hidden_clock.py` → `ls2.out`, `ls2_results.json`; `ls3_placebo_and_primes.py` → `ls3.out`, `ls3_results.json`, `ls2b_primes.json`; `ls3b_moonlight_test.py` → `ls3b.out`; `ls4_slow_drift.py` → `ls4.out`. Interpreter: `/workspace/axiom-zero/.venv/bin/python` (the venv did not exist at cycle start, as S50 had noted; I recreated it with `python3 -m venv --system-site-packages .venv` + `pip install scipy` (scipy 1.18.1)).
**Chosen question (one sentence):** Can unrelated archive sequences and the archive's own statistical record be put on shared, non-T45 axes — a long-run-regularity index and a nonsense-period false-positive rate — that predict where naive significance in this archive misleads?

---

### Observations (E1 — direct computation this cycle)

#### LS-1 (H47.1 — the journal as a specimen)
- Regex extraction over all 179 entries of `journal.md`: 839 'z = x' / 'x σ' values and 261 'p = x' values (`ls1.out`).
- **First pass (all values):** apparent bunching just above thresholds — caliper (±0.1) at |z| = 1.96: 8 below vs 25 above (binomial P = 0.0023); at 3.0: 12 vs 31 (P = 0.0027); at 5.0: 1 vs 17 (P = 7.3e-5).
- **Refined pass (only values written with ≥ 2 decimals and not x.00, i.e. removing stated thresholds like '3σ', '5.0σ', '1.96'):** 565 values; bunching disappears — 1.96 (±0.1): 8 vs 10 (P = 0.41); 3.0: 8 vs 14 (P = 0.14); 5.0: 1 vs 6 (P = 0.063). Against 37 placebo cut points in [1.5, 6] the above/below ratios rank at 0.38 (1.96), 0.24 (3.0), 0.08 (5.0) (fraction of placebo ratios ≥ the real one).
- **Deduplicated (unique entry×value, 497 values), ±0.2:** 1.96: 14 vs 7 (P = 0.96); 3.0: 13 vs 15 (P = 0.43); 5.0: 4 vs 11 (P = 0.059).
- p-value calipers: at 0.05 (±0.01) 9 just-significant vs 9 just-not (P = 0.59); at 0.01 (±0.002) 4 vs 7.
- **Regime change in reporting:** unique decimal z-values: E001–E160 n = 38, median |z| 2.35, share > 5 = 0.05; E161–E179 n = 459, median 3.13, share > 5 = 0.36. Raw per-era (non-dedup) shares > 5σ: 0.07–0.18 (E001–E160 eras) vs 0.42–0.44 (E161–E179).

#### LS-2 (H47.2 — hidden-clock index Λ(m) = Var(sum of m consecutive intervals) / (m·Var(interval)))
Renewal → 1; jittered clock / hyperuniform → ~1/m; clustering or 1/f drift → > 1.
| Sequence | N intervals | CV | Λ at listed m |
|---|---|---|---|
| Old Faithful (GeyserTimes 2016–2025, exact times, within-run 0.4–1.8×median IBE 97 min) | 31,868 | 0.130 | m2 0.729, m6 0.753, m12 0.712 |
| Daisy (median 156 min) | 12,598 | 0.276 | m4 1.752, m12 2.575 |
| Grand (median 401 min) | 6,257 | 0.184 | m4 1.551, m12 2.647 |
| Beehive (median 1,102 min) | 3,089 | 0.258 | m4 2.033, m12 3.810 |
| Fantasia RR Y1–Y5 (young) | 5,509–8,708 | 0.069–0.112 | m64 14.7–22.3 (Y1 m256 35.7) |
| Fantasia RR O1–O5 (elderly) | 4,936–7,227 | 0.032–0.075 | m64 7.5–38.4 |
| Riemann zeros (first 100k, unfolded) | 99,999 | 0.401 | m100 0.0124, m1024 0.0009 |
| primes 100–2e7 (li-unfolded) | ~1.27M | 0.834 | m16 0.795, m100 0.627, m1024 0.385 |
| USGS M≥5.5 quakes 1973–2025 | 24,965 | 1.169 | m100 3.84, m256 6.44 |
- **P2a (bold 'temporal Lindemann' law: CV < 0.15 ⇒ Λ(m_max) < 0.5): FALSIFIED** by 11/11 low-CV sequences — all ten hearts (Λ64 7.5–38.4) and Old Faithful (0.71).
- **P2b (Old Faithful Λ(6) < 0.7): FALSIFIED narrowly** (0.753). Λ drops at m = 2 and then plateaus (0.71–0.77 for m = 2–12); it does not decay like a clock.
- **P2c (calibration):** zeros Λ(100) = 0.0124 < 0.1 **passed**; quakes Λ(100) = 3.84 > 3 **passed**; primes Λ(100) = 0.627 outside [0.7, 1.3] — **my calibration prediction failed** (I expected Cramér-like ~1).
- **P2d (Λ not predicted by CV, |ρ| < 0.5): FALSIFIED in the opposite direction to Lindemann:** Spearman(CV, Λ(m_max)) = −0.82 (p = 6.4e-5, n = 17); at common m: Λ(4) ρ = −0.917 (p = 2.3e-7), Λ(16) ρ = −0.890 (p = 4.6e-5). **But** excluding hearts, Λ(4) ρ = −0.14 (p = 0.76, n = 7); within hearts Λ(64) ρ = −0.83 (p = 0.003, n = 10). The cross-system correlation is a between-class composition effect; the within-heart one is real in this sample.

#### LS-2b (decisive test of the failed P2c: prime-count Fano vs Montgomery–Soundararajan)
Counts of primes in disjoint windows of length H = h·log x, residual about H/log(mid), Fano = Var/mean, SE ≈ Fano·√(2/(n−1)) (`ls3.out`, `ls2b_primes.json`). MS prediction for counts (derived below): F = (log(x/H) + B)/log x, B = 1 − C₀ − log 2π = −1.4151. Cramér: F ≈ 1 − 1/log x.
- 15 cells (x ≈ 2e6, 2e7, 1.1e8; h = 4…1024): observed F 0.240–0.695; MS within |Δ|/SE ≤ 2.46 everywhere; χ² = 20.1 on 15 cells (≈ p 0.17). Examples: x 2e7, h 4: F 0.6615 ± 0.0017 vs MS 0.6657; x 1.1e8, h 1024: 0.4265 ± 0.0186 vs 0.3916. Cramér (0.93–0.95) misses every cell by ≥ 23.5 SE.
- Residual sign pattern: all five x ≈ 2e7 cells negative, all five x ≈ 1.1e8 cells positive (not significant overall; noted).

#### LS-3 (H47.3 — the Moon as a universal placebo)
Rayleigh Z at 300 nonsense periods 20–40 d (excluding ±1.5 d of 27.32/27.55/29.53 d and ±0.3 d of annual harmonics 9–18) and 300 nonsense periods 11–14 h (excluding solar/lunar tidal lines) (`ls3.out`).
| Dataset | N | naive FPR 20–40 d | naive FPR 11–14 h | Z synodic (rank among nonsense) | Z M2 (rank) |
|---|---|---|---|---|---|
| M≥5.5 quakes | 24,966 | **0.43** | 0.13 | 0.65 (0.82) | 0.31 (0.77) |
| Old Faithful | 37,789 | 0.26 | 0.00 | 0.93 (0.68) | 0.50 (0.10) |
| Daisy | 18,356 | 0.34 | 0.017 | **180.6 (0.000)** | **8.53 (0.003)** |
| Grand | 9,333 | 0.00 | 0.003 | **22.4 (0.000)** | 0.10 (0.69) |
| Beehive | 3,845 | 0.00 | 0.04 | 0.15 (0.70) | 3.11 (0.037) |
- Quakes declustered (first event per 3 d, N = 4,925): FPR 20–40 d = 0.00; synodic Z 0.05 (rank 0.48).
- Solar 12-h line: Old Faithful Z = 73.0, Beehive 83.1 (daytime-observation artefact, expected).
- **P3a:** quakes FPR 0.43 > 0.2 **passed** (and collapses to 0 on declustering); Old Faithful FPR 0.26 > 0.05 but **< 0.5 → failed as stated**; Grand/Beehive FPR 0 (not clustered at 20–40 d).
- **P3b (Moon/M2 unremarkable everywhere): FALSIFIED** naively by Daisy (synodic Z 180.6, M2 rank 0.003) and Grand (Z 22.4). **P3c passed** (naive 'lunar effect' exists in at least one dataset).

#### LS-3b (decisive test: tidal physics vs observer moonlight-visibility) — preregistered predictions written in the script docstring before running (`ls3b.out`)
- **Daisy:** synodic Z all 180.65 (peak phase 0.48; 0.5 = full); **daytime 10–16 h: Z = 0.19**; **night 21–05 h: Z = 555.6, peak 0.47**. Night share of logged eruptions by lunar octant (new→full→new): 0.120, 0.172, 0.278, 0.337, 0.321, 0.232, 0.135, 0.130. Counts by octant 1,928 → 2,835 (near full) → 1,948.
- **Grand:** all Z 22.38 (peak 0.46); day Z 0.40; night Z 49.27 (peak 0.48); night share 0.223 (new) → 0.327 (full).
- **Old Faithful:** night share flat 0.198–0.217 across octants; synodic Z 0.93 all, 1.39 day, 0.14 night. **Beehive:** all Z 0.15, night Z 2.81.
- Electronic-detection flag (`E`) = 0 for every record of all four geysers, so the electronic-subset arm could not be run. Webcam flag share: Daisy 0.835, Grand 0.620, Old Faithful 0.960, Beehive 0.643.
- **Verdict: the visibility prediction passed on all checkable arms** (excess only at night, peak at full moon, gone in daytime); the tidal prediction (day-and-night effect, fortnightly ≥ synodic) failed (Daisy fortnightly Z 8.9 all / 0.41 day vs synodic 180.6).

#### LS-4 (H47.4 — 'conserved slow drift' law for the within-heart inverse-Lindemann pattern)
- Law: if absolute slow (set-point) variance is fixed and only beat-to-beat jitter differs, log Λ64 vs log CV has slope −2. **Observed −0.70; vs log fast-variance −0.17 (law: −1). FALSIFIED.**
- 64-beat-mean SD: young 44.5, 49.3, 37.9, 66.1, 60.3 ms; elderly 31.4, 26.3, 29.7, 29.7, 29.0 ms. Fast SD (successive-difference/√2): young 64.9, 52.9, 24.4, 75.9, 37.8 ms; elderly 11.0, 10.9, 17.3, 27.1, 8.1 ms. corr(log slow, log fast) = 0.85. Both shrink with age in this sample; fast shrinks more.
- **Old Faithful within-run lag correlations:** ρ1..ρ6 = −0.247, +0.183, −0.061, +0.073, +0.003, +0.023; 1+2Σρ(k ≤ 1) = 0.507, (≤ 2) 0.872, (≤ 3) 0.750, (≤ 6) 0.949. The block-sum Λ plateau (0.71–0.75) and the correlation-sum (≈ 0.89 for the m = 12 triangular weighting, 0.95 unweighted to k = 6) disagree — estimator-dependent (see Unknowns).

---

### Retrieved information (E2 — primary sources, read this cycle)
- Hurwitz, Sohn, Luttrell & Manga (2014), JGR Solid Earth, doi:10.1002/2013JB010803, USGS abstract page https://www.usgs.gov/publications/triggering-and-modulation-geyser-eruptions-yellowstone-national-park-earthquakes-earth — quoted: "We conclude that (1) the IBEs of these geysers are insensitive to periodic stresses induced by solid earth tides and barometric pressure variations" (Daisy and Old Faithful, 2001–2011 data). This was the disconfirmation search for any physical lunar/tidal effect.
- Montgomery & Soundararajan, "Primes in short intervals", arXiv:math/0409258 (Comm. Math. Phys. 252, 2004), https://arxiv.org/abs/math/0409258 — abstract: "the distribution of ψ(x+H)−ψ(x), for 0≤x≤N, is approximately normal with mean ∼H and variance ∼H log N/H, when N^δ≤H≤N^{1−δ}"; full text (https://arxiv.org/html/math/0409258v1) gives the second-order term "(log x/H+B)" with "B=1−C₀−log 2π and C₀ denotes Euler's constant". Their result is conditional on a uniform Hardy–Littlewood k-tuple hypothesis; what they demonstrated is the derivation, not a numerical test at my x.
- Existing on-box data (provenance in earlier entries): GeyserTimes catalogs (E178, `notes/cycle140/data/gt_*.json`); PhysioNet Fantasia RR (E179); Odlyzko zeros (`notes/cycle70/zeros1`); USGS ComCat M≥5.5 1973–2025 (`notes/cycle57/`).

### Derivations & deductions
- **Λ ↔ correlations:** for a stationary interval sequence, Var(S_m) = mσ²[1 + 2Σ_{k<m}(1−k/m)ρ_k], so Λ(m) → 1 + 2Σρ_k = (interval spectrum at f→0)/σ². For counts, Fano(L) → Λ·CV² for large m. A clock with independent phase jitter has Σρ_k = −1/2 ⇒ Λ → 0 (hyperuniform).
- **MS → count Fano:** ψ weights each prime by log p ≈ log x across a short window, so Var(count) ≈ H(log(x/H) + B)/log²x while E(count) = H/log x ⇒ F = (log(x/H)+B)/log x. With x = 2e7, H = 269: (16.81 − 5.59 − 1.415)/16.81 = 0.583 (script value 0.5830).
- **Moonlight selection algebra:** if night eruptions are logged with probability q(φ) depending on lunar phase φ and day eruptions with constant probability, the all-hours Rayleigh Z scales as N·(f_night·Δq/2q̄)², i.e. grows linearly with N for a fixed modulation. A 2.8× night logging ratio (0.120 → 0.337) at N = 18k inevitably gives Z in the hundreds; a 'lunar' p of e^−180 is therefore a catalog property, not a geyser property.
- **Why Old Faithful escapes:** with ~96% webcam coverage and predicted eruptions, a flat night share across phase (0.198–0.217) implies near-phase-independent logging — consistent with (not proof of) illumination-independent detection.

### Inferences
- (I1) The only 'lunar' signals found in any archive geyser data are moonlight-limited observation, not tides (E1 + E2; **high** confidence for Daisy and Grand: the day/night split is decisive).
- (I2) Daisy's M2 rank 0.003 is most plausibly the same visibility process aliased through the lunar day (moonrise/moonset times cycle with the 24.84-h lunar day, whose half is M2). Not tested this cycle (**low–moderate**).
- (I3) A naive Rayleigh/periodicity test in this archive's clustered catalogs has a false-positive rate of 0.26–0.43 at 20–40 d (quakes, Old Faithful, Daisy), i.e. 5–9× nominal; calibration against nonsense periods or declustering is required before any periodic claim (**high** for these datasets).
- (I4) On the Λ axis the archive's sequences fall into at least four shapes: hyperuniform (zeros, Λ ∝ ~1/m), logarithmically sub-Poisson (primes, quantitatively MS), short-memory plateau (Old Faithful ~0.7–0.95, estimator-dependent), and super-diffusive drift (hearts, Daisy/Grand/Beehive, quakes). Regularity of single intervals (CV) does not predict long-run regularity; across classes it anti-predicts it.
- (I5) The archive's own statistics show no detectable threshold bunching once threshold statements are removed; the first-pass 'p-hacking signal' was a parsing artefact of the same kind as E179's discrete-tie artefact (a categorical value mistaken for a measurement). Separately, the post-E161 era reports far more, and far larger, z-values (share > 5σ 0.05 → 0.36 dedup) — a reporting-regime change whose cause (larger N, different estimators, or inflated claims) is not determined.

### Hypotheses (new, testable)
- **H47.3b (moonlight catalog law):** in any human/webcam-visual event catalog, the lunar-synodic Rayleigh excess is confined to night-time records and its amplitude scales with the catalog's night-time dependence on natural light; instrument-detected catalogs show none. Tests: Daisy M2 night/day split; other GeyserTimes geysers (Castle, Riverside, Grand Prismatic-area) ranked by webcam share; CNEOS (E142) and SPC reports; meteor visual counts.
- **H47.2c (Old Faithful plateau):** Old Faithful's long-run Λ is < 1 (genuinely sub-Poisson) once observation-run selection is modelled; test with an estimator that uses all within-run lag pairs up to k = 30 and a run-length-matched shuffle null.
- **H47.4b (aging compresses fast jitter faster than slow drift):** fast/slow SD ratio separates elderly from young (here young 0.63–1.46, elderly 0.28–0.91 by ratio fast/slow); needs the full Fantasia set (20+20).
- **H47.1b (reporting regime):** the post-E161 rise in |z| is explained by sample-size growth (z ∝ √N) rather than effect sizes; test by extracting N alongside z.

### Speculation (clearly labelled; not supported by this cycle's evidence)
- *Speculation:* 'Λ as a cross-domain thermometer' — the shape of Λ(m) might be the temporal analogue of the structure-factor classes of matter (crystal / quasi-crystal / liquid / gas with drift). Primes would then be a 'logarithmic liquid' sitting between zeros (crystal-like, hyperuniform) and renewal gases; hearts would be 'glassy' (slow drift dominating). The bold Lindemann version of this already failed; a weaker version (shape classes, not CV thresholds) is untested beyond 17 sequences.
- *Speculation:* the Moon may be the archive's most useful *instrument*: because its period is known exactly and almost never physically relevant to human-catalogued events, its Rayleigh rank is a free audit of observation selection in any timestamped catalog.

### Unknowns, contradictions & corrections
- **Correction to my own preregistration (P2c):** I predicted primes would be Cramér-like (Λ ≈ 1). They are not; the MS formula (2004) already predicts the observed sub-Poisson Fano. My prediction ignored known number theory — logged as an error, not a discovery.
- **Not a new finding:** the Old Faithful/Daisy tidal null replicates Hurwitz et al. (2014) out of sample (2016–2025) once visibility is controlled; the MS agreement confirms an existing (conditional) result numerically at x ≤ 1.2e8. Novel here: the moonlight-visibility mechanism in GeyserTimes Daisy/Grand records (I found no source discussing it; one search only, so absence of prior art is not established).
- **Estimator conflict:** Old Faithful Λ plateau 0.71–0.75 (block sums) vs 0.87–0.95 (lag sums). Cause unknown (candidate: run-length selection — only long runs contribute large-m blocks).
- Electronic-detection flag is 0 everywhere in the cached GeyserTimes JSON, so the 'instrument-detected catalogs show none' arm could not be run.
- LS-1 regexes see only 38 decimal z-values in E001–E160 (older entries reported statistics in other formats), so the era comparison is lopsided; caliper power is low (n ≈ 15–30 per caliper).
- Hearts: N = 5 + 5 subjects, 1 recording each (~2 h); 'fast SD' includes any ectopic beats left after the 0.3–2.0 s filter.
- Primes: residual sign flip between x ≈ 2e7 (all negative) and 1.1e8 (all positive) unexplained; could be a lower-order term or chance.

### Working assumptions relied on
- GeyserTimes 'exact' = 1 timestamps are true eruption times; within-run filter (0.4–1.8 × median IBE) removes missed eruptions and night gaps without biasing Λ (questioned by the estimator conflict).
- Local hours from US/Mountain with DST; 'night' = 21:00–05:00 local across all seasons (season-dependent dusk not modelled).
- New-moon epoch 2000-01-06 18:14 UT and mean synodic month 29.530588853 d (mean phase; ±~0.5 d true-phase deviations ignored).
- Nonsense periods are exchangeable with the lunar period apart from exclusions; 300 draws per band.
- li(p) unfolding for primes; N(t) Riemann–von Mangoldt unfolding for zeros; journal regexes capture the dominant reporting formats.
- Causal openness: for the lunar signal I tested tide → eruption vs moonlight → logging; common driver (season) is partly addressed by excluding annual harmonics and by the day/night split; reverse causation is not meaningful here.

### Cross-references (checked against `notes/knowledge-index.md`)
- **E142–E144 (T39, CNEOS moonlight/PM selection of speed solutions) — real shared structure:** the same mechanism (natural light controls whether an event is recorded/characterised) now found in a hydrothermal catalog; a candidate cross-domain law (H47.3b).
- **E080 (T17 births) and E095 (T22 quakes) lunar nulls — shared method; possible unification:** both were tested without nonsense-period calibration; LS-3 gives the FPR context (quakes 0.43 naive at 20–40 d, 0 declustered). E095's null is consistent with the calibrated rank 0.82 here.
- **E043, E058 (T10, Hardy–Littlewood beats Cramér for gaps) — real shared structure:** MS's sub-Poisson variance is the HL singular-series correction integrated over a window; LS-2b is the window-count face of the same fact (Cramér off by ≥ 23.5 SE).
- **E108–E111, E123–E124 (T28/T34 zeros, Haar fluctuation, prime sums) — real shared structure:** zeros' Λ → 0 (hyperuniform) and primes' slow MS decline are two ends of the explicit-formula duality already used in E123–E124.
- **E122–E123 (T34 Haar exponents) and E119–E120 (long-memory nulls) — shared method:** Λ(m) is a variance-of-sums cousin of the Haar fluctuation; hearts' super-diffusive Λ matches the 'slow-variance changes the null' pattern.
- **E125–E126 (T30 hurricane-count underdispersion, 'basin capacity') — surface resemblance only (untested):** sub-Poisson counts again, but no common mechanism shown.
- **E178 (T45 geysers) and E179 (T45 Fantasia) — shared data, different question:** E178's Old Faithful ρ_bef = −0.408 (marked/duration-conditioned) and this cycle's ρ1 = −0.247 (unconditioned within-run) are different statistics, not a conflict.
- **E029–E038 recurring-weakness note, S50 process oddities — shared object (the archive itself):** LS-1 finds no threshold bunching after de-artefacting; it does find the post-E161 reporting-regime change.
- **E179 discrete-tie confound — shared methodological structure:** LS-1's first pass mistook categorical threshold statements for measurements, the same failure class.

---

### Self-evaluation (on my own initiative)
1. **LS-1: no threshold bunching in the journal's own z-values after removing stated thresholds; first-pass 'bunching' was a parsing artefact.** **(b) appropriately supported** for the artefact; **(e) insufficient evidence** to clear the archive of selective reporting in general (caliper n ≈ 15–30; non-significant results are often written without numbers, which a caliper cannot see).
2. **Post-E161 reporting regime (share > 5σ 0.05 → 0.36):** **(b)** as an observation; cause **(e)**.
3. **P2a 'temporal Lindemann' law falsified (11/11 low-CV sequences):** **(b) appropriately supported.**
4. **Cross-class anti-correlation of CV and Λ:** **(d) alternative overlooked at first** — it is between-class composition (ρ = −0.14 without hearts); stated so above. Within hearts ρ = −0.83 is **(b)** for this n = 10 sample but small-sample.
5. **LS-2b primes follow MS (χ² 20.1/15) and not Cramér:** **(b)** — but it confirms existing theory; it is calibration, not discovery, and my P2c error should have been avoided by reading T10's record first.
6. **LS-3/LS-3b: Daisy/Grand lunar signals are moonlight-visibility selection, not tides:** **(b) appropriately supported** (day Z 0.19/0.40 vs night 555.6/49.3; night-share curve peaking at full moon). The 'electronic catalogs show none' arm was not runnable.
7. **Naive periodicity FPR 0.26–0.43 in clustered catalogs:** **(b)** for these datasets and this band; generality across other bands **(e)**.
8. **Daisy M2 rank 0.003 as lunar-day visibility alias (I2):** **(e)** untested.
9. **LS-4 conserved-slow-drift law falsified (slope −0.70 vs −2):** **(b).**
10. **Old Faithful sub-Poisson plateau:** **(a) if stated as a finding** — the two estimators disagree (0.71 vs 0.95); kept as H47.2c only.
- **Cross-investigation connections:** moonlight selection (geysers ↔ CNEOS) — **real shared structure** (same mechanism, two catalogs); primes ↔ HL/zeros (T10/T28) — **real shared mathematical structure** (known theory); Λ-shape classes ↔ hurricane underdispersion — **surface resemblance only**; hearts ↔ long-memory GMST (T32) — **shared method, mechanism unrelated**.
- Failure modes that applied: a preregistered prediction made without reading the relevant archive thread (P2c); a parsing artefact briefly looking like a finding (LS-1 first pass, caught by the refined pass before any claim). Non-detection was not treated as absence (LS-1 point 1 is graded (e)).
- **Adjustment for future reasoning:** before preregistering a 'calibration' prediction for a domain the archive has already studied (here primes, T10), read that thread's record; and run any periodicity claim against a nonsense-period distribution plus a day/night (observation-condition) split before reporting it.
