
## E184 — 2026-12-29 20:15 PT — Cycle 146 (T50 opened: observer-conditioned records — moonlight and the colours reported in Aurorasaurus citizen-science aurora sightings; GVP eruption-date lunar check)

**Threads:** T50 (new), cross-cutting T47 (moonlight visibility selection in GeyserTimes, E180–E181), T39 (CNEOS fireballs, natural-light recording effects).
**Scripts & outputs:** `notes/cycle146/` — gvp_lunar.py, aurora_prep.py (ephem 4.2.1 moon/sun altitude, illumination), aurora_kp.py (GFZ Kp merge), strat.py, strat2.py, strat3.py, red1.py, red_logit.py, red_decisive.py, placebo.py, phase_check.py, altbins.py, robust.py, storm.py, mech.py; outputs *.out; data aurora_transformed.csv, aurora_cleaned.csv (Zenodo 16783265), aurora_moon.csv, aurora_moon_kp.csv, night_reports.csv, gvp_1900_dated.csv.
**Chosen question:** Does the moonlight recording bias found in geyser logs (E180–E181) have a counterpart in another large, recently released observer log — and does it change not just *whether* something is recorded but *what* is recorded (here, aurora colour)?

### Candidate funnel (one line each)
1. **Moonlight changes which aurora colours observers report (Aurorasaurus 2014–2025, released 2026).** KEPT: fresh large citizen-science data, cross-link with archive moonlight-visibility finding, testable with Kp/latitude/photo controls.
2. Moonlight reduces the fraction of Aurorasaurus reports that are positive sightings. KILLED as novelty: moonlight washing out aurora is common observer knowledge (tour/photography guides); measured only as context.
3. Lunar phase in Smithsonian GVP eruption start dates (day-resolution, 1900+). KILLED: weak and era-inconsistent (1900–1949 Z=4.12 p=0.016; 1950+ Z=0.59 p=0.55), no day/night split possible, and lunar/tidal eruption timing is a studied topic.
4. GVP start-date heaping on the 1st and 15th. KILLED: trivial rounding of uncertain dates.
5. GeyserTimes eruption duration vs preceding interval across six geysers. KILLED: classic Old Faithful duration–interval relation; durations sparse (157–4,196 per geyser).
6. NASDAQ Elder-rule chirality vs EGARCH/HAR (H49.1b). KILLED for this cycle: major index, heavily mined; follow-up only worth it if clearly new.
7. Riemann-zero peak-rigidity decay exponent (H48.2c). KILLED: heavily mined object, optional scaling detail.
8. Distant-earthquake triggering of GeyserTimes intervals. KILLED: studied (Denali 2002; Hurwitz & Manga 2014).
9. AMS fireball report surge 2026. KILLED: already analysed (arXiv 2607.05071).
10. Euclid DR1 / NuSTAR serendipitous catalog as fresh data. KILLED on feasibility within the cycle (large archives, collaboration pipelines) — not examined.
11. Hydraulic coupling between Yellowstone geysers in GeyserTimes. Not tested; geyser-watcher literature likely covers known pairs.

### Observations (E1 — computed this cycle)
**GVP (candidate 3/4).** 4,227 eruptions 1900+ with full start dates and no day modifier. Synodic Rayleigh: all Z=2.07 (p=0.126); "Observations: Reported" Z=2.96 (p=0.052); 1900–1949 Z=4.12 (p=0.016, peak phase 0.28); 1950+ Z=0.59 (p=0.55). Start day-of-month: day 1 = 562, day 15 = 661, other days 69–160.

**Aurorasaurus.** Transformed file: 29,870 reports (17,429 positive, 12,441 negative), 2014-10-01 to 2025-08-01. Night reports (sun altitude < −12°): 23,520. Positive fraction by lunar phase octant (night): 0.720, 0.613, 0.698, 0.441, 0.444, 0.554, 0.655, 0.616 (new → full → new). Report counts by octant: 6,841 … 1,409 near full, but the largest nights (2024-05-10, phase 0.09; 2024-10-10, phase 0.27) are superstorms, so counts are storm-confounded.
Positive fraction by Kp bin, moon down vs moon up & illumination ≥50%, excluding the May 10–12 and Oct 10–11 2024 superstorm nights: Kp≤3 0.416 vs 0.343; 3–4 0.637 vs 0.500; 4–5 0.724 vs 0.546; 5–6 0.763 vs 0.545; 6–7 0.799 vs 0.601.

**Colour among positive night reports with a colour entry, 2014+, excluding superstorm nights (n=9,421).** Moonlight proxy M = (illuminated fraction)×sin(moon altitude) if moon above horizon, else 0.
Raw red share by M bin: M≈0 0.429 (N=6,105); 0–0.05 0.421; 0.05–0.15 0.401; 0.15–0.3 0.312; 0.3–0.5 0.302; 0.5–1 0.246 (N=553). Green share 0.808 → 0.888; green-only share 0.276 → 0.421; mean number of colours listed 1.85 → 1.71.
Logistic regression, outcome = red listed; controls Kp (max of current and previous 3-h), |magnetic latitude| and its square, photo attached, sun altitude, year fixed effects; SE clustered by night:
- M: beta −1.349, z −6.14 (p 8e-10); + month FE: −1.278, se 0.227, z −5.63 (p 1.8e-8).
- With magnetic local time (n=9,030): −1.403, z −6.36; + month FE −1.328, z −5.49.
- Photo attached −1.638 (z −5.82); no photo −0.880 (z −3.97).
- 2014–2020 −0.873 (z −3.56); 2021–2023 −0.817 (z −2.15); 2024–2025 −1.925 (z −5.88).
- |mlat|<55 −1.590 (z −5.44); |mlat|≥55 −1.160 (z −5.23). North −1.372 (z −6.19); south n=343 −1.198 (z −1.50).
- Sun < −18° −1.399 (z −6.22); Kp≤4 −1.343 (z −5.37); Kp>4 −1.384 (z −4.71).
- Clustered by observer instead of night: z −8.77. One report per observer per night (n=8,553): −1.289, z −5.44. Controlling number of colours listed: −1.356, z −6.03.
- Other colours vs M: pink −0.061 (z −0.31); green +0.866 (z +3.88); white −0.355 (z −1.78); red-only −1.365 (z −3.19).
**Altitude dependence (illumination slope within moon-altitude bands, month FE):** alt (−90,−30] −0.497 (z −1.53); (−30,−20] −0.096 (z −0.28); (−20,−10] −0.364 (z −1.26); (−10,0] −0.752 (z −2.45); (0,10] −1.337 (z −3.39); (10,30] −1.593 (z −4.93); (30,90] −1.357 (z −3.07).
**Placebo (moon well below horizon, alt < −15°, n=3,784):** red ~ lunar illumination beta −0.377, se 0.215, z −1.76. Moon below horizon at any altitude (n=6,076): z −3.43; restricted to alt < −20°: z −1.18.
**Joint model:** M and illumination together: M −0.592 (z −1.90), illumination −0.688 (z −4.25). Illumination × (moon down) interaction +0.536 (z +1.94) on top of illumination −1.116 (z −6.05).
**Night-level:** per-night red fraction vs illumination, nights with ≥3 reports: moon mostly up Spearman −0.155 (p=0.014, 248 nights); moon mostly down +0.013 (p=0.79, 396 nights).
**Superstorm nights (n=4,699 colour reports):** M beta +2.69 (z +6.4), but M is tiny there (median 0.02, 99th pct 0.24); moon-up coefficient +0.198 (z +7.4) on May nights and −0.277 (z −14.1) on October nights. May 10–12 2024 illumination 11–27%; Oct 10 52%.

### Retrieved information
- Aurorasaurus Web Observations (2014–2025), Zenodo doi 10.5281/zenodo.16783265, released/announced 2026 (blog post July 31, 2026). https://zenodo.org/records/16783265 [E2 dataset]
- MacDonald et al. 2026, "Crowdsourced aurora observations during geomagnetic superstorms: the Aurorasaurus open science database", Frontiers Astron. Space Sci. https://www.frontiersin.org/journals/astronomy-and-space-sciences/articles/10.3389/fspas.2026.1883317 — colours are multi-select (red, green, white, pink); sky_id includes "bright from light pollution or moonlight"; the paper analyses colour vs geomagnetic latitude for the two 2024 superstorms and notes seasonality and camera processing can alter colours, and that "self-reported colors may also be subject to human perception and memory biases." Text search of the page found "moon" only in the sky-condition field description and the negative-report filter; no lunar analysis of colour. [E2]
- GFZ Kp/ap file (cycle138 copy), through 2026-12-26. [E2]
- Novelty searches (web, this cycle): "moonlight effect on perceived aurora color red aurora visibility moon"; "aurora citizen science reported colors moon illumination red green"; "lunar phase aurora colour observations"; "moonlight red aurora color perception naked eye camera citizen science"; "Aurorasaurus colors reported analysis"; "moonlit sky reduces visibility of red auroral emission 630 nm"; "aurora reports color fraction lunar illumination statistical". Results were tour/photography guides on moonlight reducing aurora visibility, colour-explainer pages, and citizen-science colour papers (e.g. Grandin et al. 2024 magenta aurora). No source found that reports a moonlight dependence of reported aurora colour. Not exhaustive. [E3/E4 search coverage]
- Observer comments in the data mention moonlight washing out aurora (e.g. "Strong moonlight washed out what would otherwise have looked like a medium-strength auroral storm"); 237 comments mention the moon. [E1]

### Derivations
- If the driver were lunar phase per se (e.g. tidal or behavioural), the illumination slope should be similar whether the moon is above or below the horizon. Observed slope is near zero to weak when the moon is more than ~15–20° below the horizon and strong when it is up, which favours sky brightness from the moon over phase itself.
- Odds interpretation: beta −1.28 per unit M means a full moon high in the sky (M≈0.8–1) multiplies the odds of listing red by roughly exp(−1.0 to −1.3) ≈ 0.27–0.36 relative to no moonlight, conditional on the controls. This is a model summary, not a separate measurement.

### Inferences
- Reported red aurora is less often listed when the moon is up and bright, in Aurorasaurus positive reports outside the two 2024 superstorms, 2014–2025. The altitude dependence points to moonlight in the sky rather than lunar phase. (moderate confidence that the association is real; mechanism not established)
- Green share rises and green-only reports rise under moonlight, consistent with selective loss of red (and possibly a shift of labels toward green), not with observers simply listing fewer colours (effect persists controlling number of colours).
- Candidate mechanisms, not discriminated: (i) perceptual — moonlit sky background lowers contrast of the red 630.0 nm emission, to which dark-adapted vision is less sensitive; (ii) camera processing/white balance under moonlight; (iii) physical — none expected from the Moon on auroral emission; (iv) residual confounding by local time or observing conditions not captured by controls. The effect is present in both photo and non-photo reports, stronger in photo reports, which does not separate (i) and (ii).

### Hypotheses
- **H50.1 (candidate):** In Aurorasaurus positive reports with colours, 2014–2025 excluding the May and October 2024 superstorm nights, moonlight (moon up, bright, higher altitude) lowers the probability of listing red. Decisive further tests: image-level colour measurement from the attached photos (removes self-report labelling), cloud/light-pollution controls, and replication in an independent aurora-report source.
- **H50.2:** The superstorm nights behave differently (storm-driven red, SAR arcs) — unresolved because moonlight dynamic range there is small and the two storms disagree.

### Speculation (labeled)
- If the cause is perceptual, historical naked-eye aurora colour records (chronicles) might also under-report red near full moon; untested.

### Unknowns
- Whether the effect is in the aurora's appearance, the camera, or the observer's labelling.
- Whether prior literature documents it (search not exhaustive; no dedicated literature search of ADS/Google Scholar full text).
- Behaviour on the 2024 superstorm nights.
- Southern hemisphere (n=343, not significant alone).

### Contradictions & corrections
- Internal tension: the joint model gives illumination a larger z than the moonlight proxy, which could suggest a phase effect; the altitude-stratified slopes and the night-level split favour sky brightness. Not fully resolved.
- No corrections to earlier entries. Consistent with E180–E181 (moonlight changes what observer logs record).

### Working assumptions
- time_start is the observation time; ephem moon altitude at the observer's coordinates is adequate.
- Kp max over current and previous 3-h interval is an adequate geomagnetic control.
- "image = True" marks a photo attached, not necessarily that colour was judged from the photo.
- Night clustering handles within-night dependence.

### Cross-references
- E180, E181 (T47): moonlight visibility selection in GeyserTimes night records — same observer-light theme, different observable (timing vs colour).
- E142–E144 (T39): CNEOS fireball recording vs natural light — related recording-condition theme.
- E179 (T45): GVP repose intervals — same catalog, different question.

### Self-evaluation
1. **Red-report deficit under moonlight (tested: Aurorasaurus 2014–2025, night, positive, colour given, excluding May 10–12 and Oct 10–11 2024):** (b) appropriately supported as an association within that range; (d) possible overlooked alternative: local light pollution / cloud and camera-era changes not directly controlled beyond year FE and photo flag.
2. **Driver is moonlit sky brightness rather than lunar phase:** (b)/(e) — supported by altitude stratification and night-level split, but joint model leaves some ambiguity; moderate.
3. **Novelty (not previously reported):** (e) insufficient — searches found nothing, but coverage is limited.
4. **GVP lunar null/weak:** (b).
- Verdict on cycle: candidate, not established.

**Thread update:** T50 opened — H50.1 candidate; next: photo-level colour check and independent replication.

**Cycle verdict:** Yes, conditionally — a moonlight-dependent deficit of red in reported aurora colours, if it holds and is undocumented.
