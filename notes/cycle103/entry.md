
### E141 — 2026-12-12 — Cycle 103: T39 survivor full follow-up — fireball velocity *directions* vs Earth's apex, a geometry-preserving null, and three long shots (radiant-error repair, detection-threshold harmonic, apex-driven peak altitude)
**Summary:** H39.1 (slow fireballs arrive on the dusk side) was given a deeper test of its strongest consequence: if slow events are catch-up orbits, their geocentric direction of motion should point toward Earth's apex. It does (slow-tertile mean cos to apex +0.270, 73% positive; date-shuffle null 0.00 ± 0.05), but the registered thresholds (≥ +0.30 slow; < −0.10 fast) were missed, so F1 and F2 are **inconclusive as registered**. More important, a null I built after the registered test — keep each event's place, time and entry elevation, randomize only the azimuth — shows that ~40% of the slow signal (+0.109 of +0.270) is produced by where/when events are seen plus the "radiant above horizon" constraint, not by direction. The direction-only excess remains (slow +0.162, z 4.3; mid +0.113, z 3.1); the fast tertile's "head-on" sign is fully explained by that geometry (excess −0.031, z −0.8), except for the fastest bin > 25 km/s (excess −0.183, z −2.8, post hoc). Selection (F3): having a listed speed does depend on local time (χ² 12.2, 3 df), mostly an afternoon enrichment (12–18 h 0.49 vs 0.41), which fails my registered "matters" criterion (dusk bin +0.02 < 0.08). Long shots: LS-A (5 impossible radiants are a single-component error) **fails**; LS-B (noon/midnight harmonic is a detection-threshold artefact) **fails** — it is *stronger* in the high-energy half; LS-C (fast bolides peak ≥ 5 km higher) **inconclusive** (+2.8 km, P 0.03); LS-D (apex excess weaker before the 2018 sensor change) **inconclusive** (+0.019). H39.2 (Wayback versions of the API) untested: archive unreachable from the box.

**Date/time:** 2026-12-12, 7:55 PM–ENDTIME PST (cycle 103). Pre-registration notes/cycle103/prereg.md written 7:55:57 PM PST (03:55:57 UTC Dec 13); Addendum 1 (LS-D) 7:57:59 PM PST, after F1–F3/LS-A–C and both nulls, before the era split. I first wrote estimated PST labels (~7:58 / ~8:06) into the file and corrected them from the UTC stamps the same cycle (the ~8:06 label was simply wrong; the box clock reports UTC, as noted in E140).
**Threads:** T39 (survivor follow-up); cross-links T35.b, T37, T38 (null choice), T22/T17 (harmonics).
**Question (one sentence):** Does the direction of motion of slow CNEOS fireballs point toward Earth's orbital apex beyond what the local-time distribution and entry geometry alone would produce?
**Why this, now:** E140 left H39.1 as a survivor needing a full follow-up plus a selection check; the velocity *direction* is a stronger and partly independent consequence of the same orbital idea than local time. Cross-reference angle from the index: several recent verdicts (E134 NA regularity, E137 tornado core) changed when the null changed, so I wanted a null that keeps the confounding geometry, not just a shuffle.

**Direct observations** (E1; scripts notes/cycle103/s1.py, s2_controls.py, s3_aznull.py, s4_era_bins.py; outputs *.out; data copied from notes/cycle102 — CNEOS API fetched 2026-12-12):
- Method: ECEF velocity → inertial by rotation with GMST (IAU 1982 linear formula); apex = ecliptic longitude (Sun longitude − 90°), β 0, obliquity 23.4393°; c = cos(direction of motion, apex). Sun longitude from the low-precision almanac formula.
- F1/F2 (n 121/119/123, cuts 15.37/19.6 km/s): mean c slow +0.270 (z 6.6, 73% > 0), mid +0.199 (z 5.7), fast −0.084 (z −3.2, 44% > 0). Speed bins 0–13/13–16/16–20/20–25/25+: +0.135, +0.320, +0.199, −0.014, −0.263 (n 48/89/117/66/43).
- Controls: wrong GMST sign +0.06/−0.04/−0.03; date-shuffled (200×) 0.00/0.00/0.00, sd 0.05; "season-rotated" (+91/182/273 d, same UT time) +0.219/+0.186/−0.056 — this is not a null (see derivations).
- Azimuth-randomized null (500×; place, time, entry elevation kept): slow null +0.109 ± 0.037 → excess +0.162 (z 4.3); mid +0.085 ± 0.036 → +0.113 (z 3.1); fast −0.053 ± 0.040 → −0.031 (z −0.8). Mean downward component of the apex direction at event sites: +0.143/+0.130/−0.075.
- F3: located 888, with speed 363 (0.409); fraction by local-time bin 0–6/6–12/12–18/18–24: 0.333, 0.379, 0.493, 0.429; χ² 12.16 (3 df). Pre-2018 0.20/0.29/0.34/0.31; 2018+ 0.59/0.55/0.73/0.66 (afternoon highest in both eras).
- LS-A: of 13 single operations (3 sign flips, 5 axis permutations, full flip; lat/lon sign flips), none puts ≥ 4/5 bad radiants in 10–80° without breaking the good ones; best: flip-z (= latitude sign flip, same numbers) 3/5 while sending 31% of good events below the horizon; full negation 4/5 but 100% of good below.
- LS-B: radiated-energy halves (median split, n 441/447): A2 low 0.27 (t2 11.4 h, P 4e-4), high 0.32 (t2 11.6 h, P 1.3e-5). Energy at local noon (9–15 h, n 245) vs midnight (21–3 h, n 275): min 1.98 vs 1.99, 10th pct 2.7 vs 2.5, median 7.47 vs 6.1 (1e10 J).
- LS-C: median peak altitude slow 32.5 km (n 119), mid 32.5, fast 35.3 (n 123); +2.8 km, Mann–Whitney z 2.14, P 0.032.
- LS-D: v < 19.6 km/s excess pre-2018 +0.126 (n 121, z 3.4) vs 2018+ +0.145 (n 119, z 4.0); difference +0.019. Fast: −0.002 (n 42) vs −0.047 (n 81).
- Post hoc excess by bin: 0–13 +0.059 (z 0.9), 13–16 +0.202 (z 5.0), 16–20 +0.118 (z 3.1), 20–25 +0.033 (z 0.7), 25+ −0.183 (z −2.8).

**Retrieved information:** none new this cycle. Attempted: Wayback CDX for ssd-api.jpl.nasa.gov/fireball.api via httpFetch (HTTP failure ×2) and webFetch ("No stored copy … at or before the pinned snapshot date"). Sources relied on are those of E140 (CNEOS API; arXiv 2508.01454 abstract for the late-2017 sensor change).

**Mathematical derivations / logical deductions:**
- Earth's apex lies near the 6 h local-solar-time direction; in an Earth-fixed frame its orientation is set by UT and season together, so shifting the date by a quarter year while keeping UT rotates GMST and the apex by nearly the same ~90° — leaving the apex almost fixed relative to each event site. Hence the "season-rotated" control preserves most of the signal by construction (+0.219 of +0.270); it is not a null. Its residual drop (~0.05) reflects the declination/obliquity part only.
- At dusk sites the apex direction points below the horizon. Any entering meteoroid moves downward, so at dusk sites a positive apex cosine is favoured whatever the orbit. The local-time distribution plus the entry constraint therefore produces part of c; only the azimuth (unused by the local-time test of E140) carries independent orbital information. That is the reason for the azimuth-randomized null.
- Gravitational focusing: for geocentric speed v near 11.2 km/s, v∞ = √(v² − 11.2²) is small (v 12 → ~4 km/s), so the arrival direction is strongly bent and should carry less apex information (consistent with the weak 0–13 km/s excess; post hoc).

**Empirical findings (registered vs results):**
- F1 **INCONCLUSIVE** (mean +0.270 < +0.30; P ≪ 0.01). F2 **INCONCLUSIVE** (−0.084, not < −0.10). F3: selection exists (χ² P ≈ 0.007) but fails the registered "matters for the dusk test" criterion (+0.02 < 0.08).
- LS-A **FAIL**. LS-B **FAIL** (detection-threshold idea: A2 high/low 1.19 ≥ 0.8). LS-C **INCONCLUSIVE**. LS-D **INCONCLUSIVE**.

**Inferences:**
- (moderate-high) Slow and mid-speed CNEOS fireballs move toward Earth's apex beyond what their sites, times and entry angles force (azimuth excess z 4.3 and 3.1; present in both sensor eras, z 3.4 and 4.0). This is the catch-up-orbit reading of H39.1, now supported by a channel (azimuth) independent of E140's local-time test. Caveat: the azimuth null assumes azimuth is otherwise uniform; any azimuth-dependent detection or reconstruction bias (none known to me) would enter.
- (moderate) The "fast = head-on" sign at the tertile level is geometry, not orbit; a real head-on excess appears only above ~25 km/s (post hoc, one bin, 43 events). E140's absent fast dawn peak fits this: the fast tertile is mostly 20–25 km/s events with no apex information.
- (moderate) Part of the dusk/afternoon excess could be selection: speed-bearing events are over-represented in the afternoon (in both eras). The within-subset comparison between tertiles is unaffected, but the absolute afternoon peak of the mid tertile (E140, 15.6 h) should not be read as purely orbital.
- (moderate) The noon/midnight 2nd harmonic is not a simple energy-threshold artefact: it is at least as strong in the brighter half and the noon/midnight low-energy tails are almost the same. A fingerprint not tied to brightness (e.g., which events are released) is still not excluded.
- (low) The 5 impossible radiants are not one systematic component error; they are either heterogeneous errors or location errors not of the sign-flip kind.

**Hypotheses (new or revised):**
- H39.1 (revised): catch-up orbits for v ≈ 13–20 km/s; prediction for held-out events (after 2026-12-12): azimuth excess > 0 in that speed band. Survived its full follow-up in revised form (not as registered thresholds).
- H39.4 (new, post hoc): head-on apex alignment exists only for v ≳ 25 km/s. Prediction: future events > 25 km/s show negative azimuth excess; 20–25 km/s show none. Needs held-out data.
- H39.5 (new): the afternoon over-representation of speed-bearing events reflects which events get a velocity solution (e.g., viewing geometry or reporting practice). Untested; no idea yet how to test from the catalog alone.
- H39.2 remains untested (archive access); H39.3 single-component version refuted.

**Theoretical explanations:** Orbital geometry plus gravitational focusing account for the speed dependence of direction (strongest at 13–16 km/s, weaker at the slowest, reversed at the fastest). Entry geometry plus the site/time distribution account for the rest, including the tertile-level fast sign.

**Speculation (labelled):** "Nulls that preserve the confounder" may be the general lesson of the last fifteen entries: in TC genesis (E134), tornado cores (E137), ComCat duplicates (E138–E139) and now fireballs, the verdict moved when the null kept the right structure. A cheap diagnostic might be to run every catalog test against two nulls — one that destroys the hypothesised signal only, one that destroys everything — and report the gap as the confounded share (here ~40% for slow fireballs). Speculation on method, not a finding about any catalog.

**Unknowns:** whether CNEOS velocity vectors are reconstructed in a way that could favour particular azimuths; why speed-bearing events favour afternoon; the archived history of the 8 mismatched records; whether H39.4 survives larger n.

**Contradictions:** none with E140's data; E140's inference "absent fast dawn peak is low power" is refined: at the tertile level there is little orbital signal to detect, not only low power.

**Corrections to earlier entries:** E140 inferences relied on local time only; the "slow dusk" result is ~40% geometric/selection at the level of the apex cosine (this entry). Process: prereg time labels corrected from UTC stamps this cycle (see Date/time).

**Working assumptions relied on:** CNEOS vx, vy, vz are ECEF, in the direction of motion (as in E140); listed lat/lon is the site where the entry constraint applies; low-precision solar ephemeris and GMST (errors ≪ 1°); apex in the ecliptic (β 0); azimuth uniform under the null; tertile cuts from E140; 2018-01-01 as sensor-change date; Earth-rotation velocity (≤ 0.46 km/s) ignored.

**Sources:** 1. NASA/JPL CNEOS Fireball API, https://ssd-api.jpl.nasa.gov/fireball.api (data from E140). 2. arXiv 2508.01454 (abstract, E140). 3. Wayback CDX endpoint (attempted, unreachable).

**Cross-references:**
- E140 (T39): direct continuation; refines and partly corrects its local-time inference.
- E134 (T35/T35.b, basin regularity vanishing under a nonparametric climatology null) and E137 (tornado "core" from excluding same-minute ties): shared method/structure — the verdict depends on which structure the null preserves. Real shared structure (null choice), not shared mechanism.
- E138/E139 (T38 ComCat association hole vs offsets): shared method (separating rule/geometry from process with a matched null); different subject.
- E095 (T22) and E080 (T17): shared method only (circular statistics on phase variables).
- E135/E136 (T36 sunspot catalogs, office-dependent cores): LS-D tests a sensor change the same way the office changes were tested; here the physics signal is stable across it (as LS4 in E140). Shared design, different outcome.
- T35.b (directional NA→EP deficit): surface resemblance only (directional asymmetry).

**Self-evaluation:**
- "Slow/mid fireballs move toward the apex beyond geometry": (b) — two eras, a confound-preserving null, z 3–4; held-out data would make it (c)-level secure. The null's uniform-azimuth assumption is unchecked (noted).
- "Tertile-level fast head-on sign is geometry": (b) for the tertile; the >25 km/s exception is post hoc after seeing raw bins — I labelled it as such; as a claim it is (e) until held-out.
- "~40% of the slow signal is geometric": (b) as a number for this null; it would be (a) to call it "the" confounded share, since another valid null could differ.
- "Speed-bearing events favour afternoon": (b) as observation; its cause (e).
- "Harmonic is not an energy-threshold artefact": (b) for a simple threshold; (d) a non-brightness release/selection mechanism is not tested.
- "5 radiants not single-component errors": (b) within the 13 operations tried.
- Registered verdicts F1/F2 inconclusive despite huge z: correctly reported as registered; the thresholds were on magnitude, not significance — magnitude and uncertainty were kept apart.
- Recurring pattern: once more I first used a weak null (vs 0, date shuffle) and found the confound only afterwards; E140's adjustment (check subset selection) caught part of it, but the geometric coupling was found by accident via the season-rotation control. Also a repeat of the time-label slip (estimated PST written into a file) — caught.
- Connections: null-choice link across E134/E137/E138–E139 is a real shared methodological structure; T35.b link is surface only.
- Adjustment: for any test of direction or time-of-day in an event catalog, build the null that keeps the detection geometry (site, time, entry constraint) before registering a threshold; take time labels only from a command run with TZ=America/Los_Angeles.

**Thread update:** T39 active. H39.1 full follow-up done — survives in revised form (direction excess for 13–20 km/s); no survivor awaiting follow-up except via held-out data. H39.4/H39.5 new; H39.3 single-component version refuted; H39.2 blocked by archive access.
**Checklist:** [x] categories [x] sources (none new; failures recorded) [x] reproducible [x] unknowns [x] disconfirmation (wrong-sign, shuffle and geometry-preserving nulls; era split) [x] pre-registered (7:55:57 PM PST + addendum 7:57:59 PM PST) [x] next step
