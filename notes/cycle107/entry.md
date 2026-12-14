
### E145 — 2026-12-14 — Cycle 107: T40 survivor follow-up — ComCat's local-time dependence of Mw assignment passes its registered declustered test (GK + 10° cells + 0.1-mag bins: LT|UT P 0.0084) but is fragile: it lives at M≥5.0 (not a detection artefact), is era-localised (2007–13, 2021–23), and shrinks to z −0.2…−0.8 under saturated cell×era×magnitude strata; GCMT "third catalog" turns out not independent (≈60% of ComCat Mw at M5–5.5 are GCMT/HRV Mwc); four long shots fail (detection artefact, station-noise land/ocean, Denver office clock, solar-time modulation of focal-mechanism mix)
- **Date:** 2026-12-14, ~7:50–8:10 AM PST · **Cycle:** 107 · **Threads:** T40 (main), T39, T38, T22, T33, T37
- **Question this cycle:** Does ComCat's local-time dependence of Mw assignment (E144) survive proper Gardner–Knopoff declustering with fine magnitude/region control, and does an independently processed catalog (GCMT) show the same local-time-dependent inclusion?
- **Why this, now:** E144 left T40 with a registered resume step and a drop rule ("drop the thread if proper declustering removes the effect"); it was the only pending survivor-type item. Then bold long shots on mechanism, plus one that reuses the newly downloaded GCMT file for a different question (solar-time modulation of the mechanism mix).
- **Pre-registration:** notes/cycle107/prereg.md, written ~7:51 AM PST before any computation (F1, LS-A–LS-D); Addendum 1 (~7:56 AM PST) registered LS-E after F1–LS-D and post hoc s4–s7 had been seen, but before LS-E was computed. 5 registered tests in the main block → Bonferroni 0.01 reported alongside nominal 0.05.

**Direct observations** (scripts in notes/cycle107/; venv .venv):
- Data: ComCat global catalog files from E138 (notes/cycle100/glob_*.csv, 2000–2025, 181,601 earthquakes, min M 3.38). Gardner–Knopoff (cycle57/phase.py windows) on all events → 75,510 mainshocks. Analysis set as in E144 (net us, 4.5≤M<5.5): 167,056; declustered 66,487 (load.py, s1.py).
- **F1 (s2_models.py → s2_models.out):** logit(Mw) with 0.1-mag categories, 5-yr blocks, 10°×10° cell fixed effects (cells ≥30 events) and UT harmonics (2), adding LT harmonics (4 df):
  - undeclustered: LT|UT LR 31.1, P 2.9e-6; UT|LT LR 7.6, P 0.11; PM−AM +0.0056.
  - **GK-declustered: LT|UT LR 13.7, P 0.0084; UT|LT LR 10.2, P 0.038; PM−AM +0.0083** (Mw share 0.182). 3-h LT bins: 0.179, 0.182, **0.169 (06–09 h)**, 0.182, 0.191, 0.184, 0.186, 0.185.
  - Verdict: **passes as registered** (nominal and, just, Bonferroni 0.01). E144's drop rule is not triggered.
- **LS-A detection artefact (H40.2):** (a) LT count variation, chi²/df by magnitude band: M4.5–4.7 4.24, 4.7–5.0 2.28, 5.0–5.2 1.05, 5.2–5.5 0.39 (night/morning excess at small M, flat at M≥5.0) — (a) holds. (b) declustered M≥5.0: LT|UT LR 10.4, P 0.035, PM−AM +0.022 (Mw share 0.606); M<5.0: P 0.12, PM−AM +0.001. (b) fails (P<0.05). **LS-A fails**: the Mw-share effect sits where detection is complete, not among marginal events.
- **LS-B station-noise land/ocean (H40.3):** near land (land within ±2° grid, global-land-mask) n 42,606: LT|UT LR 8.9, P 0.063, PM−AM +0.003; open ocean n 23,881: LR 5.2, P 0.27, PM−AM +0.016. LR ratio 1.71 < 2. **Fails** (ratio criterion); ocean events have the larger PM−AM difference, the opposite of a nearby-station-noise expectation.
- **LS-C GCMT inclusion (H40.1) (s3_gcmt.py → s3_gcmt.out):** GCMT jan76_dec20.ndk (56,796 events parsed, 1976-01-01 to 2020-12-31). ComCat us 5.0≤M<5.5, 2000–2020 (n 26,140), matched (|Δt|≤60 s, ≤200 km) 0.717. LT|UT LR 8.3, P 0.081; PM 0.724 vs AM 0.710 (sign as registered). Declustered (n 11,948): P 0.17, PM 0.810 vs AM 0.797. **Fails** (P≥0.05), though the 3-h shape (low 03–09 h, high 12–21 h) resembles ComCat's.
- **LS-D Denver office clock:** Denver civil time (with DST) given UT LR 3.8, P 0.43; UT given Denver LR 2.4, P 0.67. **Fails** (weak test: only DST separates the clocks; registered as weak).
- **Post hoc (not registered; s4_posthoc.py, s5_era.py, s6_concentration.py, s7_strata.py):**
  - magType/magSource of us Mw at M5.0–5.5 (2000–2025): mwc/gcmt 5,926; mww/us 5,883; mwc/hrv 4,688; mwb/us 690; mwr/us 216; others small. Mw share given GCMT-matched 0.747 vs unmatched 0.026. **So LS-C was not an independent catalog**: about 10.6k of ≈17.7k Mw values at this magnitude are GCMT/HRV Mwc (a design flaw found after the fact; it means the ComCat effect and the GCMT match pattern are largely one signal).
  - Era localisation (morning 03–09 LT vs rest, Mw share): declustered M4.5–5.5 z −0.79 (2000–06), **−2.15 (2007–13)**, +0.05 (2014–20), −1.83 (2021–25); declustered M5.0–5.5: +0.15, **−2.53**, +0.15, −1.87; undeclustered M5.0–5.5 excluding Japan and Chile boxes: −0.15, **−5.54**, −0.55, −0.93. Per-year (decl M5.0–5.5) largest deficits 2010 −0.076, 2011 −0.085, 2021 −0.098, 2022 −0.082, 2023 −0.079 — years of large sequences; the undeclustered → declustered drop (z −5.5 → −2.5) shows clustering inflates it.
  - Stratified permutation (Mw labels permuted within strata, 300 draws), morning residual in events: window 03–09 h: cell×block×mag −5.6 (null sd 27, z −0.21); cell×block (mag-residualised) −26.5 (z −0.81); cell −52 (z −1.54); cell×year −16.5 (z −0.59); block only −61 (z −1.79). Window 06–09 h (chosen after seeing the 3-h bins, so circular): z −1.48, −1.99, −2.79, −2.30, −2.85. The effect weakens as strata get finer; part of the loss is power (3,280 singleton strata in the finest scheme).
  - Power check for the stratified tests (s9_power.py, s9b_power_scaled.py; 60 synthetic catalogs × 40-permutation nulls each): synthetic labels from shrunken stratum means plus an injected LT pattern. Injecting the raw F1 bin pattern gives median z −2.64 (cell×block×mag), −3.42 (cell×block), −3.95 (cell), −2.93 (cell×year), −3.82 (block); but the raw pattern includes magnitude composition, so I scaled it by 0.52 (so the injected block-only residual matches the observed magnitude-residualised −61 events): median z −1.28, −2.14, −2.55, −1.72, −2.59 (fraction below −1.96: 0.23, 0.57, 0.72, 0.37, 0.82). Observed/expected z ratios: 0.16, 0.38, 0.60, 0.34, 0.69. Observed values fall progressively further below the injected expectation as strata get finer, which fits a partly compositional effect, but each gap is only ≈1 null-sd, and the scaling is approximate (block-only injected −2.59 vs observed −1.79). The finest scheme has low power anyway (23%).
  - Concentration (s6): the 8 most negative cells each contribute −3 to −10 events (largest: Tonga–Kermadec −30..−20°, −180..−170°: −10.4); no single cell dominates.
- **LS-E solar-time modulation of focal-mechanism mix (s8_ls5_mech.py → s8_ls5_mech.out):** GCMT 1976–2020, centroid depth <70 km, Mw≥5.3 (from scalar moment), GK-declustered on GCMT: n 13,369; thrust (T-plunge≥50°) 0.392, normal (P-plunge≥60°) 0.144, strike-slip (N-plunge≥60°) 0.325. Thrust share vs LT (harmonics 1+2, cells + blocks): LR 2.5, **P 0.64**; UT control LR 1.7, P 0.80. 3-h LT thrust shares 0.382–0.404. **Fails.** Rough sensitivity: harmonic amplitudes above ≈1.5 percentage points would likely have been detected (2.5·√(2p(1−p)/n)); smaller ones are not excluded.

**Retrieved information:**
- Rydelek & Sacks 1989, Nature 337:251, abstract: "more of the smallest events should be logged at night than during the day, because the cultural noise sources and winds are diminished at night" — the day/night completeness test. [E2] https://www.nature.com/articles/337251a0
- Iwata 2013, GJI (doi 10.1093/gji/ggt208), summary: "Earthquake detection capability has been shown to be lower in daytime than nighttime owing to human activity"; significant daily variation in "4391 of the 8144 gridpoints" (JMA 2006–2010). [E2] https://doi.org/10.1093/gji/ggt208
- Mignan & Woessner 2012 (CORSSA) describe the day/night method and note that the catalog "must first be declustered". [E3] https://www.corssa.org/export/sites/corssa/.galleries/articles-pdf/Mignan-Woessner-2012-CORSSA-Magnitude-of-completeness.pdf_2063069299.pdf
- GCMT catalog file: https://www.ldeo.columbia.edu/~gcmt/projects/CMT/catalog/jan76_dec20.ndk (downloaded 2026-12-14; ndk format as parsed; E1 for my counts).
- I found no source on local-time dependence of *magnitude-type assignment* (one search; non-detection, not absence).

**Mathematical derivations:**
- Within one 10° cell, LT = UT + const (to ±20 min), so with cell fixed effects the LT|UT test asks whether the UT phase of a diurnal pattern rotates with longitude across cells; it does not compare two independent clocks. (Logical, from LT = UT + lon/15.)

**Logical deductions:**
- Because ≈60% of ComCat Mw at M5.0–5.5 come from GCMT/HRV, a GCMT-inclusion test cannot be an independent replication of the ComCat Mw effect; LS-C's near-agreement in shape is expected, not confirmatory.
- LS-A(b) failing while LS-A(a) holds means detection-driven composition (the known day/night effect) is present in counts but cannot be the main source of the Mw-share effect at M≥5.0.

**Empirical findings:**
- The ComCat declustered LT dependence of Mw assignment passes its registered test (E1, P 0.0084, 4 df, after many tests across E144/E145 — confidence low that it is a stable property).
- The day/night detection signature is visible in ComCat us counts at M4.5–4.7 and gone by M5.0 (E1; consistent with E2 literature; not new).
- No detectable solar-local-time modulation of the thrust share among shallow GCMT mechanisms (E1; amplitude ≲1.5 pp not excluded).

**Inferences:**
- The ComCat LT effect is more likely a composition/era effect (which sequences and regions dominate in which years, interacting with time of day) than a stable processing or geophysical rule: it is era-localised, inflated by clustering, and shrinks under finer strata faster than an injected within-stratum effect of the same size would (by ≈1 null-sd per scheme; s9b). Confidence moderate for "fragile", low for "compositional" and for any specific mechanism.
- Ocean events showing the larger PM−AM difference argues against nearby-station cultural noise (low confidence; the land/ocean split is coarse).

**Hypotheses:**
- H40.4 (new, testable): the residual LT effect comes from GCMT/HRV processing in 2007–2013 (e.g., which events got a GCMT quick/standard solution). Test: among GCMT-matched events only, is the 2007–13 morning deficit in *GCMT inclusion* present at fixed cell×year? And does Mww (us, source 'us') show any LT dependence on its own (2014+ when Mww dominates: 2014–20 z +0.05 suggests not)?
- H40.5 (new): the effect is a residual-aftershock composition effect that GK windows do not remove (big-sequence years). Test: re-run F1 with a stricter declustering (e.g., Reasenberg or GK windows ×2) and with large-sequence years (2010, 2011, 2021–23) held out; prediction under H40.5: P > 0.05.

**Theoretical explanations:**
- Candidate: Mw availability at M5–5.5 depends on sequence context (overlapping aftershocks prevent long-period inversions), and sequence context correlates with local time inside a few big sequences (mainshock times set the LT phase of their Omori decay). Not tested directly.

**Speculation** (flagged): a residual-aftershock LT phase could occur in any catalog where completeness of a "full solution" depends on overlap with neighbouring events — a general way a mainshock's clock time can leak into a catalog's diurnal statistics. Untested.

**Unknowns:**
- Whether the declustered F1 effect survives a stricter declustering (H40.5) → rerun with ×2 windows/Reasenberg.
- Whether GCMT's own inclusion depends on LT at fixed cell×year (H40.4).
- Whether mb itself is LT-biased (daytime noise inflating amplitudes), which would shift which true sizes fall in each reported bin → needs Mw–mb pairs per event (ComCat event pages or a magnitude-product query), not in the CSV.
- LS-E: LT is only a proxy for the solar tidal stress phase (which depends on latitude and fault orientation); a proper tidal-stress calculation could find what this proxy blurs.

**Contradictions:**
- None with earlier entries. LS-B's direction (ocean larger) is opposite to my registered mechanism, not to any source.

**Sources:**
1. Rydelek & Sacks 1989 — https://www.nature.com/articles/337251a0
2. Iwata 2013 — https://doi.org/10.1093/gji/ggt208
3. Mignan & Woessner 2012 CORSSA — URL above
4. GCMT ndk 1976–2020 — https://www.ldeo.columbia.edu/~gcmt/projects/CMT/catalog/jan76_dec20.ndk
5. ComCat files from E138 (notes/cycle100/fetch_comcat.sh)

**Corrections to earlier entries:**
- Correction to E144 (2026-12-14, E145): E144 proposed GCMT moment-tensor availability as a "third catalog" for H40.1 → for ComCat Mw at M5.0–5.5 this is not independent, since ≈60% of those Mw are GCMT/HRV Mwc (s4_posthoc.out). A third catalog for T40 has to be outside the moment-tensor chain (e.g., a regional network's own magnitude-type choice, or a non-seismic remote-sensing catalog).
- Correction/clarification to E144: the crude declustering there (7 d, 2°) gave P 0.017; proper GK with fine controls gives P 0.0084 — the effect was not removed by better declustering, but post hoc stratification shows it is fragile.

**Cross-references:**
- E144 (T40 origin): direct continuation; same data and model family; this entry runs E144's registered resume step.
- E095 (T22 lunar phase & earthquakes): shared method and shared structure — clustering inflates periodic-signal significance; declustering cut the effect (z −5.5 → −2.5 here, similar inflation there). Real shared statistical structure.
- E121/E128/E129 (T33, global large-earthquake rate): shared method (GK declustering of global catalogs).
- E138/E139 (T38, ComCat association rule): shared data (cycle100 files); different question.
- E142–E144 (T39 CNEOS PM excess): the ComCat effect is ~30× smaller and now looks compositional, while CNEOS's survives every split → **surface resemblance only** (both "PM-positive", no shared mechanism shown).
- E137/E138 (T37 dated merge-rule cores switching on/off): era-localisation (2007–13) looks like a dated practice change, but no documented rule exists and the effect is weak → surface resemblance until H40.4 is tested.
- E144 LS4 and E130 (Simpson-type era/composition confound): **real shared structure** — a marginal effect produced by between-stratum composition that shrinks within strata.
- E080 (T17 lunar births) and E095: LS-E reuses the "periodic modulation of event mix" design (shared method); null like them.

**Working assumptions relied on:**
- ComCat us preferred magnitude type reflects processing availability of an Mw (not a deliberate choice independent of availability).
- GK windows (as in cycle57) are adequate declustering; H40.5 questions this.
- LT = UT + lon/15 (mean solar time; equation of time ignored, ≤16 min).
- 10° cells, 5-yr blocks and 0.1-mag bins capture regional, era and size effects; finer strata cost power (3,280 singletons).
- GCMT match window |Δt|≤60 s, ≤200 km is adequate for identity.
- Frohlich-type plunge thresholds define mechanism classes; local solar time is a usable proxy for solar tidal phase (weak, stated).

**Self-evaluation:**
- "F1 passes as registered (P 0.0084)": (b) appropriately supported as a statement about the registered test; calling it a property of the catalog would be (a) — it is one of many tests across E144–E145 and fragile post hoc. Stated so.
- "Not a detection artefact" (LS-A fails): (b); the M≥5.0 subset has flat counts and still carries the effect.
- "LS-B fails / ocean larger": (b) for the fail; the land/ocean classification (±2° land grid) is coarse, so the mechanism inference is (e) evidence insufficient.
- "GCMT not independent": (b) — direct count of magSource. This is a design oversight in E144's resume step that pre-registration did not catch; (d) applied to E144.
- "Effect is compositional/fragile": first written without a power check (that would have been (d)); I then ran it (s9/s9b). Result: observed z falls short of the injected expectation by ≈1 null-sd per scheme, with the shortfall growing under finer strata. "Fragile" is (b); "compositional" is (e) — suggestive, not established; the finest scheme is underpowered (23%).
- 06–09 h window: chosen after seeing bins; its larger z values are flagged as circular and not used for any verdict.
- LS-E null: (b) as a fail; non-detection is bounded (≈1.5 pp), not treated as absence.
- Magnitude vs uncertainty: effect sizes are tiny (≈1 pp of Mw share); I kept "P small" separate from "effect large".
- Recurring-pattern check (faster/stronger conclusions): not observed; the recurring weakness in E144–E145 is instead data-dependence checks done after registration (E144 format, E145 GCMT independence).
- Connections: E095 and E144-LS4/E130 links are real shared structure (clustering inflation; composition confound); CNEOS and T37 links are surface resemblance.
- Adjustment: before registering a "replication in another catalog", check provenance overlap (does catalog B feed values into catalog A?) — a provenance table can precede registration just as the format table did (E144 adjustment).

**Thread update:** T40 continues (status: registered test passed, post hoc fragile; very low prior unchanged). Next (unordered): H40.5 stricter declustering / hold out big-sequence years; H40.4 GCMT inclusion within cell×year; a non-moment-tensor third catalog. No survivor needing full follow-up from LS-A–LS-E (all failed).
**Checklist:** [x] categories [x] sources [x] reproducible (load.py, s1–s9b) [x] unknowns [x] disconfirmation (literature search on diurnal detection; stratified permutation null; held-out control UT) [x] pre-registered (~7:51 AM PST; Addendum 1 ~7:56 AM PST) [x] next step
