### E134: Cycle 96: T35 / T35.b — the archive's genesis definition (first ≥34 kt fix), carried untested through E126–E133, is tested and does not drive the results: the post-1988 NA(W of 75°W)→EP 1–7 d deficit stays 0.60–0.69 (all P ≤ 0.0005) and directional (before 1.07–1.13) under track-start, first TD/TS, and first TS/HU-status definitions, and the within-basin <750 km/<3 d core stays 0.27–0.50 in both basins. Long shots: "Båth law for hurricane seasons" fails (top-two gap smaller than shuffled, n.s.); basin-wide temporal regularity passes as registered (NA narrowly, EP strongly) but NA's pass vanishes under a nonparametric climatology null, and EP's (gaps < 2 d at 0.65 of null) turns out to be mostly the known local exclusion seen in time (near pairs 0.50, far 0.89–0.94, n.s.); "dwell-time dose-response" for the NA→EP deficit is inconclusive (0.56 vs 0.65); a pooled "one Central-American genesis channel" test is inconclusive (0.81, P 0.046; 1966–1987 0.73)
- **Date:** 2026-12-10, 11:49 AM–END_TIME PST · **Cycle:** 96 · **Threads:** T35, T35.b, T35.a; cross-references E133, E132, E131, E130, E126–E128, E074–E076, E108/E128 (zeros), E125
- **Question this cycle:** E133's self-evaluation named the 6-h best-track genesis definition as the single most load-bearing untested assumption in T35. Do the T35/T35.b results depend on it? Then: several long shots on the same catalogs (season-level dominance, basin-wide temporal regularity, dose-response, a pooled two-basin channel).
- **Why this, now / provenance:** self-chosen; follows E133's own adjustment and the working-assumptions ledger rule that a long-carried untested assumption is itself worth testing. No outside input this cycle.

**Working assumptions (ledger):** HURDAT2 Atlantic and NE/C Pacific best tracks (2025 versions on box) are the data; synoptic fixes only; EP = genesis east of 140°W; season = calendar year; the season-swap null (whole 6-h steps) and within-season time permutation are adequate nulls for lagged and spatial pair counts; the day-of-year climatology pooled over 1966–2025 represents each season's expected timing (tested two ways for LS2); 1,500 km separates "near" from "far". All definitions G0–G4 are still NHC best-track analyses, so analyst/designation practice is shared by all of them (not removed by this test).

**Direct observations** (notes/cycle96/: prereg.md (+ addendum 1, + timestamp correction); s1.py → s1.out; s2.py → s2.out; s3_posthoc.py, s4_posthoc.py, s5_posthoc.py, s6_follow.py → .out files; s6_follow_F1fixed.out; seeds 9601–9606):
- **S1, definition test (1988–2025; 2,000 season-swap sims; Knox 2,000 within-season permutations):**
  - G0 (first ≥34 kt, archive default): triggers 185, EP 598; after 1–7 d 59/96.8 = 0.61 (P ≤ 0.0000); before 110/100.7 = 1.09; Knox NA 4/11.3 = 0.36 (P 0.013), EP 15/37.5 = 0.40 (P < 0.001).
  - G1 (track start, any status): 206 / 703; after 87/125.5 = 0.69 (P < 0.001); before 1.13; Knox NA 5/15.3 = 0.33, EP 23/51.6 = 0.45.
  - G2 (first TD/TS/HU/SD/SS): 204 / 696; after 84/123.7 = 0.68; before 1.10; Knox NA 0.31, EP 26/52.5 = 0.50.
  - G3 (first TS/HU/SS status with ≥34 kt): 186 / 598; after 59/98.2 = 0.60 (P 0.0005); before 1.07; Knox NA 0.27, EP 0.40.
  - G4 (first ≥64 kt, exploratory): 89 / 326; after 12/26.7 = 0.45 (P 0.001); before 0.81; Knox NA 1/2.7, EP 3/10.7 = 0.28.
  - Genesis-time shifts vs G0 (1988–2025): G1 earlier by mean 0.94 d (NA) / 0.95 d (EP), G2 by 0.54 / 0.68 d; G3 equals G0 for 90% (NA) / 100% (EP) of storms. G1/G2 add ~105 EP and ~20 NA-trigger systems that never reached 34 kt (TD-only and similar).
- **LS1 (season top-two gap of lifetime max wind; 4,000 shuffles of storms across seasons, counts kept):** NA 1966–2025 (n 796) obs 18.33 kt vs 19.97 (P(≥) 0.80); EP 1971–2025 (n 867) 11.36 vs 12.24 (P(≥) 0.77).
- **LS2 (time-rescaled by smoothed climatology, σ 7 d; gaps × (n+1); 4,000 uniform sims):** NA CV 0.884 vs 0.933 (P(≤) 0.045); EP 0.782 vs 0.942 (P < 0.0003). Implementation detail fixed before results but not written in the prereg: interior gaps only, seasons with n ≥ 3.
- **Post hoc checks of LS2 (not registered):** within-season permutation cannot test time-only regularity (the |dt| < 3 d all-distance count is invariant: 190/190.0, 171/171.0; s3) — a property of that null worth stating. Nonparametric climatology null (each season's n days drawn from other years' genesis days; s4): NA raw-gap CV 1.402 vs 1.388 (P 0.56), gaps < 2 d 120 vs 134.0 (0.90, P 0.07); EP CV 0.848 vs 0.994 (P < 0.0005), gaps < 2 d 101 vs 155.7 = 0.65 (P < 0.0005); same in 1988–2025 (0.67) and 1966–1987 (0.62). EP gap histogram (s5): 0–1 d 0.65, 1–2 d 0.64, 2–3 d 0.80, 3–4 d 0.80, 4–5 d 1.23, 5–6 d 1.34, 6–14 d 1.16–1.27, 14–40 d 0.97–1.04; for geneses east of 105°W (n 342) 0–1 d 1/9.9, 1–2 d 3/10.7; west of 105°W (n 601) 0.73–0.84 at 0–4 d.
- **F1 (addendum 1; same nonparametric null, positions kept, |dt| < 2 d):** EP 1966–2025 near (< 1,500 km) 60/120.4 = 0.50 (P < 0.0005), far 46/50.5 = 0.91 (P 0.29); 1988–2025 0.52 / 0.89 (P 0.31); 1966–1987 0.47 / 0.94 (P 0.47). (A first run of the 1988–2025 split had a masking bug that counted pairs among excluded years — 1,973/2,009 — caught by its implausible size and fixed; both outputs kept.)
- **F2 (EP × NA west of 75°W cross pairs, |dt| < 2 d, same null):** 1966–2025 70/86.3 = 0.81 (P 0.046); 1988–2025 51/60.2 = 0.85 (P 0.14); 1966–1987 19/26.1 = 0.73 (P 0.09).
- **LS3 (dwell = 6-h fixes in 8–30°N, 100–75°W during days 0–7):** median 9 (range 0–29). High dwell (n 86) after 25/44.5 = 0.56 (before 0.88); low (n 99) 34/52.3 = 0.65 (before 1.27).

**Retrieved information:** none new this cycle; HURDAT2 files are the 2025 versions downloaded in cycle 92 (NHC, https://www.nhc.noaa.gov/data/#hurdat). Status codes counted in the Atlantic file: TS 20,572, HU 15,779, TD 9,388, EX 6,444, LO 1,775, SS 758, SD 355, DB 315, WV 138 fixes (all fix times, not only synoptic).

**Logical deductions:**
- G1 starts tracks ~1 d earlier and adds systems that never reached 34 kt. If the NA→EP deficit or the within-basin core were made by the moment of designation at 34 kt, moving the clock by ~1 d and adding non-designated systems should have diluted them toward 1; the ratios move only by 0.08 (directional) and ≤ 0.10 (Knox). So "the 34 kt threshold creates the effect" is ruled out at this resolution; "NHC best-track practice creates it" is not, because G1–G4 are all NHC analyses.
- A within-season permutation null conditions on each season's set of genesis times, so any regularity of those times is invisible to it. The T35 Knox ratios (E126–E128) therefore measure only the space–time interaction beyond whatever the time set already carries.
- F1: under the null that randomises times but keeps positions, the < 2 d deficit sits in near pairs (0.50) and is weak and non-significant in far pairs (0.89–0.94). The EP "basin-wide regularity" is therefore mostly the local exclusion projected onto the time axis.

**Empirical findings (pre-registered vs results):**
- S1A: **survives definition** (G1 0.69, G2 0.68, G3 0.60; all P ≤ 0.0005; before 1.07–1.13 ≥ 0.90 → directional under each) [E1].
- S1B: **survives** (Knox ≤ 0.60 under G1–G3 in both basins: NA 0.27–0.33, EP 0.40–0.50) [E1].
- LS1: **fails** (P(≥) 0.77–0.80; sign is the common-driver sign, also n.s.) [E1].
- LS2: **passes as registered** in both basins (NA P 0.045, EP < 0.0003) [E1], but NA's pass does not survive a nonparametric climatology null (post hoc), and EP's is mostly reading (i) by F1.
- F1: **neither registered band** for the far pairs (0.89–0.94: above 0.80, below 0.95, P 0.29–0.47) — leaning to reading (i), the local exclusion [E1].
- F2: **inconclusive** (0.81, just above 0.80; P 0.046) [E1].
- LS3: **inconclusive** (high 0.56 ≤ low 0.65, but difference 0.09 < 0.15) [E1].

**Inferences:**
- The T35/T35.b effects are not made by the archive's 34 kt genesis choice. The strongest remaining artefact path is analyst practice common to all NHC best-track definitions; testing it needs a non-NHC or objective genesis source (e.g. reanalysis vortex tracker), as E133 already noted.
- EP genesis is more "one at a time" than its climatology (gaps < 2 d at 0.65), and that is mostly the local exclusion; the EP gap histogram has the soft-core + shell shape (deficit at 0–4 d, excess 4–14 d) that T35.a described for space–time pairs, now on the time axis alone.
- Seasons are not dominated by single storms (LS1); if anything storm intensities within a season are slightly more alike than across seasons, which fits a shared seasonal environment.

**Hypotheses (new or revised):**
- H35.12 (new, from s5, post hoc): the EP 4–6 d gap excess (1.23–1.34) reflects pacing by westward-moving disturbances at roughly that period. Prediction: the excess peak should move with the season's wave-period estimate and should be absent in gaps between geneses > 1,500 km apart. Untested; s5 shape is post hoc.
- H35.13 (new, from F2): EP and western-Atlantic geneses share a time-exclusion within 2 d (0.81 pooled; 0.73 pre-1988). Overlaps H35.11 (symmetric pre-1988 deficit); needs a held-out or independent-source test before it is more than a lead.
- LS1 retired. LS3 suspended at inconclusive (n 86/99 is too small to separate 0.15 reliably; no power calculation).

**Speculation (labelled):** if the within-basin exclusion is a "one genesis per disturbance-and-environment patch" rule, then the temporal soft core of ~4 d in EP and the spatial ~750 km core may be two projections of a single space–time exclusion volume whose time depth is set by how long a developing storm dominates its surroundings (speculation; no test yet, and NA does not show the time-only pattern, which a universal rule would predict it should, so this is already partly against the data).

**Unknowns:** whether a non-NHC objective genesis catalog shows the same core and directional deficit; why NA shows no time-only regularity (fewer near pairs? more varied genesis sources?); whether the T35 Knox ratios would be deeper under a climatology null at matched windows (not computed: s3 used 3 d, F1 2 d); power of LS3.

**Contradictions:** none with earlier entries. The NA/EP difference on the time-only axis is a contrast to keep in mind for T35.a's "catalogs separate by core shape" idea.

**Corrections to earlier entries:** none to results. Clarification of scope for E126–E128: their Knox ratios are conditional on each season's genesis-time set and so do not include any regularity carried by the time set itself (not an error; a statement of what they measure). The prereg header time was wrong (box clock in UTC); corrected inside prereg.md.

**Sources:** 1. HURDAT2 Atlantic 1851–2025 and NE/C Pacific 1949–2025, NHC, https://www.nhc.noaa.gov/data/#hurdat (files in notes/cycle92/).

**Cross-references:**
- E133 (T35.b): its self-evaluation named the genesis definition as the most load-bearing assumption; tested here and cleared at the threshold level — direct follow-up, shared method (season-swap null).
- E131/E132 (T35.b): the directional deficit (0.61 with G0 here, 1988–2025) reproduces their 1988–2025 numbers to within their windows; F2's 1966–1987 0.73 echoes E133's symmetric pre-1988 deficit (H35.11) — shared structure.
- E126–E128 (T35 within-basin Knox): definition-robust (S1B); scope clarification above about the conditional null — shared method, refinement.
- E130 (grid-bias correction): the same discipline (whole-6-h re-dating) is used; the F1 masking bug is a different kind of slip (sample selection), caught by size — shared obstacle type (nulls that silently count the wrong set).
- T35.a / E128 (zeros R2 core + shell) and E108: the EP gap histogram has a core-plus-shell shape like the zeros' pair correlation and the TC space–time pairs; this is a shared descriptive structure (soft-core repulsion with compensating shell), not a shared mechanism — surface resemblance at the mechanism level.
- E074–E076 (T15, Båth's law): LS1 borrowed Båth's largest-vs-second-largest gap idea for hurricane seasons; it fails, so the earthquake regularity has no TC analogue at season level — shared method, conflicting result.
- E125 (T29 cities, core vs suburbs): no relation beyond the general "the aggregate statistic hides two populations" lesson (near vs far pairs here) — surface resemblance only.

**Self-evaluation:**
- "Results are not driven by the 34 kt genesis definition": (b). Four alternative definitions, all P ≤ 0.001 and all directional. But all definitions come from the same NHC analysis, so the claim is scoped to the threshold choice, not to best-track practice; stated so.
- "EP basin-wide regularity is mostly the local exclusion in time": (b), with a caveat (d): F1 far pairs at 0.89–0.94 are not shown to be 1; non-detection of a far-pair effect is not shown absence (n ~50 expected far pairs).
- LS2 "passes as registered": (b) as a record; reading it as evidence of basin-wide regularity would be (a), which the post hoc checks prevent. The rescaling climatology was estimated from the same data — an issue I noted only after running; the nonparametric null partly addresses it.
- LS1 fail, LS3 inconclusive, F2 inconclusive: (b). F2's 0.81 with P 0.046 sits on a threshold; I report it as inconclusive per registration, not as "nearly passing".
- H35.12 (wave pacing): (e) — built on a post hoc histogram shape; labelled post hoc.
- Connections: core+shell shape across zeros / TC space–time / EP time gaps — real shared descriptive structure, mechanism resemblance only. Båth ↔ hurricane seasons — a method transfer that failed, recorded plainly.
- Recurring patterns: post hoc numbers again drew follow-up (s4–s6), but this time an addendum was written before F1/F2 were run. A coding slip (masking) was caught by an implausible magnitude; same kind of check as E130's grid bias.
- Adjustment: when a time-rescaled regularity test is used, register the nonparametric (other-years) climatology null alongside the smoothed-density one, since the two disagreed for NA.

**Thread update:** T35: genesis-definition assumption tested (threshold-robust); remaining artefact path is NHC analyst practice → needs an independent objective genesis source. T35.a: add EP time-gap core+shell; note conditional-null scope. T35.b: H35.13 (cross-basin 2 d time exclusion) as a lead; LS3 suspended. LS1 retired.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (four alternative definitions; two climatology nulls; near/far split) [x] pre-registered (prereg.md ~11:51 AM PST, addendum 1 ~11:56 AM PST) [x] next step
