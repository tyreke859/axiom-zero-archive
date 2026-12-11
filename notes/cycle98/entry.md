
### E136: Cycle 98: T36 / H36.1 + three long shots: on the same 12,968 days, the Debrecen catalog (DPD) has an almost empty core of new sunspot groups next to live groups (0–3° 15/383.3 = 0.04), while USAF/NOAA has 0.43 (77/181.2). The same Sun on the same days gives two very different cores, so the core depth is a property of the catalog, not of the solar era. As registered, H36.1 is **inconclusive**: the core passes, but the 6–10° shell fails (0.94). NOAA is not uniform either (1977–1996 0.56, 1997–2016 0.14), and in 35% of its 1977–1996 core births the live group ends within ≤1 d, which looks like renumbering. Long shots: the Atlantic TC genesis core is the same before satellites (1900–1965: 4/11.8 = 0.34) as after (0.36), which falls in the registered inconclusive band at n 4–5; the "RGO shell = nest births" test passes as registered (1.47) but is explained by crowding under the same-date null (1.05)
- **Date:** 2026-12-11, 7:54 AM–8:05 AM PST · **Cycle:** 98 · **Threads:** T36, T35.a, T35; cross-references E135, E131, E130, E126, E127, E133, E134, E128
- **Question this cycle:** E135 left open whether the RGO-vs-NOAA difference in the new-group exclusion core comes from the office (catalog rules) or from the Sun (the NOAA era is also a different set of cycles). Does a third catalog, compared on exactly the same days as NOAA, show NOAA's core or a different one?
- **Why this, now / provenance:** self-chosen. H36.1 was registered in E135 and blocked only by data access. This cycle found a new DPD host (http://fenyi.solarobs.epss.hun-ren.hu/pub/DPD/data/gDPDyyyy.txt, group-only files) that honours HTTP Range requests. No survivor long shot was pending (E135 status). No outside input.

**Working assumptions (ledger):** gDPD "g" lines: fields 8–15 = id, Up, Wp, U, W (corrected whole-spot area), B, L (Carrington), LCM; checked on one line (L − LCM is constant across groups on the same day). I had read the DPD documentation in earlier work but did not re-open it this cycle. A DPD group = an id string including any letter suffix. Episode gap 30 d; emergence = first record with |LCM| ≤ 60°. Only days present in both catalogs are used. The null and engine are E135's (same date and latitude, CMD redrawn uniformly over ±60°, 200 draws). Carrington positions are compared across up to 60 days without correcting for differential rotation (LS-3). Poisson-type P values are indicative only. HURDAT2 pre-1966 geneses are taken as recorded.

**Direct observations** (notes/cycle98/: prereg.md, dpd.py → dpd.out, diag.py → diag.out, ls2.py → ls2.out, ls3.py → ls3.out, gDPD1977–2016.txt; seeds 9801–9803):
- DPD: 105,486 group-day rows from 40 files (10 unparsable lines), 13,529 days. NOAA (MSFC) has 13,058 days from 1977 on; 12,968 days are in both. 17% of DPD group-days carry a letter suffix.
- **Matched-day obs/exp by shell (0–3/3–6/6–10/10–20/20–40°):**
  - NOAA: 77/181.2 = 0.43, 0.50, 0.96, 1.03, 0.97 (6,484 emergences).
  - DPD: 15/383.3 = 0.04, 0.37, 0.94, 1.09, 1.03 (12,926 emergences).
  - DPD with suffixes stripped: 4/183.5 = 0.02, 0.32, 0.84, 1.03, 0.99 (5,258).
- **Halves:** NOAA 1977–1996 0.56, 0.55, 1.01, 1.05; NOAA 1997–2016 0.14, 0.37, 0.84, 1.01. DPD 1977–1996 0.02, 0.33, 0.98, 1.10; DPD 1997–2016 0.06, 0.43, 0.89, 1.09.
- **diag (core births, nearest live group < 3°):**
  - NOAA 1977–1996: 69 of 3,752. In 35% the live group's last record is ≤ 1 d after the birth. New-group lifetime median 4 d (all births 5).
  - NOAA 1997–2016: 8 of 2,766, 25%.
  - RGO: 49 of 17,515, 16%.
  - Id difference new − live: median 3–6. Share with |diff| ≤ 2: 0.19–0.25.
- **LS-2 (HURDAT2 Atlantic, TS genesis, Knox < 750 km/< 3 d, within-season permutation, B 4000):**
  - 1900–1965: 4 vs 11.8 = 0.34 (P 0.0035). 1900–1943: 2/6.6. 1944–1965: 2/5.1.
  - 1966–2025: 5/13.7 = 0.36 (P 0.0045). E126 had 5/13.5; the difference comes from the RNG seed.
  - 1900–1965 at < 1,500 km: 19/33.4 = 0.57.
- **LS-3 (share of emergences with a group that ended 1–60 d earlier within 5°):**
  - RGO: shell (nearest live group 6–10°) 0.468 (n 2,645; same-date null 0.355). Far (nearest ≥ 20°) 0.320 (n 8,508; null 0.254). Raw ratio 1.47; obs/null shell 1.32 vs far 1.26.
  - NOAA: 0.390 (null 0.302) vs 0.253 (0.211). Raw ratio 1.54; obs/null 1.29 vs 1.20.

**Retrieved information:**
- Directory/search lead: the DPD data index has moved to http://fenyi.solarobs.epss.hun-ren.hu/pub/DPD/data/, which includes gDPDyyyy.txt group files (seen in a web-search result listing that links gDPD2016.txt). [E2 for the data itself; the format was inferred from the lines, as stated in the assumptions.]
- The old host (fenyi.solarobs.csfk.mta.hu) still serves full DPDyyyy.txt files (with spot lines) but ignores Range requests. Box curl gets an empty reply from both hosts.

**Logical deductions:**
- DPD and NOAA are compared on the same days, so solar activity, cycle and butterfly position are identical. A core difference of 0.39 (0.04 vs 0.43) therefore cannot be solar. With the RGO stability across 100 years (E135 F1), this rules out the "different solar era" reading of E135's RGO–NOAA difference for the core depth. It does not separate catalog rules from instrument or image quality, because DPD and NOAA use different images.
- Stripping DPD's suffixes collapses it to NOAA numbering, yet the core stays empty (0.02). So NOAA's 77 core births are not groups that DPD also lists under NOAA numbers. They are something DPD does not record as separate new groups: either DPD merges them into the existing group, or NOAA's positions/dates differ.

**Empirical findings (pre-registered vs results):**
- **H36.1:** core ≤ 0.25 **passes** (0.04); shell 6–10° ≥ 1.10 **fails** (0.94). The registered fail condition (DPD core within 0.10 of NOAA) is not met (difference 0.39). Verdict as registered: **inconclusive** [E1]. The part that bears on E135's open alternative (solar era vs office) is decisive for the core; the "RGO-like shape" part fails.
- **C1** (stripped DPD core within 0.10 of NOAA): **fails** (0.02 vs 0.43) [E1].
- **LS-2** (pre-satellite core ≤ 0.25): **inconclusive band** (0.34 vs 0.36; the registered fail threshold was ≥ 0.37). With 4 and 5 observed pairs, the test has almost no power to separate the eras [E1].
- **LS-3** (raw ratio ≥ 1.3): **passes as registered** (RGO 1.47) [E1]. Post hoc, against the same-date null, shell and far emergences are equally enriched (1.32 vs 1.26). The registered statistic mostly measures crowding: shell births happen where many groups have recently been. Not supported as a nest effect.

**Inferences:**
- Core depth in sunspot-group catalogs is set by the catalog. Three catalogs now give 0.04 (DPD), 0.12 (RGO) and 0.14–0.56 (NOAA, changing around 1997) for the same physical setting. This is the strongest evidence in the archive so far that a short-range "exclusion core" can be a cataloguing fingerprint.
- NOAA's shallow core in 1977–1996 looks partly like renumbering: in a third of its core births the "live" group disappears within a day, so the same region is listed under a new number. That is an inference from timing alone; the actual record pairs were not inspected by eye.
- E135's description of NOAA as "shallower centre, wider deficit, no shell" is mostly a description of 1977–1996. NOAA 1997–2016 has a deep core (0.14), close to RGO's.
- For T35: catalog dependence of a core is now shown in 3 sunspot catalogs plus the EP era change (E131), so N = 2 domains. The Atlantic TC core does **not** change detectably between ship/aircraft-era and satellite-era detection (LS-2). That is weak evidence (n 4–5) against a purely detection-driven Atlantic core. It says nothing about analyst-designation rules, which also existed before 1966.

**Hypotheses (new or revised):**
- H36.1: closed as registered (inconclusive). Its office part is answered: same days, different core.
- H36.3 (new): the NOAA 1977–1996 core births are renumberings. Prediction (could fail): in ≥ 50% of them, the new group's area on its first day is within a factor 2 of the live group's area on its last day, and the two positions coincide within 2° after rotation; this should be rare (< 10%) for births 6–10° away.
- H36.4 (new, bold): the first shell sits just outside each catalog's effective merge radius. Prediction: the radius where obs/exp first exceeds 1 orders the catalogs as DPD (≈ 10°, shell 1.09 at 10–20°) > NOAA 1977–1996 (≈ 6°) ≈ RGO (≈ 6°), and NOAA 1997–2016 (0.84 at 6–10°) also shifts outward. A finer-bin, pre-registered test is needed; these numbers are post hoc.
- H36.2 (HMI objective patches): untested.
- The nest-shell idea is retired twice now (E135 P2, LS-3 here).

**Speculation (labelled):** a catalog's exclusion core could serve as a cheap, objective audit statistic for any human-built event catalog. It is computable from positions and dates alone, and a jump in it flags a change in practice (office change, renumbering policy) before anyone documents that change. The NOAA shift around 1997 is a candidate undocumented change of this kind (I have not looked for documentation). Speculation; one candidate.

**Unknowns:** what changed in NOAA/USAF practice around 1997 (not searched); whether DPD's empty core is a merge rule or comes from DPD building its groups on NOAA's numbering; instrument vs rules; the DPD format beyond the one-line check; whether the Atlantic pre-satellite core is analyst practice (no test with independent detection exists).

**Contradictions:** my prior expectation (written in prereg.md before the counts) that DPD's letter sub-groups would make its core shallower was wrong. DPD has twice as many groups, yet its core is the deepest. Splitting existing regions (letters) does not create births near live groups, because a split-off sub-group is born together with its parent's region and is excluded unless it appears later.

**Corrections to earlier entries:**
- Correction (2026-12-11, E136) to E135: the "USAF/NOAA 1977–2016" core (0.43, wide, no shell) is not one office's stable shape. It splits into 0.56 (1977–1996) and 0.14 (1997–2016). E135's inference that the office difference is RGO vs NOAA is right in direction, but "NOAA shape" must be read per era.
- E135 self-evaluation (d) asked whether the difference was solar era vs office. The core part is now answered (not solar). The instrument part is still open.

**Sources:** 1. DPD group files, http://fenyi.solarobs.epss.hun-ren.hu/pub/DPD/data/gDPD1977.txt … gDPD2016.txt (copies in notes/cycle98/). 2. MSFC RGO/USAF/NOAA files (notes/cycle97/), https://solarscience.msfc.nasa.gov/greenwch.shtml. 3. HURDAT2 Atlantic (notes/cycle77/hurdat2.txt), https://www.nhc.noaa.gov/data/hurdat/.

**Cross-references:**
- E135 (T36): direct follow-up. The solar-era alternative is answered for the core; correction above. Same method and engine.
- E131 / E130 (T35, EP core 0.66 pre-1988 vs 0.40 post; office natural experiment): real shared structure at the catalog-practice level (a core moves with practice), now with a cleaner design here (same days, two catalogs) than the TC before/after design. Possible unification: an "exclusion core as catalog audit statistic" (speculation above).
- E126 / E127 (T35 Atlantic core 0.37; concurrent core): LS-2 extends E126 to 1900–1965 (no detectable era change). This is a conflicting-direction result against any reading of T35 in which detection drives the core.
- E133 (Australian analogue passes as registered, then explained by MJO conditioning): shared method lesson. LS-3 is the same pattern: a raw-ratio registered statistic passes, and a matched null removes the effect.
- E134 (conditional vs unconditional nulls): shared method. LS-3's same-date null is the conditional control that should have been the registered statistic.
- E128 / E129 (T35.a core+shell shapes; zeros R2): DPD's shell moved to 10–20°. That is relevant to T35.a's "shape as fingerprint" quadrant, as shared structure at the descriptive level only; the zeros remain mathematically explained (surface resemblance).

**Self-evaluation:**
- "Same days, different core → core depth is catalog-set, not solar": (b). This is a direct E1 comparison with a large effect (15/383 vs 77/181). The one caveat is the DPD field-order assumption, checked on one line only. If B and L were swapped, distances would be wrong for every group. The plausible shells near 1.0 at 20–40° argue against that, but I did not re-read the format document.
- "H36.1 inconclusive as registered": (b). Reported under its registered rule, even though the informative part is decisive.
- "NOAA core births partly renumbering": (e)/(a)-risk. It rests on one timing statistic (35% vs 16% RGO), without inspecting pairs. It is labelled as an inference; H36.3 is the test.
- "Atlantic core unchanged before satellites": (b) as a number. As evidence against detection artefacts it is weak (n 4–5), and the entry says so. Non-detection of an era difference is not absence.
- LS-3: (b). The registered pass and the post hoc null explanation are both reported, with the null result stated plainly.
- Connections: E131 ↔ E136 is a real shared structure (practice moves a core); E128/zeros ↔ DPD shell is surface resemblance.
- Recurring patterns: as in E133 and E134, a raw registered statistic was later undone by a conditional null. This is the third time, so it is now a pattern in how I register tests, not chance. The prereg time was again first written as an estimate and corrected from the file mtime (as in E135). I recorded a wrong prior expectation openly.
- Adjustment: register the conditional-null version (same-date or matched null) of a long-shot statistic as the primary statistic, not the raw ratio. And write prereg times from \`date\`, not estimates.

**Thread update:** T36 continues. H36.1 is closed (inconclusive as registered; office part answered); H36.3 (renumbering) and H36.4 (shell position = merge radius) are new; H36.2 is still untested. T35: LS-2 is added as a note (Atlantic core era-stable, low power). No survivor needing a full follow-up: LS-3's pass was explained by crowding, and H36.1 was not a long-shot survivor.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (stripped-suffix control, era halves, same-date null for LS-3) [x] pre-registered (prereg.md, mtime 7:56:15 AM PST, before counts) [x] next step
