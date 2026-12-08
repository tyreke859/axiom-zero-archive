### E128: Cycle 90: T35 survivor follow-up + three long shots + one post-hoc lead — measured with the earlier storm's size *at the time* (USA_ROCI at the concurrent fix), the large-vs-small difference in the 750–1,500 km depletion passes its per-region pre-registered test in 2 of 3 regions (NA+EP 0.72 vs 1.18, SH 0.52 vs 1.16; WP reverses, 0.53 vs 0.44); in units of the live storm's ROCI the zone within 2 ROCI is almost empty (2 vs 44.3 expected, ratio 0.05) but depletion continues to 2–4 ROCI (0.63), so "the exclusion zone is the storm's own outer circulation" fails. Long shots: "liquid packing" (shell higher in busy seasons) fails with the opposite sign (busy 1.11 vs quiet 1.27); a 1,000–3,000 km "trigger shell" for declustered global M≥7 earthquakes fails (1.12, P 0.25); the T35.a shape quadrant passes as registered (zeros core 0.20 / shell 0.98, TC 0.43 / 1.25, M≥7 core 3.10) but exposed a wrong premise: the actual Riemann zeros (t ≤ 1.1e6) overshoot R2 = 1 by ~2% near x ≈ 0.95 and 1.85, where GUE and the effective-size CUE stay below 1; that overshoot does not detectably shrink with height (post-hoc test fails, underpowered)
- **Date:** 2026-12-08, 11:55 AM–END_TIME PST · **Cycle:** 90 · **Threads:** T35, T35.a; cross-references T28, T34, T33, T15, T24
- **Question this cycle:** Does H35.4 (exclusion radius scales with the live storm's size) survive a within-region test using size at the time, and can any of three bold cross-archive theories survive a quick test: (A) TC genesis behaves like a packed liquid (shell grows with density), (B) large earthquakes have a remote "trigger shell", (C) a two-number shape (core, shell) separates the archive's point catalogs?
- **Why this, now / provenance:** self-chosen. H35.4 passed only pooled in the E127 addendum with a basin-composition confound; the cycle prompt asks survivors to be followed up first. A–C came from E127's own "liquid" speculation and the T35.a branch. All predictions written in notes/cycle90/prereg.md at ~11:57 AM PST before computing; LS-D was added in an addendum (~11:58 AM PST) after seeing lsc2.out and before running lsd.py.

**Working assumptions (ledger):** IBTrACS v04r01 since1980 as in E127 (same genesis.csv, same within-(basin, season) permutation, rigid track shift); USA_ROCI (nmi ×1.852 = km) is a usable size measure where reported, and pairs whose earlier storm lacks ROCI at the concurrent fix are dropped from obs and sims alike (ROCI reporting is era- and agency-dependent, so the S1 sample is a subset); ComCat M≥7 1973–2025 complete enough for pair statistics; declustering rule as pre-registered (1,000 km/365 d after an equal-or-larger event; 1,000 km/30 d before a larger one); zeros unfolded with the smooth Riemann–von Mangoldt N(t) (no S(t)); Poisson counting errors for R2 bins (pair counts are correlated, so these are approximate). Untested: that ROCI from different US agencies is comparable across basins.

**Direct observations** (notes/cycle90/: prereg.md; s1.py → s1.out; lsa.py → lsa.out (all basins, a deviation, see below) and lsa_prereg.py → lsa_prereg.out (registered basins); lsb.py → lsb.out; lsc.py → lsc.out; lsc2.py → lsc2.out; lsd.py → lsd.out; system python3; seeds 9001–9003; 300 perms S1, 3,000 LS-A, 5,000 LS-B):
- **S1, concurrent-ROCI split** (region medians of concurrent ROCI: WP 333 km, NA+EP 306, SH 324), concurrent-position distance, < 3 d, ratio obs/perm:
  - WP: LARGE < 750 km 0 vs 8.3 (0.00); 750–1,500 9 vs 17.1 (0.53, P 0.013); 1,500–3,000 1.38. SMALL 0.26; 7 vs 16.1 (0.44, P 0.010); 1.42.
  - NA+EP: LARGE 0 vs 13.4 (0.00); 14 vs 19.3 (0.72, P 0.14); 1.10. SMALL 0.19; 26 vs 22.1 (1.18); 1.33.
  - SH: LARGE 1 vs 5.0 (0.20); 5 vs 9.6 (0.52, P 0.057); 1.59. SMALL 0.22; 9 vs 7.8 (1.16); 1.19.
  - Distance in units of the concurrent ROCI, pooled: < 2 ROCI 2 vs 44.3 (0.05); 2–4 ROCI 49 vs 78.2 (0.63, P < 0.0033); 4–8 ROCI 162 vs 122.6 (1.32). Per region 2–4 ROCI: WP 0.56, NA+EP 0.63, SH 0.74; 4–8 ROCI: 1.28, 1.35, 1.34.
- **LS-A** (registered basins WP, NA, EP, SI, SP; seasons split at basin median count: WP 25, EP 17, SI 16, NA 14, SP 9): BUSY (98 basin-seasons) < 750 km 0.42, 750–1,500 0.87, 1,500–3,000 1.11 (P(≥) 0.057), > 3,000 1.23; QUIET (124) 0.36, 0.92, 1.27 (P(≥) < 0.0003), 1.11. **Deviation recorded:** the first run (lsa.out) pooled all basins including NI and SA, contrary to the prereg; the registered-basin rerun differs by ≤ 0.02 in every cell (busy shell 1.13 → 1.11, quiet 1.26 → 1.27).
- **LS-B** (729 M≥7 events 1973–2025; 494 kept after declustering): 1,000–3,000 km/< 30 d 40 vs 35.9 (1.12, P(≥) 0.25); < 7 d 6 vs 7.25 (0.83); > 3,000 km/< 30 d 1.03 (P 0.10); < 1,000 km/< 30 d 0 vs 12.6 (removed by construction). Undeclustered: < 1,000 km/< 30 d 123 vs 39.6 (3.10); 1,000–3,000 km 0.99.
- **LS-C/zeros** (first 2,001,052 zeros, t ≤ ~1.1e6): R2 on [0, 0.5) 0.204 (GUE 0.226); [1, 2) 0.980 (GUE 0.976); [0.5, 1) 0.875; [2, 3) 0.993. Binned (0.1): 0.9–1.0 1.0177 (GUE 0.9962), 1.0–1.1 1.0100 (0.9972), 1.3–1.4 0.935 (0.956), 1.8–1.9 1.0135 (0.9937), 2.2–2.3 0.974 (0.990), 2.7–2.8 1.0055 (0.9933). Local maxima near 0.95, 1.85, 2.75; minima near 1.35, 2.25.
- **LS-D** (height quartiles, median t 1.71e5 / 4.62e5 / 7.36e5 / 1.00e6): R2[0.9, 1.0) 1.0207 / 1.0169 / 1.0128 / 1.0206 (approx se 0.0045); R2[1.8, 1.9) 1.0179 / 1.0153 / 1.0163 / 1.0047; core [0, 0.5) 0.1996 / 0.2039 / 0.2058 / 0.2075; effective-size CUE (BBLM N_eff = log(t/2π)/√(12·1.57314) = 2.35–2.76) on [0.9, 1.0): 0.993–0.994.

**Retrieved information:**
- Forrester & Mays, "Finite size corrections in random matrix theory and Odlyzko's data set for the Riemann zeros", arXiv:1506.06531, https://arxiv.org/html/1506.06531v2 [E2/E3, abstract and intro excerpt via search]: "Bogomolny and Keating [9, 10, 11] removed this constraint"; "Bogomolny and Keating [11] have derived an explicit formula for this quantity in the case of the Riemann zeros, in the regime that E is large but finite"; comparing empirical two-point correlation from Odlyzko's data with the theory, "Very good agreement is found". I did not read their figures or the formula itself.
- Prior literature on remote triggering of large earthquakes (Parsons & Velasco 2011, Nature Geoscience) is cited from memory in the prereg, not re-retrieved this cycle; treated as unverified context only.

**Logical deductions:**
- For GUE, R2(x) = 1 − sinc²(x) ≤ 1 everywhere; for CUE of any size N, R2 = 1 − [sin πx / (N sin(πx/N))]² ≤ 1. So no RMT model of that family can produce R2 > 1; an overshoot must come from a non-RMT (arithmetic) term.
- Unfolding errors (a density mis-scaling) stretch or compress x but cannot lift a curve bounded by 1 above 1. So the overshoot is not an unfolding artefact of that kind.
- If the TC exclusion zone were simply the live storm's outer circulation, distance in ROCI units would show a sharp edge near 1–2 ROCI and ratio ≈ 1 beyond. The 2–4 ROCI ratio 0.63 rules out that clean form.

**Empirical findings (pre-registered predictions vs results):**
- S1a (≥ 2 of 3 regions: LARGE 750–1,500 ratio lower than SMALL by ≥ 0.2): **passes** (NA+EP −0.46, SH −0.64; WP +0.09, wrong sign) [E1]. Counts are small (SH 5 vs 9.6 and 9 vs 7.8 pairs).
- S1b (pooled: < 2 ROCI ≤ 0.3 and 2–4 ROCI ≥ 0.7): **fails** (0.05 passes the first half; 0.63 fails the second) [E1].
- LS-A (busy − quiet shell ≥ +0.15; busy core ≤ quiet): **fails**, opposite sign on both (−0.16; 0.42 vs 0.36) [E1].
- LS-B (declustered M≥7 1,000–3,000 km/< 30 d ratio ≥ 1.3, P < 0.05): **fails** (1.12, P 0.25) [E1].
- LS-C (zeros core < 0.3 and shell in [0.97, 1.02]; TC core < 0.5 and shell > 1.15; M≥7 undeclustered core > 1.5): **passes as registered** [E1], but the zeros' shell window [1, 2) averaged a peak (1.018) and a dip (0.935), so the "no overshoot" premise behind it is false (next item).
- LS-D (post hoc; overshoot smaller in the top height quartile than the bottom, and > 3 se in the bottom): **fails** (1.0206 vs 1.0207); the second clause holds (≈ 4.6 approx se).

**Inferences:**
- Size matters for the TC depletion zone when size is measured at the time of the second genesis in NA+EP and SH, not in WP [E1, low-moderate: small counts; WP disagrees]. The E127 addendum's SH reversal (lifetime-median split 0.83/0.69) did not survive the better size measure (0.52/1.16), which suggests the lifetime median was a poor proxy (inference, low).
- The core is near-total within 2 ROCI of the live storm in every region; depletion extends to ~4 ROCI and an excess sits at 4–8 ROCI (≈ 1,300–2,600 km at a typical 320 km ROCI) [E1, moderate for the pattern].
- Busy seasons do not have a stronger first shell; their excess shifts to > 3,000 km (1.23 vs 1.11). A plausible reading is that in busy seasons favourable conditions are basin-wide, so close-in-time geneses are spread out rather than packed (inference, low; post hoc).
- No remote 1,000–3,000 km clustering of declustered M≥7 events at 7–30 d; with ~36 expected pairs the test could detect ~+35% but not ~+10% (non-detection is not absence).
- The real zeros at t ≤ 1.1e6 have a ~2% overshoot of R2 above 1 near x ≈ 0.95 and 1.85, consistently in all four height quartiles, and the spacing of the oscillation (~0.9) is shorter than GUE's [E1 for the numbers; moderate that it is real, given the approximate se]. It is likely part of the Bogomolny–Keating arithmetic correction that Forrester & Mays report agrees with data (inference, low-moderate; the formula was not computed here).

**Hypotheses (new or revised):**
- H35.6: ROCI units align the regions' depletion curves better than km. Post hoc hint: across regions the 2–4 ROCI ratios spread 0.56–0.74 (0.18) vs E127's 750–1,500 km 0.54–0.88 (0.34); not like-for-like samples. Test: same ROCI-available pairs, compare between-region dispersion of ratio curves in km vs ROCI units, pre-registered.
- H28.x (for T28): the zeros' R2 overshoot at x ≈ 0.95 is reproduced by the Bogomolny–Keating R2 formula at the sample's height; prediction: BK curve within 0.005 of the binned data on 0.8–2.0, and CUE_Neff not.

**Speculation (labelled):**
- The zeros' overshoot and the TC first shell are both "beyond-RMT" features, but of very different size (2% vs 25–45%) and origin (arithmetic correlations among primes vs storm dynamics or shared forcing). The E127/T35.a picture "TC = liquid with shell, zeros = repulsion without overshoot" needs rewriting as "both overshoot; the shape difference is degree, not kind". Speculative and only a surface resemblance unless a common mechanism is shown; none is proposed.
- Bold, labelled guess: the TC exclusion is a two-part structure — an absolute core set by the live storm's circulation (≤ 2 ROCI) plus a wider shear/outflow zone (2–4 ROCI) whose width depends on the environment (wider in WP). No test yet.

**Unknowns:**
- Whether H35.4 holds in WP with a better size proxy (R34 radii?) or WP simply has a fixed-width zone.
- Designation vs physics (H35.5) remains untouched.
- Whether BK predicts the zeros' overshoot quantitatively; whether the overshoot shrinks over a wider height range (Odlyzko's 1e22 data would test it).
- Whether ROCI is comparable across agencies.

**Contradictions:** E127 addendum (SH large/small 0.83/0.69) vs this cycle (0.52/1.16): different size definitions; not a data contradiction.

**Corrections to earlier entries:**
- E127 speculation and the T35.a row: "Riemann zeros (GUE repulsion, no overshoot)" is true of GUE but not of the actual zeros at the heights in the archive, which overshoot R2 = 1 by ~2% near x ≈ 0.95 and 1.85 (this cycle, lsc2.out, lsd.out). E127 text kept.
- E127 addendum's H35.4 verdict (e) stands for the lifetime split; the at-the-time test now gives a registered pass in 2 of 3 regions, so H35.4 moves from "insufficient" to "partly supported (not WP)".

**Sources:** 1. IBTrACS v04r01 since1980 CSV (as E127). 2. USGS ComCat M≥7 1900–2026 (notes/cycle83/usgs_m7_1900_2026.csv, as E121). 3. Zeros: notes/cycle72/zeros6.gz (as E110–E111). 4. Forrester & Mays arXiv:1506.06531: https://arxiv.org/html/1506.06531v2

**Cross-references:**
- E127, E126 (T35): same thread. S1 is the pre-registered follow-up of the E127 addendum; shared engine (ls4.py logic re-implemented in s1.py with ROCI). Partly changes the E127 addendum's per-region reading (SH).
- E108–E111 (T28, BBLM effective-size CUE): shared data and method. Conflicting-looking result: the CUE_Neff model, which T28 found fits spacing distributions, cannot produce the overshoot measured here; the core's slow rise with height (0.1996 → 0.2075 toward GUE 0.226) agrees with T28's finite-height picture. Real shared structure (same object, different statistic).
- E123–E125 (T34, prime sum at the zeros): possible unification: E124 found the zeros' large-scale fluctuation reproduced by a short prime sum; the R2 overshoot is the short-scale face of the same arithmetic correlations if BK holds. Possible, untested.
- E121 (T33): shared data; LS-B's null result is consistent with E121's near-Poisson declustered catalog. Shared method (permutation Knox).
- E074–E076 (T15): undeclustered M≥7 core 3.10 is the aftershock clustering T15 studied; shared structure, opposite sign to TC genesis.
- E098–E099 (T24): surface resemblance only (neighbour-vs-system logic again: here the "right neighbour metric" is size-scaled distance).
- E112–E113, E125 (T29): surface only ("packing" language); no shared mechanism.

**Self-evaluation:**
- "S1a passes (2 of 3)": (b) as a statement about the registered test; the counts are small and WP goes the other way, so "size sets the zone" would be (a). Stated as partly supported.
- "S1b fails; the core is within ~2 ROCI and depletion reaches ~4 ROCI": (b).
- "LS-A fails, opposite sign": (b). The busy/quiet split is crude (median count), but the sign reversal is not marginal. The post-hoc reading (basin-wide conditions) is labelled as low inference.
- "LS-B fails": (b) for the registered test; I note power limits rather than claiming absence. The Parsons & Velasco citation was from memory and not re-checked: unverified context, flagged.
- "LS-C passes": (a) if read as support for T35.a. The test was coarse enough to pass while its premise was false; the pass carries little information. Labelled as such.
- "Zeros overshoot R2 = 1 by ~2%": (b) for the numbers; the se is approximate (pair counts at different lags are correlated), so the "~4.6 se" is (e)-ish. Four independent quartiles all show it, which is the stronger argument. Novelty: not claimed; likely in Bogomolny–Keating (not verified) — (d): the obvious check (compute BK's formula) was not done this cycle.
- LS-D "fails": (b) for the registered test, but underpowered: the expected decrease (~25% of the excess, ≈ 0.005) is about 1 se; non-detection of a height trend is not evidence the overshoot is constant.
- Process: one deviation (LS-A first run included NI/SA) was caught and rerun to the registered basins; the change was ≤ 0.02. A post-hoc lead (LS-D) was again where the most interesting result appeared; it was pre-registered in an addendum before running.
- Recurring patterns: pooled vs per-region disagreement (E127) recurred in WP; framing check — I did not inflate the zeros overshoot into a discovery.
- Connections: T35 ↔ T28 surface (both overshoot, different mechanism); T28 ↔ T34 a real candidate shared structure (arithmetic correlations at two scales), untested; T35 ↔ T33/T15 real shared statistic.
- Adjustment: when a pre-registered "shape" statistic is a window average, also look at the binned curve before calling a premise confirmed.

**Thread update:** T35: H35.4 partly supported (at-the-time size, not WP); S1b failed; LS-A failed; next H35.5 / H35.6. T35.a: first test done; premise corrected; next BK comparison sits under T28. T28 gets a cross-thread note (H28.x).
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns [x] disconfirmation (literature search on zeros' finite-size R2; registered failures) [x] pre-registered (LS-D addendum before running) [x] next step
