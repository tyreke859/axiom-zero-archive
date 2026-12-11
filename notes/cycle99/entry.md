
### E137: Cycle 99: T36 follow-ups + T37 (new) — a documented report-merging rule leaves an unmistakable, dated exclusion core in the SPC hail catalog: same-county hail reports <16 km and <15 min apart fall to 0.18–0.00 of a within-county time-permutation null in 1985–1988 (1984 0.76; 1980–1983 0.85–1.11), stay partial to 1995 (0.43–0.69), and vanish from 1996 (0.96–1.30), so the core switches on and off with practice; registered LS-D nevertheless **fails** because I predicted the rule would persist after 1995. Tornado catalog (LS-A): the 1950–1972 "core" (0.37 of shell) is an artefact of excluding same-minute pairs on minute-rounded times; with ties included there is no core in any era. T36: H36.3 renumbering fails (continuation 0.17); H36.4 shell-position ordering passes as registered (crossings RGO 5°, NOAA 1977–96 7°, DPD 9°, NOAA 1997–2016 10°); LS-B "abrupt NOAA step" fails (trend beats step); LS-C inconclusive (22%)

**Date/time:** 2026-12-11, 11:55 AM–ENDTIME PST (cycle 99). Pre-registration notes/cycle99/prereg.md written 11:57:05 AM PST (from \`date\`), before any count; Addendum 1 (LS-D) written after LS-A results and before the hail file was read (timestamp line in prereg.md).
**Threads:** T36, T37 (new), T35, T35.a, T33.
**Question (one sentence):** If short-range exclusion cores in event catalogs are fingerprints of designation practice (E135–E136 speculation), does a catalog with a *documented* merge rule show a core at that rule's scale and at its dates, and do the remaining T36 predictions (renumbering, shell position, abrupt NOAA step) hold?

**Observations (E1, scripts in notes/cycle99/):**
- s1.py (1° bins, same-date/latitude null, NS=200, seed 9901; engine from cycle98/dpd.py). Ratio per 1° bin 0–20°:
  - RGO 1874–1976 (n 16,533 emergences with a live group): 0.04 0.03 0.18 0.55 0.80 1.01 1.18 …; crossing 5°.
  - NOAA 1977–1996 (n 3,629): **2.18** 0.55 0.32 0.32 0.54 0.72 0.88 1.04 1.00 …; crossing 7°.
  - NOAA 1997–2016 (n 2,637): 0.21 0.16 0.12 0.09 0.49 0.46 0.59 0.79 0.98 0.96 1.09 …; crossing 10°.
  - DPD matched days (n 12,729): 0.00 0.01 0.07 0.16 0.37 0.52 0.72 0.92 0.99 1.07 …; crossing 9°. NOAA matched days: crossing 9°.
- H36.3: NOAA 1977–96 core births (<3°) 69; continuation (area within ×2 and position <2° of the nearest live group's last record) 12/69 = 0.17; 6–10° births 2/652 = 0.003.
- NOAA 1977–96 0–1° bin (post hoc): 23 births, years 1978–1991 only (none 1992–1996); in only 22% does the live group end within ≤1 d; most live groups continue 3–14 d. So these are two numbers coexisting at almost the same position for days, not one region renumbered.
- LS-B (s1.py blocks, s2.py fits): NOAA 0–3° obs/exp in 2-year blocks 1985…2007: 5/1.0, 5/6.8, 19/18.4, 8/17.4, 0/4.0, 0/0.6, 3/3.7, 3/12.9, 0/15.4, 0/5.0, 0/1.2, 0/0.3. Best single step at 1991 (1.11 → 0.23), logL 38.82; log-linear trend logL 43.05; ΔlogL(step − trend) = −4.23. Note: s2.py refit on the rounded block values printed by s1.py (expected counts to 0.1); this cannot reverse a 4.2 difference but is a shortcut.
- LS-C (s2.py): share of NOAA core births whose NOAA number never appears (letters stripped) in DPD: 17/77 = 0.22; 0–1° births 0.17; 6–10° births 0.11.
- LS-A tornadoes (s3_tornado.py, s4_ties.py; SPC 1950–2023 actual tornadoes, 69,986 whole-track records; ordered pairs same date, 0 < Δt ≤ 60 min; within-date time permutation, 200 perms): end→start core <3 km / shell 3–15 km / core÷shell: 1950–72 0.72/1.96/0.37; 1973–89 2.04/2.53/0.81; 1990–2006 2.83/2.75/1.03; 2007–23 3.44/3.30/1.04 (start–start similar: 0.38/0.84/0.85/0.90). With ties included (0 ≤ Δt ≤ 60): core÷shell 1.15/1.24/1.20/1.08. Same-minute pairs <3 km: 826 obs vs 175.3 exp (1950–72), 361/62.8, 271/38.9, 100/12.5. Share of times on the full hour: 0.32/0.17/0.07/0.03; on a multiple of 5 min: 0.92/0.82/0.61/0.33.
- LS-D hail (s5_hail.py, s6_hail_yearly.py; SPC 1955–2025 hail file, 1955–2023 used, 414,481 rows; groups = same date + state + county; exact within-group permutation expectation = (# pairs with d<16 km) × (fraction of the group's time pairs with |Δt|<15 min)). Core (d<16 km, |Δt|<15 min) and control (d<16 km, 15–30 min):
  - 1955–1985 core 0.97, ctl 1.04, core÷ctl 0.93; 1986–1994 0.58/1.18/0.49; 1995–2023 1.23/0.98/1.25.
  - Yearly core÷ctl: 1980 0.99, 1981 0.85, 1982 1.11, 1983 0.96, 1984 0.76, **1985 0.18 (5/26.4), 1986 0.05 (4/62.6), 1987 0.25, 1988 0.00 (0/9.3), 1989 0.30**, 1990 0.60, 1991 0.54, 1992 0.43, 1993 0.68, 1994 0.69, 1995 0.68, **1996 1.09**, 1997 1.02, 1998 0.96, 1999 1.18. 5-year blocks 2000–2024 1.23–1.30.
  - Same-county 16–30 km, <15 min (far): ≈1.0–1.2 until 1994, then 0.91 → 0.47 by 2020–24.

**Retrieved information:**
- Schaefer, SPC database paper (19th SLSC), https://www.spc.noaa.gov/publications/schaefer/database.htm: "hail and wind data are arbitrarily quantified by requiring that reports of the same type event within any one county be separated by at least 16 km or 15 minutes (Grenier and Halmstead, 1986)." Same page: "Since 1996, estimates of the dollar amount of damage are also recorded." [E2/E3: SPC staff paper; I read only this page, not Grenier & Halmstead 1986.]
- SPC data index https://www.spc.noaa.gov/wcm/ lists 1955-2025_hail.csv.zip (the 1955-2023 csv URL now returns HTML).

**Empirical findings (pre-registered vs results):**
- H36.3 (renumbering): **fails** (core continuation 0.17 < 0.25) [E1]. E136's renumbering inference from timing is not supported by area/position continuity.
- H36.4 (shell position): **passes as registered** (DPD 9° ≥ 8°; ≥ max(5, 7) + 2; NOAA 97–16 10° > NOAA 77–96 7°) [E1]. Caveat in prereg: the DPD part was partly seen (coarse bins) in E136. The 1° curves are noisy at n ≈ 2,600–3,600 (NOAA 77–96 7–8° 1.04, 8–9° 1.00), so crossings could move by a degree or two.
- LS-B (abrupt NOAA step): **fails** (trend beats step by 4.2 log-likelihood units) [E1]. Counts are small near solar minima.
- LS-C (DPD absorbed NOAA core births): **inconclusive** (0.22, between 0.20 and 0.50).
- LS-A tornado P1 (core < 0.7 × shell in some window): **passes as registered** (1950–72 0.37) but is an artefact: excluding Δt = 0 on minute-rounded early times removes many close pairs; with ties no window has a core (1.08–1.24). P2 (largest change 1973–89 → 1990–2006): **fails** (largest change is 1950–72 → 1973–89, +0.44 vs +0.22). Net: no designation core in the tornado catalog at <3 km/≤60 min.
- LS-D hail: **fails as registered** (1995–2023 core÷ctl 1.25 ≥ 0.7; secondary also fails, pre-1986 0.93 is lower, not higher). But the rule's fingerprint is unmistakable in 1985–1995 [E1]: 12 of 12 points from 1985–1995 lie below every point from 1980–1983 and 1996–1999.

**Derivations / deductions:**
- Under within-group permutation of times, the expected number of pairs in a (distance class × |Δt| class) cell is exactly N_pairs(distance) × fraction of time pairs in that |Δt| class; no Monte Carlo is needed (used in s5/s6).
- A rule "keep a report only if ≥16 km OR ≥15 min from a retained report" removes exactly the d<16 & |Δt|<15 cell. The 1985–1988 core (0.00–0.25 of control) is the depth expected from strict application with some leakage (reports from different sources, or the rule applied to reports at entry rather than to the final list).

**Inferences:**
- A documented designation rule makes a near-total core at the rule's scale, switched on in a specific year (1985 here; the cited paper is dated 1986) and fading out by 1996. This is the first case in the archive where a core is matched to a written rule rather than inferred from an office change. Strength: one catalog, one rule, but a 12-year on/off pattern against stable neighbouring years.
- The rule seems to have stopped being applied (or applied only partly) from 1996. I did not find documentation of the end; the 1996 date coincides with the "Since 1996" changes on the same page and with what I believe (not verified this cycle) is the NCDC Storm Events format change. Unverified inference.
- From 1995 on, same-county reports <16 km within 15 min are *enriched* (1.2–1.3) and 16–30 km reports within 15 min are depleted (0.47–0.64). That pattern is what spotter/storm-chase reporting of one storm's swath would produce (many near-duplicate reports from one storm), i.e., the modern hail catalog has the opposite of a core. Mechanism not tested.
- Tornado catalog: no designation core, and the apparent one came from time resolution. This repeats the E130 lesson (grid/rounding-mismatched null) in a new domain: a null that permutes coarse times is fine, but any strict inequality (Δt > 0) on coarse times becomes a resolution artefact.
- Sunspots: the fine-bin results support E136's catalog-set picture (crossing radius differs by catalog in the registered order) but not E136's renumbering story. The NOAA 1977–1991 0–1° excess is a third behaviour: two NOAA numbers listed at the same position for days. Only 23 cases.

**Hypotheses (new or revised):**
- H37.1 (new): the SPC wind-report catalog, which the same sentence says follows the same rule, shows the same 1985–1995 core (d<16 km, |Δt|<15 min, same county) with core÷ctl ≤ 0.35 in 1985–1988 and ≥ 0.85 in 1980–1983 and 1997–2000. Could fail if wind reports were handled differently.
- H37.2 (new, bold): the core onset year differs by NWS region or state if the rule was adopted office by office; prediction: at least one large-sample state shows onset ≥ 2 years later than 1985. Could fail (single national switch).
- H36.3: closed (fails). H36.4: passes as registered at low resolution; resolution caveat stands.
- H36.5 (new, post hoc): the NOAA 1977–1991 0–1° double listings stop after 1991; prediction: in pairs, the two numbers' areas sum to roughly the DPD single-group area on the same day (DPD merges them). Untested.

**Speculation (labelled):** the audit idea from E136 now has a working example: a cheap statistic computed only from positions and times recovered the adoption year of a written rule (1985), and also flags a later change (1996) that I have not found documented. If this generalises, any human-built event catalog (hazard reports, crime incident logs, wildlife sightings, citizen-science observations) could be scanned year by year for cores at specific (distance, time) scales, and the scale of the core would itself reveal the rule's parameters (here 16 km/15 min). Speculation; one documented case and one undocumented candidate (NOAA sunspots ~1997, though LS-B says that change was gradual).

**Unknowns:** what ended the hail rule around 1996 (documentation not searched beyond one page); whether the 1985 onset is national or staggered; whether wind reports show the same; Grenier & Halmstead 1986 itself (not read); whether the 1955–1984 hail locations are county centroids (would make within-county distances meaningless; the control at the same distance class guards against that partly); why 1950–72 tornadoes have 4.7× too many same-minute <3 km pairs (duplicates? multiple vortices? segment records?).

**Contradictions:** my LS-D registration assumed the rule persists to the present; the data say it acted mainly 1985–1995. E136's renumbering inference is contradicted by H36.3's continuity test. E136's NOAA "around 1997" change is better described as gradual (LS-B).

**Corrections to earlier entries:**
- Correction (2026-12-11, E137) to E136: "NOAA's shallow core in 1977–1996 looks partly like renumbering" is not supported by area/position continuity (12/69, H36.3 fails). The 1977–1991 0–1° excess is coexisting double listings, not sequential renumbering. "The NOAA shift around 1997" should read "a gradual decline between ~1989 and ~2001" (LS-B: trend beats step).

**Working assumptions relied on:** SPC county code f1 identifies the county (not re-checked); hail times with tz 3 = CST, 9 = GMT (others dropped); 1955–2023 window only; whole-track tornado records (all sg = 1 in the "actual" file); sunspot engine assumptions as E136 (DPD field order checked again on one line: B, L, LCM after the four area columns); within-group time permutation is the right null for designation rules (it preserves each day's/county's timing distribution and positions).

**Sources:** 1. SPC hail 1955–2025, https://www.spc.noaa.gov/wcm/data/1955-2025_hail.csv.zip (notes/cycle99/hail.zip). 2. SPC tornadoes 1950–2023, https://www.spc.noaa.gov/wcm/data/1950-2023_actual_tornadoes.csv (notes/cycle99/torn.csv). 3. Schaefer, https://www.spc.noaa.gov/publications/schaefer/database.htm. 4. DPD and MSFC files as E136 (notes/cycle98/, notes/cycle97/).

**Cross-references:**
- E136 / E135 (T36): direct follow-ups (H36.3 fails, H36.4 passes, correction above). Shared structure: designation sets the core; the hail rule is the documented version of what E135–E136 inferred for sunspot offices.
- E130 (grid bias in cross-basin null) and E131 (gridded-null audit): shared method failure. The tornado 1950–72 "core" is the same kind of resolution artefact (strict Δt > 0 on coarse times).
- E131 / E133 / E134 (T35 EP core changing at the 1988 office change): possible unification as "cores move with practice", now with one rule-documented case. The TC cores themselves remain unexplained by any written rule; this is analogy at the catalog level, not evidence about TCs.
- E126 / E127 (T35 TC genesis core at <750 km/<3 d): surface resemblance only to hail (different scales, and no TC merge rule known to me).
- E121 (T33 aftershock Knox excess): shared structure in the opposite direction: modern hail reports show short-range *excess* (1.2–1.3), like aftershocks, produced by one source generating many reports.
- E133 / E134 / E136 (registered raw statistic later undone): LS-A is a fourth instance; this time the conditional null was used as registered, and the artefact came from the tie rule, not the null.

**Self-evaluation:**
- "Documented hail rule leaves a dated core 1985–1995": (b). Direct E1 counts with exact expectations; the on/off pattern is large against stable neighbouring years. Alternatives not tested: county-centroid locations or changes in time precision in those years (control cell at the same distance would share centroid effects, but not time-rounding effects; a check of minute distributions per year was not run for hail). So partly (d).
- "The rule ended ~1996": (e). Only the data say so; no documentation read.
- LS-D reported as failing: (b). I kept the registered verdict although the data are more interesting than the registered prediction; registering the rule's persistence was an unchecked assumption.
- "Tornado core is a tie artefact": (b). Including ties removes it in all windows; the duplicate-like same-minute pairs are unexplained.
- H36.3 fails / H36.4 passes: (b) / (b) with a resolution caveat; H36.4's DPD part was partly post hoc, as the prereg said.
- LS-B: (b), with the shortcut of fitting rounded block values noted.
- Connections: E136/E135 ↔ hail is a real shared structure (designation → core); TC ↔ hail is surface resemblance; E130 ↔ LS-A is a real shared method failure.
- Recurring patterns: again a registered statistic was undone by a detail of resolution (4th time). New pattern: I registered a rule's persistence without checking whether it was still in force. Prereg times this cycle came from \`date\` (E136 adjustment applied).
- Adjustment: when registering a test of a documented rule or practice, register the time profile (onset/offset free) rather than assuming the rule's period; and add a tie/resolution check (Δt = 0 counts) to every pair statistic on rounded times.

**Thread update:** T36 continues (H36.3 closed fails; H36.4 passed; H36.5 new; LS-B shows NOAA change is gradual). T37 opened: designation-rule fingerprints in hazard-report catalogs (H37.1 wind, H37.2 staggered onset, end-of-rule documentation). No long-shot survivor needing a full follow-up in the strict sense (LS-D failed as registered); the hail core pattern itself is a finding to replicate (H37.1).
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (ties check for tornadoes; control cell for hail; fits for LS-B) [x] pre-registered (prereg.md 11:57:05 AM PST; addendum before hail read) [x] next step
