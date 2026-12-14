# Cycle 107 pre-registration (written before any computation this cycle), Mon 2026-12-14 ~07:55 AM PST

Chosen question (one sentence): does ComCat's local-time dependence of Mw assignment (T40, E144) survive proper
Gardner–Knopoff declustering and fine magnitude/region control, and does a third, independently processed catalog (GCMT) show
local-time-dependent inclusion at fixed magnitude?

Data: notes/cycle100/glob_*.csv (ComCat global, 2000–2025); GCMT jan76_dec20.ndk (Lamont) downloaded this cycle.
Analysis set (as E144): net=us, type earthquake, 4.5<=mag<5.5. LT = UT + lon/15.

## F1 (survivor follow-up, resume step 1 of T40)
GK declustering (cycle57/phase.py windows) applied to the full global catalog (all nets, M>=4.5); keep mainshocks in the analysis set.
Model: logit(Mw) ~ magnitude as 0.1 categorical + 5-yr blocks + 10°x10° cell fixed effects (cells with >=30 events; others pooled) + UT harmonics(2);
test LT harmonics (2, 4 df) given all that.
Prediction to keep T40 alive: LT|UT P < 0.05 AND PM-AM Mw share > 0. Drop rule (registered E144): if declustered LT effect P >= 0.05 -> T40 effect treated as not established.

## LS-A (detection-artefact mechanism, H40.2): the LT effect is produced by local-time-dependent detection of marginal events.
Predictions: (a) event counts per LT 3-h bin vary more at M4.5–4.7 than M5.2–5.5 (ratio of chi2/df >= 2); (b) restricting to M>=5.0 the LT|UT effect (F1 model) has P >= 0.05.
Passes only if both (a) and (b) hold.

## LS-B (station-noise mechanism, H40.3): if diurnal noise at nearby stations drives the LT effect, it must be stronger for events on/near land
than for events far from land. Prediction: LT|UT LR (F1 model, declustered) on land/coastal (land within ~2° grid check) events >= 2x that of open-ocean events,
and open-ocean LT|UT P >= 0.05.

## LS-C (H40.1 third catalog): among ComCat us events 5.0<=M<5.5, 2000–2020, the fraction matched to a GCMT solution (|dt|<=60 s, distance<=200 km)
depends on LT with PM share > AM share (sign registered in E144 as PM-positive), LT|UT P < 0.05 with mag (0.1 cat), 5-yr blocks, 45° lon sectors.
Fails if sign is negative or P >= 0.05.

## LS-D (bold, unification attempt across T39/T40/T37/T36): "full-solution availability is modulated by the *office* clock, not the sun":
NEIC Golden, Colorado local civil time (America/Denver, with DST) explains Mw share better than UT: LR(Denver clock harmonics | UT harmonics) > LR(UT|Denver) and
Denver|UT P<0.05 on the declustered set. (DST is the only thing distinguishing the two clocks, so a weak test; registered as such.)

Multiple comparisons: 5 tests; I will report Bonferroni (0.01) alongside nominal.

## Addendum 1 (written ~07:56 AM PST, after F1/LS-A–LS-D results and post hoc s4–s7, BEFORE computing LS-E)
## LS-E (bold, new data use: GCMT 1976–2020 focal mechanisms): solar-tide/thermal-stress modulation of *mechanism type*.
Theory (probably wrong): the solar semidiurnal (S2, 12 h in local solar time) and diurnal (S1) stress cycles act differently on thrust vs normal faults, so the
*mix* of mechanisms among shallow earthquakes varies with local solar time even if the total rate does not.
Data: GCMT ndk, centroid depth < 70 km, Mw >= 5.3 (computed from scalar moment), GK-declustered on GCMT itself; classes (Frohlich-type): thrust T-plunge>=50°,
normal P-plunge>=60°, strike-slip N-plunge>=60°, else odd.
Prediction: thrust share (thrust vs everything else) depends on centroid local solar time via harmonics 1+2 with P < 0.01 (LR, 4 df), controlling for 10°x10° cell (>=30 events)
and 5-yr block. Fails if P >= 0.01. A shape check is also registered: if it passes, the 12-h harmonic must carry most (>50%) of the LR.
Control (registered): same test with UT instead of LT should not pass (if UT passes too, the effect is not solar-local).
