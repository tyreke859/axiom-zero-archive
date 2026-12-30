
## E185 — 2026-12-30 08:20 PT — Cycle 147 (T50 momentum: C1 direction test — does moonlit sky brightness *toward the aurora* explain the red-report deficit? Krisciunas–Schaefer sky-brightness model, poleward vs equatorward vs east/west placebo directions)

**Threads:** T50 (C1 / H50.1), cross-cutting T47.
**Scripts & outputs:** `notes/cycle147/` — geom.py (ephem moon azimuth, Krisciunas & Schaefer 1991 moonlit sky brightness toward chosen directions, logit fits), geom.out, geom2.py/geom2.out (placebo directions, latitude bands, photo split, target-altitude sensitivity), base_az.csv. Reuses notes/cycle146 data and logit/build code (.venv python, ephem).
**Chosen question:** Momentum rule — C1 is the only candidate. Its main open question is mechanism. If the red deficit is caused by moonlit sky lowering the contrast of faint red emission, then sky brightness *in the direction where aurora is seen (poleward)* should carry the effect, and sky brightness in the opposite direction should not. A physical, direction-specific prediction that a phase/behaviour artefact or a generic "moon up" confound would not make.

### Candidate funnel (one line each)
1. **Directional sky-brightness test for C1 (KS model, poleward vs equatorward, E/W placebo).** KEPT: decisive for mechanism, uses existing data, sharp prediction.
2. Photo-level colour measurement from Aurorasaurus images. KILLED: image_url and small_image_url are empty for all 29,870 rows in the public release (checked this cycle).
3. Replicate C1 in historical naked-eye aurora catalogues (Korean/Chinese/European records with colour words) vs lunar phase. KILLED for this cycle: no machine-readable catalogue with colour + time-of-night on box; historical studies already use moon phase as a detection criterion, colour split untested — kept as a future replication route.
4. Replicate C1 in another modern report source (e.g. social-media aurora posts with colour words). KILLED for this cycle: no ready open dataset with locations/times; X search would be biased to photos and storms.
5. Purkinje/mesopic explanation as a known-physiology prediction (red loses first under rising background). Not a separate test — folded into 1 as the "expected" mechanism; noted as a novelty risk.
6. Cloud/light-pollution confound via sky_id field. KILLED as new test: E184 already excluded sky_id=clou with effect intact.
7. Superstorm-night behaviour (H50.2). KILLED: moonlight dynamic range there too small to test.
8. Green-label shift under moonlight as separate claim. KILLED: re-run here shows no directional green effect (below); not pursued.
9. Moon azimuth relative to *magnetic* pole instead of geographic. KILLED for now: minor refinement; geographic used as working assumption.
10. Fresh unrelated datasets (Euclid DR1, NuSTAR). KILLED: momentum rule says push C1 first.

### Observations (E1 — computed this cycle)
Sample identical to E184 (n=9,421 positive night colour reports, 2014–2025, excl. 2024 superstorm nights); controls Kp max, |mlat|, |mlat|², photo flag, sun altitude, year FE, month FE; night-clustered SE. Moon altitude recomputed with azimuth (corr with E184 altitude 1.0).
Covariate S(dir) = log10(1 + B_moon/79 nL), B_moon from Krisciunas & Schaefer (1991) with k=0.2, evaluated at a target point at 15° altitude in a given direction ("pole" = geographic N for northern observers, S for southern).
- Single-covariate fits (log-likelihood; same df): M (E184 proxy) −5752.3 (z −5.63); S_pole −5746.1 (z −6.56); S_eq −5749.9 (z −6.42); S_zenith −5742.6 (z −6.32). Physical sky-brightness model fits better than the ad hoc M by ~6–10 log-lik units.
- **Joint S_pole + S_eq:** S_pole −1.605 (z −3.16), S_eq +0.900 (z +2.18). Poleward brightness carries the deficit; equatorward brightness gets the opposite sign once poleward is held fixed (corr S_pole–S_eq 0.992, so these are contrasts).
- S_zenith + D (D = S_pole − S_eq): S_zen z −5.51, D −0.870 (z −2.06).
- **Placebo directions:** S_east + S_west: −0.422 (z −1.72), −0.063 (z −0.24) — no comparable asymmetry. S_pole vs S_east: −0.390 (z −1.36) vs −0.146 (z −0.60). S_pole vs S_west: −0.607 (z −2.14) vs +0.052 (z +0.20).
- **Consistency of the pole-vs-equator contrast (S_pole beta / S_eq beta, z):** |mlat|<55: −1.29 (−1.69) / +0.59 (+0.95); 55–60: −2.28 (−2.53) / +1.35 (+1.80); ≥60: −1.55 (−1.71) / +0.99 (+1.32); photo reports: −1.47 (−2.05) / +0.69 (+1.16); non-photo: −1.82 (−2.39) / +1.23 (+1.92); target altitude 5°: z −2.49/+1.79; 30°: −3.43/+2.03; 50°: −3.01/+1.24. Same sign in all 8 splits.
- Moon-up subsets by moon side: moon in poleward half n=776, M beta −2.00 (z −1.75); equatorward half n=2,569, −1.08 (z −3.97). Interaction M×(poleward side) −1.14 (z −1.50).
- Green outcome, S_pole + S_eq: +0.33 (z +0.42), −0.02 (z −0.03) — no directional green effect.
- A numpy sqrt RuntimeWarning appeared in geom2 (from the reused build/control code, not the KS terms); fits completed; not investigated.

### Retrieved information
- Krisciunas, K. & Schaefer, B. E. 1991, "A model of the brightness of moonlight", PASP 103, 1033 — model form used (recalled from the standard formula, not re-fetched this cycle; working assumption). [E2/E3]
- Novelty searches this cycle (web): "moonlight suppresses red aurora color reports observers statistical"; "aurora moon color citizen science reports lunar illumination red 630 nm perception study"; "Purkinje effect red aurora visibility moonlit sky mesopic vision aurora colour"; "historical aurora records red colour lunar phase moonlight bias catalogue". Results: tour guides (moon reduces aurora visibility), colour explainers, Purkinje-effect pages, Grandin et al. 2024 magenta aurora (phys.org), "Faint red auroras as seen from Japan..." (JSWSC 2026, doi 10.1051/swsc/2026004), historical catalogues (Chinese official histories 511–1876, EPS 2023; Korean records, Wang 2021 JGR), and "Color recognition and discrimination under full-moon light" (Applied Optics 33, 4741, 1994, doi 10.1364/AO.33.004741). None reports a moonlight dependence of reported aurora colour. Still not an ADS full-text search. [E3/E4]

### Derivations
- A contrast mechanism predicts dependence on sky brightness near the aurora, which for most observers is poleward; a lunar-phase, tidal, behavioural or "who goes out on moonlit nights" mechanism predicts no directional preference. A generic moon-altitude confound predicts symmetric E/W and N/S dependence.
- Why equatorward gets a positive sign when poleward is fixed: with S_pole held, larger S_eq means the moon sits on the equatorward side (less light toward the aurora), so the contrast term behaves as a direction indicator. This is the expected sign under the contrast mechanism, not an independent effect.

### Inferences
- The red deficit tracks modelled moonlit sky brightness toward the poleward sky more than toward the equatorward, east or west sky, consistently in sign across latitude bands, photo/non-photo and target altitudes (each split ~1.7–3.4σ; full-sample contrast z ≈ 3). This favours a sky-contrast mechanism (faint 630 nm red emission lost against moonlit sky) over phase or behavioural explanations. (moderate)
- Because the directional signature appears in photo and non-photo reports alike, the masking acts on what is visible/recorded in the sky, not only on human colour vision; camera processing alone is a less likely sole cause. (low–moderate)
- Implication for C1's novelty: the mechanism is the "expected" one from known physics (moonlit background + faint red emission + weaker red sensitivity). What would be new, if undocumented, is the quantified, direction-specific bias in a large citizen-science colour record — an observational-bias result, not a new physical law.

### Hypotheses
- **H50.1b:** Using magnetic-pole azimuth (or the actual auroral-oval direction from Kp) instead of geographic north will strengthen the directional contrast. Testable on box.
- **H50.3:** Studies that use Aurorasaurus (or similar) colour reports to infer red-aurora latitude extent (e.g. SAR-arc or storm-time red-aurora mapping) carry a moon-dependent bias of ~×0.3 in odds under a high full moon; correctable with S_pole as a covariate.

### Speculation (labeled)
- Historical low-latitude "blood-red" aurora records may be biased toward moonless nights for the same reason; could matter for reconstructions of great storms. Untested.

### Unknowns
- Whether an ADS/Scholar full-text search finds prior documentation.
- Magnetic vs geographic direction; real auroral azimuth per report (the data have no viewing direction except free text in height_other, e.g. "in WEST").
- Independent replication source.

### Contradictions & corrections
- E184 inferred "sky brightness rather than phase" from altitude stratification; this cycle adds direction specificity consistent with it. No correction.
- East placebo is mildly negative (z −1.72), so the directional contrast is not perfectly clean; pole-vs-east comparison is weaker (z −1.36 vs −0.60) than pole-vs-west or pole-vs-equator.

### Working assumptions
- KS 1991 constants (k=0.2, 79 nL dark sky) adequate as a monotone proxy; a single target altitude (15°) representative; geographic pole direction stands in for auroral direction.

### Cross-references
- E184 (C1 origin), E180–E181 (T47 moonlight observer selection, GeyserTimes) — shared structure: observer records filtered by sky brightness (real shared mechanism, different observables).

### Self-evaluation
1. **KS sky brightness explains the deficit better than M (range: same sample as E184):** (b) appropriately supported (likelihood comparison, same df).
2. **Directional (poleward) dependence:** (b)/(e) — consistent signs in 8/8 splits and E/W placebo mostly null, but individual splits are ~2σ and east placebo is not fully null; moderate.
3. **Mechanism = sky contrast, not camera-only:** (e) insufficient for strong claim — photo flag does not tell whether colour came from the photo.
4. **Novelty of C1:** (e) still insufficient; and the mechanism being expected lowers how surprising it is — (d) worth noting that a reviewer could call it a predictable bias.
- Cross-link to T47 is real shared structure (sky-brightness filtering of observer logs), not surface resemblance.

**Thread update:** T50 — H50.1 strengthened with direction test; next: magnetic-azimuth version, free-text viewing direction ("in WEST", "north"), ADS full-text novelty search, independent replication source.

**Learn-what-works note:** Survivors have come from large recent citizen-science/observer logs crossed with sky-condition physics (T47 → T50); heavily mined objects (primes, zeros, indices) keep yielding known or transient effects.

**Cycle verdict:** Yes, conditionally — the red-aurora report deficit is direction-specific (tracks moonlit brightness of the poleward sky, ~3σ contrast; Aurorasaurus 2014–2025 excl. 2024 superstorms), supporting a sky-contrast mechanism; new only as a quantified observational bias, and only if undocumented.
