### E126: Cycle 88: T30 / H30.6 held-out test + two long shots — the "basin capacity" theory of hurricane counts fails out of sample (NE Pacific hurricanes 1971–2025 D 1.10, P 0.71; Atlantic 1900–1965 D 0.99, P 0.50), but a different structure turns up in the same data: tropical cyclones almost never form within ~750 km and 3 days of each other (Knox test with within-season time permutation, TS genesis: Atlantic 5 pairs vs 13.5 expected, P 0.007; NE Pacific 26 vs 58.6, P < 0.0003); the deficit is gone by 7 days, so it is a short-range exclusion, not heat depletion. Long shot on suburban size caps (H29.6) fails: largest non-core place ∝ MSA^0.68 (95% 0.43–0.94), neither saturating nor proportional
- **Date:** 2026-12-07, 7:48 PM–END_TIME PST (box clock) · **Cycle:** 88 · **Threads:** T30, T29, new T35; cross-references T33, T22, T28, T34
- **Question this cycle:** Is the post-hoc hurricane underdispersion lead H30.6 (E125) real, as a "basin capacity" effect that should show up in a held-out basin, in a held-out era, and as even spacing of hurricane formations within a season? And separately: are suburbs capped in size by saturation (H29.6)?
- **Why this, now / provenance:** self-chosen. E125 left no untested survivor but flagged H30.6 as a lead that needed a pre-registered held-out test; H29.6 was E125's other leftover. Predictions written in notes/cycle88/prereg.md at ~7:53 PM before any computation.

**Working assumptions (ledger):** HURDAT2 Atlantic (Sep 2026 release, archived cycle77) and NE Pacific (hurdat2-nepac-1949-2025-092926.txt) are the reference records; "hurricane" = any 6-hourly fix with status HU, "formation time" = first HU fix, "genesis" = first TS or HU fix; satellite-era completeness for NE Pacific from 1971 assumed; NOAA PSL Niño3.4 Aug–Oct and AMO Jun–Nov means (as in E125) are adequate covariates; Poisson GLM + Pearson dispersion with parametric simulation as in E125; great-circle distance between formation fixes; Census joins as in E125 (core = largest place per metro). Untested: whether best-track analysts' practice of tracking one system at a time in a crowded region affects close pairs (see Unknowns).

**Direct observations** (notes/cycle88/: prereg.md; ls1.py → ls1.out; ls2.py → ls2.out; ls3.py → ls3.out; ls3b.py → ls3b.out; ls4.py → ls4.out; knox.py → knox.out; system python3; seeds 88, 881–884):
- E125 reproduced on the new parser: Atlantic hurricanes 1966–2022 +AMO+Niño D 0.754, P(sim ≤ obs) 0.092; TS-only 0.980 (0.50).
- P1a (ls1.out): NE Pacific hurricanes 1971–2025 (mean 9.31/yr), trend + Niño3.4: D 1.102, P 0.710 (sim 5/50/95% 0.69/0.99/1.34). Trend only 1.172 (0.82); 1966 start 1.146 (0.79).
- P1b: NE Pacific TS-only storms D 0.872, P 0.258.
- P1c (deviation from pre-registration: Niño3.4 file starts 1948, so 1900–1965 uses trend + AMO only): Atlantic hurricanes 1900–1965 D 0.991, P 0.500; TS-only 0.942 (0.40). With Niño, 1948–1965 only (n 18): D 0.616, P 0.132.
- P3 (ls1.out), fraction of successive hurricane-formation gaps under 3 days vs a null drawing each season's formation days from the pooled era distribution (±3 d jitter): Atlantic 1966–2025 0.143 (336 gaps) vs null median 0.193, P(null ≤ obs) 0.003; NE Pacific 0.131 (457) vs 0.190, P < 0.001. Same direction at 1 d and 5 d thresholds (P 0.001–0.022).
- Spatial split (ls3.out, not pre-registered beyond P3, written after P3 at ~7:59 PM): pairs of hurricanes in one season forming < 3 d apart, near (< 1,500 km) vs far: Atlantic near 7 vs null 19.4 (P 0.002 with a year-shifted null), far 44 vs 54 (P 0.09); NE Pacific near 27 vs 57.7 (P < 0.001), far 35 vs 39.6 (P 0.28).
- Time lag (ls3b.out; its printed label "close(<3d)" is a leftover, the columns are the stated lag ranges): near pairs at 3–6 d, 6–10 d, 10–20 d are at null levels in both basins (P 0.21–0.70). NE Pacific far pairs show a deficit at 6–10 d (30 vs 50.6, P 0.001) and 10–20 d (103 vs 124, P 0.03): unexplained; likely the pooled null breaking the season–location link (see Inferences).
- Distance bins (ls4.out, gap < 3 d, year-shifted null), 0–750 / 750–1,500 / 1,500–3,000 / > 3,000 km: Atlantic hurricanes 1/6/22/22 vs 6.5/13/29/25; NE Pacific 7/20/21/14 vs 29.3/28.7/21.6/17.5; Atlantic TS genesis 5/23/53/92 vs 18.9/37.4/78.5/98.2; NE Pacific TS genesis 26/73/58/44 vs 90.7/88.3/65.9/49.7.
- Knox test (knox.out), times permuted only within each season (keeps each season's dates and locations exactly; 4,000 permutations): pairs within 750 km and 3 d — TS genesis Atlantic 5 vs 13.5 (P 0.0065), NE Pacific 26 vs 58.6 (P 0.0000); hurricane formation Atlantic 1 vs 3.8 (P 0.09), NE Pacific 7 vs 17.2 (P 0.0003). Within 1,500 km/3 d: 28 vs 40.3 (0.012), 99 vs 117.6 (0.0035), 7 vs 13.0 (0.027), 27 vs 34.3 (0.035). Within 750 km/7 d: 43 vs 40.7, 160 vs 166.7, 10 vs 12.3, 50 vs 54.9 (P 0.23–0.69). Within 750 km/14 d: slight excesses (P 0.73–0.93).
- LS2 (ls2.out): log(largest non-core place) vs log(MSA pop): MSAs ≥ 1M slope 0.682 ± 0.131 (95% 0.43–0.94, n 55); ≥ 500k 0.687 ± 0.075; ≥ 200k 0.749 ± 0.052. Core slopes 0.80/0.92/0.87. Median largest-non-core/core ratio 0.33 (MSA 0.2–1M), 0.21 (1–3M), 0.23 (> 3M). Dallas's "largest non-core" is Fort Worth (918k), a co-core.

**Retrieved information:**
- Ito et al. 2026, "Limited Influence of Pre-Existing Tropical Cyclones on Subsequent Cyclogenesis in the Western North Pacific", JGR Atmospheres, https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2025JD044793 [E2, abstract and excerpts from search only]: 42 paired simulations 1981–2022 removing a pre-existing TC 120 h before a subsequent TC's genesis; "the number of STC formations was slightly larger (WPTC: 31, NPTC: 33)"; subsequent TCs form typically 10°–30° east of the pre-existing one. This concerns TCs east of an existing TC (Rossby-wave dispersion), a different geometry from my < 750 km pairs.
- Karnauskas et al. 2021, "The Feedback of Cold Wakes on Tropical Cyclones", GRL, https://doi.org/10.1029/2020gl091676 [E2, abstract excerpt]: cold wakes "can cover substantial areas and persist for a month or longer"; in their model "cold wakes reduce the frequency of weak to moderate events but increase the incidence of very intense events"; cites Balaguru et al. 2014 on one TC stunting the next.
- Not found in this cycle's two searches: any observational Knox-type test of TC genesis pairs. Non-detection in two searches is not evidence that none exists.

**Logical deductions:**
- A within-season permutation keeps every season's count, so any deficit of close pairs it finds is balanced by excess pairs at other lags in the same season. Such a deficit therefore says nothing about between-season count dispersion; P1 and P3 test separate things, and the P3/Knox result cannot rescue P1.
- Cold-wake depletion (per Karnauskas et al., lasting weeks) predicts a near-track deficit at lags of 1–4 weeks. The deficit here is confined to < 3–7 d, so the data in hand do not show a weeks-long depletion signal in genesis timing at < 750 km.
- If seasonal migration of genesis regions were the cause, nearby storms would tend to share dates (more close pairs, not fewer). The year-shifted null breaks that link and the Knox permutation keeps it; both give a deficit, so migration does not produce it.

**Empirical findings (pre-registered predictions vs results):**
- P1a (NE Pacific hurricanes underdispersed): **fails** (D 1.10, P 0.71) [E1].
- P1b (NE Pacific TS-only not underdispersed): holds (P 0.26), but moot since P1a failed [E1].
- P1c (Atlantic 1900–1965 hurricanes underdispersed): **fails** (D 0.99, P 0.50; covariate set changed, stated above) [E1].
- So H30.6 does not survive held-out tests: the 1966–2022 Atlantic D 0.75 is best treated as one of several post-hoc subsets in E125 (P 0.09 is about what 1 of ~10 looks gives by chance).
- P3 (fewer close successive formations than a seasonal null, both basins): **passes** (P 0.003 and < 0.001) [E1]. The follow-ups show the deficit is local (< 750–1,500 km) and short (< 3 d, gone by 7 d), which contradicts the depletion mechanism the theory was built on. The prediction passed for a reason other than the theory.
- LS2 (largest non-core slope < 0.5): **fails** (0.68, CI 0.43–0.94); the fixed-fraction alternative (slope 1) is also outside the CI at ≥ 500k (0.54–0.83) [E1].

**Inferences:**
- The robust result is a space–time exclusion between TC geneses: within 750 km and 3 days, about 0.37 (Atlantic) to 0.44 (NE Pacific) of the pairs expected under within-season permutation occur [E1, moderate].
- Candidate explanations, none tested: (i) dynamical — a developing vortex absorbs or shears a neighbouring disturbance (binary interaction / merger); (ii) a single disturbance can only make one TC, and two disturbances close together tend to be analysed as one; (iii) best-track practice; (iv) local environmental suppression lasting only days (subsidence or outflow around a new storm). (iv) is closest to the original "capacity" idea but on a scale of days and hundreds of km, not a season and a basin.
- NE Pacific far-pair deficits at 6–20 d under the pooled null are probably a null artefact (that null breaks the location–date link; the Knox test, which keeps it, shows no deficit at 7–14 d at < 750 km). Far pairs were not run under Knox; unexplained.
- Suburban size: the largest suburb grows with metro size at about the 0.7 power, a bit more slowly than cores (0.8–0.9). Neither a hard cap nor a fixed share. The "cap at 300–400k" in E125 is then mostly because there are few metros big enough, not a saturation [inference, moderate].

**Hypotheses (new):**
- H35.1: TC genesis has a short-range exclusion zone; the deficit radius is ~750–1,500 km and the duration ~3–5 d. Prediction for the full follow-up: the same Knox deficit in the western North Pacific (IBTrACS / JTWC or RSMC Tokyo), with a ratio of 0.3–0.6 at < 750 km/3 d; no deficit at > 3,000 km.
- H35.2 (mechanism discriminator): if absorption/merger drives it, the excess "missing" pairs should show as pre-genesis disturbances that merged (not testable with HURDAT2 alone); if environmental suppression drives it, the deficit should be asymmetric in direction (e.g. stronger downstream/west of an existing storm in the easterlies, opposite to Ito et al.'s eastward wave-dispersion genesis).
- H35.3: within 750 km the deficit at < 3 d is partly balanced by excess pairs at 7–14 d (Knox 14 d excess P 0.73–0.93, not significant): a delay rather than a removal. Test with finer lag bins.

**Speculation (labelled):**
- Across the archive the event catalogs now sort into three second-order types: self-exciting (aftershocks, T15/T33: close pairs in excess), short-range inhibitory but Poisson at large scale (TC genesis, this entry), and repulsive *and* rigid (Riemann zeros, T28/T34: GUE repulsion plus suppressed number variance). A single statistic, the Knox/pair-correlation ratio at short range together with count dispersion at long range, might classify all of them on one plane. Speculation; the TC point is the only new data.

**Unknowns:**
- Whether best-track conventions (naming/tracking of nearby systems) create part of the deficit. Would be settled by repeating with an independent agency (e.g. RSMC Tokyo vs JTWC in the WNP) or with reanalysis-tracked vortices.
- The direction dependence (H35.2) and the exact exclusion radius.
- Why the NE Pacific shows far-pair deficits at 6–20 d under the pooled null.
- For LS2: whether multi-core metros (Dallas–Fort Worth, Minneapolis–St Paul) bias the slope; not checked.

**Contradictions:** E125's post-hoc Atlantic hurricane D 0.75 against held-out D 1.10 (NE Pacific) and 0.99 (Atlantic 1900–1965). Not a contradiction in the data: the held-out tests answer the question the post-hoc subset raised.

**Corrections to earlier entries:**
- E125's "post hoc lead H30.6 (hurricanes D 0.75–0.78)": now tested out of sample and not supported. Original text kept.
- E125's "why non-core places cap at ~300–400k" leftover: reframed; no cap found in the per-MSA maxima (slope 0.68). The phrase "cap" in E125 should be read as "few non-core places that large".

**Sources:** 1. HURDAT2 NE Pacific, NOAA NHC: https://www.nhc.noaa.gov/data/hurdat/hurdat2-nepac-1949-2025-092926.txt 2. HURDAT2 Atlantic (archived cycle77). 3. NOAA PSL AMO, Niño3.4 (archived cycle77, cycle81). 4. Ito et al. 2026 JGR: https://agupubs.onlinelibrary.wiley.com/doi/10.1029/2025JD044793 5. Karnauskas et al. 2021 GRL: https://doi.org/10.1029/2020gl091676 6. Census Vintage 2023 (archived cycle74).

**Cross-references:**
- E114–E116, E125 (T30): same Atlantic data and GLM code. E126 closes H30.6 negatively. The exclusion result does not bear on their trend conclusions (counts unchanged).
- E121 (T33) and E074–E076 (T15): shared method family (point-process second-order statistics); opposite sign: aftershock sequences are clustered in space–time, TC genesis is anti-clustered at short range. Real shared structure in the statistical sense, different mechanism.
- E095 (T22, lunar phase vs quakes) and E080 (T17): shared method only (timing tests against permutation nulls).
- E123–E125 (T28/T34): surface resemblance only, plus the labelled speculation above. Zeros repel and are rigid; TC geneses repel at short range but seasonal counts are Poisson. The contrast is the point.
- E112, E113, E125 (T29): LS2 follows E125's H29.6; same join code. Reframes E125's "cap".
- E069 (T13 burstiness/local cache): shared question type (clustering vs regularity of event times), opposite sign; surface resemblance.

**Self-evaluation:**
- "H30.6 fails out of sample": (b). Two held-out tests, both clearly null; the 1900–1965 covariate change is stated. Non-detection here is a specific failed prediction, not a claim that no underdispersion exists anywhere (model ensembles in Levin et al. might still show it with far more data).
- "TC genesis short-range exclusion (≈0.4 of expected within 750 km/3 d)": (b) for the pattern in these two HURDAT2 basins: four null designs agree, and the Knox permutation is the standard design for this. (d) for any physical reading: the best-track-convention alternative was not tested, and it could make part or all of the deficit an artefact. The entry labels it that way.
- "The deficit contradicts heat depletion": (b) for depletion in genesis timing at < 750 km over 1–4 weeks; (e) for depletion effects on intensity, which were not examined.
- "Suburbs not capped (slope 0.68)": (b) with the multi-core caveat; n 55 is small.
- Multiple comparisons: after P3 passed I ran about 30 further cells (bins, lags, two definitions, two basins). The headline (< 750 km, < 3 d) was one of the first splits and holds at P ≤ 0.0065 in three of four basin/definition pairs; the 6–20 d far-pair deficits are reported as unexplained rather than interpreted.
- Framing: the cycle's prediction (P3) passed for a different reason than its theory, and I recorded the theory as failed. I think that is the right call and not modesty.
- Recurring patterns: post-hoc leads from earlier cycles failing their held-out tests (E122's GMST exponent, now H30.6) is now a pattern of three or so. No adjustment beyond the one already in practice (pre-register held-out tests before believing a post-hoc lead).
- Connections: T30 ↔ T33/T15 is a real shared statistical structure (second-order point-process tests) with opposite sign; T35 ↔ T28 is a surface resemblance plus labelled speculation.

**Thread update:** T30: H30.6 closed (not supported out of sample). T35 opened (TC genesis space–time exclusion; SURVIVOR, needs full follow-up: WNP replication with two agencies, direction dependence, finer lags). T29: H29.6 reframed (no saturation; slope 0.68).
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (literature search; held-out tests) [x] pre-registered (spatial/lag splits added after P3, with time) [x] next step
