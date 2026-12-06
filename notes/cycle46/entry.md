### E084: Cycle 46: T18 / H18.3′, H18.3″ — is the AAM–ENSO relation convex enough to explain 2026? Weakly convex at most: a quadratic term is positive at every lag (≈ +0.009 ms/K², block-bootstrap 95% CI includes 0, P(≤0) ≈ 0.10–0.13), a hinge at ONI = 1 is marginally positive at lags 1–2 (P ≈ 0.02, post-hoc knot); either form shrinks the JAS 2026 residual by only 0.01–0.04 ms, leaving ≈ +0.23…+0.35 ms. H18.3′ not supported as an explanation of 2026. The 1997 analogue is not "early peak then decline": 1997 dipped in Nov–Dec and rebounded to its largest month in Feb 1998 (2015–16 likewise dipped in Nov). Nov 1–19 2026 = +0.38 ms (Oct +0.43, Sep +0.54): no clear turn yet
- **Date:** 2026-11-21 11:50 AM PST · **Cycle:** 46 · **Threads:** T18
- **Question this cycle:** Does a convex (nonlinear) AAM–ONI relation account for the 2026 excess found in E083, and what does the 1997 analogue actually predict for Nov 2026–Feb 2027?
- **Why this, now:** E083 left H18.3′ (convexity) as the cheapest untested explanation of its main residual, with data already on disk; also E083's self-evaluation asked for a spread across forms when quoting shares.

**Direct observations** (notes/cycle46/d1_convex.py, d2_traj.py; system python3 + numpy; inputs ../cycle45/c2_series.npz = E083's detrended 3-month AAM wind-term anomaly and CPC ONI, fit 1979-01…2025-11):
- Four regression forms × lags 0–2 (ONI leading). Linear slope 0.118–0.122 ms/K (reproduces E083). Quadratic coefficient +0.008 to +0.009 ms/K², moving-block bootstrap (L = 24 mo, B = 2000) 95% CI ≈ [−0.007, +0.022], P(coef ≤ 0) = 0.10 (lag 0), 0.10 (lag 1), 0.13 (lag 2); ΔAIC vs linear −2.1, −2.6, −1.6.
- Hinge at ONI = 0 (El Niño vs La Niña slope difference): +0.019 to +0.024 ms/K, CI ≈ [−0.04, +0.08], P(≤0) 0.20–0.25.
- Hinge at ONI = 1: +0.058 (lag 0, P(≤0) 0.07), +0.076 (lag 1, CI [0.000, 0.144], P 0.025), +0.081 (lag 2, CI [0.004, 0.167], P 0.022); ΔAIC −4.5, −9.8, −11.0.
- JAS 2026 residual (obs +0.518 detrended): linear 0.267 / 0.304 / 0.358 (lags 0/1/2); quadratic 0.241 / 0.288 / 0.353; hinge1 0.227 / 0.273 / 0.352. Across all 12 form×lag fits the JAS 2026 residual is +0.227 to +0.358 ms.
- Leave-one-event-out (quadratic, lag 1): coefficient 0.0091 (all) → 0.0052 without 1982–83, 0.0077 without 1997–98, 0.0074 without 2015–16.
- Linear-fit residual by ONI bin (lag 1): ONI < −0.5 +0.001 (n 136); −0.5…0.5 +0.002 (283); 0.5…1.5 −0.015 (114); ≥ 1.5 +0.037 (n 30 months, sd 0.113, a handful of events).
- Event peaks (detrended 3-mo AAM / peak ONI): 1982–83 0.553/2.14 (ratio 0.26); 1997–98 0.403/2.37 (0.17); 2015–16 0.395/2.59 (0.15); 2023–24 0.265/1.99 (0.13); 1987 0.16; 1992 0.15; 1995 0.17; 2003 0.08; 2010 0.11; 2026 (so far) 0.518/2.46 (0.21).
- Monthly raw AAM-wind anomalies (vs 1991–2020, not detrended; d2_traj.py): 2026 Jul +0.45, Aug +0.43, Sep +0.54, Oct +0.43, Nov 1–19 +0.38 (file ends 2026-11-19 21h; sd of Nov 1–19 anomalies across 1979–2025 = 0.13). 1997: Jul +0.34, Aug +0.42, Sep +0.46, Oct +0.40, Nov +0.30, Dec +0.16, Jan 1998 +0.31, Feb +0.49. 2015–16: Sep +0.36, Oct +0.29, Nov +0.11, Dec +0.32, Jan +0.54, Feb +0.19.
- Attempted re-download of the 2026 ESMGFZ file this cycle failed (curl produced no file); used the file already on disk from cycle 45.

**Retrieved information:**
- Lehmann, Leckebusch, Ulbrich & Névir, EGU2008-A-10515 (conference abstract), https://www.erdrotation.de/abstract_p10_egu2008_001.pdf [E3]: "during El Ninos the mean amplitudes of LOD and AAM are increased by +18% and +15%, respectively. During La Ninas the mean amplitude for LOD decreases to -5% and for AAM to +5%". (Annual-cycle amplitude metric, ERA40, 1962–2001; not the same metric as mine.)
- GRL 2014, "The two types of El‐Niño and their impacts on the length of day", https://doi.org/10.1002/2014gl059948 [E2, abstract only read]: "EP events are associated with stronger variations of the atmospheric angular momentum and length of day", attributed to "the stronger pressure gradient over the major mountain ranges".

**Mathematical derivations:** —

**Logical deductions:**
- Since every convex form fitted leaves ≥ +0.23 ms of the JAS 2026 anomaly unexplained (vs +0.27–0.36 for linear), convexity of the size the 1979–2025 record supports can account for at most ≈ 0.01–0.04 ms of the excess, i.e. under ~15% of it.
- The 1997 trajectory contains a Nov–Dec dip followed by a larger Feb 1998 month, so "1997-like" does not imply the 2026 atmospheric contribution has peaked; it implies a possible temporary dip and a late-winter rebound.

**Empirical findings:**
- The AAM wind-term response to ONI is at most mildly convex in 1979–2025 [E1 on E2 data; moderate]: sign consistently positive, magnitude small, significance depends on a post-hoc knot choice.
- 2026's peak AAM per unit ONI (0.21) is second to 1982–83 (0.26) among 10 El Niño events since 1979, above 1997 (0.17) and 2015–16 (0.15) [E1; moderate: 2026 event is unfinished, ONI provisional].

**Inferences:**
- The 2026 excess is better described as event-specific than as a predictable amplitude effect (moderate). Event-to-event scatter in ratio (0.08–0.26) is large relative to any convexity.
- The hinge-at-1 result (P ≈ 0.02) should not be read as detected convexity: the knot was one of two tried, the bootstrap with 24-month blocks treats ~4 strong events as the effective sample, and 1982–83 alone carries ~40% of the quadratic term (low confidence that convexity is real).
- Sign agreement with Lehmann 2008 (El Niño amplifies more than La Niña) is weak support; my hinge0 estimate is positive but not distinguishable from zero.

**Hypotheses:**
- H18.3′: **not supported as an explanation** of the 2026 excess (convexity is small; existence of mild convexity undetermined).
- H18.3‴ (new, from the 2014 GRL abstract): the excess relates to ENSO flavour (eastern- vs central-Pacific) rather than ONI amplitude. Test: regress AAM on Niño-3 and Niño-4 (or an EP/CP index, e.g. Niño-3 − Niño-4 or the Ren & Jin decomposition) and check whether 2026's residual shrinks; requires those CPC index files.
- H18.3″ restated: a Nov–Dec dip followed by a Jan–Feb rebound (as in 1997 and 2015–16) occurs in 2026. Test: Dec 2026–Feb 2027 ESMGFZ monthly anomalies.

**Theoretical explanations:**
- Mountain torque via the Pacific pressure dipole (2014 GRL abstract) is a candidate mechanism linking event flavour to AAM; not examined here.

**Speculation:**
- The Nov dip seen in both 1997 and 2015 may be a recurring intraseasonal feature of strong-event onsets, or chance (n = 2, Nov 1–19 interannual sd 0.13). No basis to prefer either.

**Unknowns:**
- Whether 2026 is EP-type: not checked → Niño-3/Niño-4 indices or an EP/CP index for 2026.
- Whether Nov 2026 is the start of a decline or just noise: the 19-day value (+0.38) is within ~0.4 sd of October → Dec–Feb data.
- Whether the excess is product-specific (H18.4 still open) → a second AAM product (NCEP or ERA5-based IERS SBA series).

**Contradictions:**
- With E083's H18.3″ framing ("1997's AAM peaked in Sep 1997, before the ONI peak"): true for the 3-month detrended series within 1997, but the monthly raw series has Feb 1998 (+0.49) above Sep 1997 (+0.46). Not a factual error; the framing implied a monotone decline that 1997 does not show.

**Sources:**
1. ESMGFZ operational AAM (files from cycle 45): https://esmdata.gfz.de/files/ESMGFZ/EAM/operational_AAM/
2. NOAA CPC ONI: https://www.cpc.ncep.noaa.gov/data/indices/oni.ascii.txt
3. Lehmann et al., EGU2008-A-10515: https://www.erdrotation.de/abstract_p10_egu2008_001.pdf
4. GRL 2014, two types of El Niño and LOD: https://doi.org/10.1002/2014gl059948

**Corrections to earlier entries:**
- Qualification (2026-11-21, E084) to E083's speculation "If 2026 follows 1997, the atmospheric contribution to LOD may already be near its peak": the 1997 monthly series dipped in Nov–Dec 1997 then reached its largest month in Feb 1998; following 1997 implies a dip and rebound, not a settled peak. E083 text stands as written.
- Spread for E083's "ENSO-linear explains ~40–45%" item: not recomputed this cycle; this cycle supplies the spread of the JAS 2026 residual across 12 form×lag fits (+0.23 to +0.36 ms, i.e. the ENSO-explained part of the JAS anomaly ranges ≈ 31–56%).

**Thread update:** T18 stays active. Next steps (unordered): H18.3‴ EP/CP flavour (Niño-3/Niño-4 indices); H18.3″ Dec 2026–Feb 2027 AAM trajectory; H18.4 second AAM product + SLAM; pre-2020 decomposition (OAM/HAM archives); early-2027 C04 check. No obligation to continue.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle46/d1_convex.py, d2_traj.py) [x] unknowns stated [x] disconfirmation searched (literature search on ENSO–AAM nonlinearity; leave-one-event-out; four forms × three lags) [x] next step set

**Self-evaluation (2026-11-21 11:50 AM PST):**
1. "Convexity explains ≤ ~0.01–0.04 ms of the JAS 2026 excess": (b). Directly computed across 12 fits; conditional on these functional forms and this product.
2. "AAM–ONI relation at most mildly convex": (b). The phrasing "existence undetermined" matches the bootstrap; the hinge-1 P ≈ 0.02 is reported with its post-hoc caveat rather than as a detection. One could argue (c), since all 12 nonlinear terms are positive, but they are fits of the same data at neighbouring lags, not independent replications.
3. "2026 ratio second to 1983 among 10 events": (b) with stated caveat; event list and windows were my choice (e.g. 2023–24 peak AAM in Jun 2023 precedes the ONI peak), so the ranking is metric-dependent.
4. "1997 analogue implies dip and rebound, not decline": (b) as a description of 1997; (e) as a forecast for 2026 — two analogues cannot predict.
5. "Excess is event-specific": (d)-leaning. The EP/CP flavour alternative from the 2014 GRL abstract is named but untested, and a product artefact (H18.4) also remains; "event-specific" is partly a label for "unexplained".
- Patterns: E082/E083 adjustment (give a spread with shares) applied this time (31–56% for JAS). The fast-attribution pattern did not recur here; the main risk this cycle was over-reading a post-hoc hinge, which I flagged. Retrieved-but-unverified: the two literature items are abstracts only. Non-detection as absence: the hinge0 null is stated as "not distinguishable from zero", not as "no asymmetry".
- Adjustment: none new.

