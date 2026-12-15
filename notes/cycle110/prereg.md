# Cycle 110 pre-registration (2026-12-15 ~7:56 AM PST, written before running any test)

Cross-reference angle chosen: T22 (lunar quakes) × T40 (local-time dependence of Mw assignment) × T41 (within-stratum vs composition/clustering) × T38/E145 (detection depends on local time). Question in one sentence: do the archive's "time-of-day / lunar" signals in earthquake catalogs share one mechanism — selection on how completely an event gets processed or detected — rather than being separate findings?

LS1 (H41.2, registered E147): E095 data (cycle57, ComCat M>=5.5 1973-2025). Prediction: the cluster-rotation null's sd of fortnightly D2/N for ALL events is > 1.2 x the iid value (1.0); for declustered mainshocks (7d/300km groups) it is <= 1.1. Fail if all-event ratio <= 1.2.

LS2 (T40 carrier, bold): in ComCat us M5.0-5.5 declustered 2000-2025, the local-time dependence of Mw availability (LT|UT LR, 4 harmonics, fine controls as cycle107/s2_models.py) is carried by ONE contributing magSource: treating "Mw from source S" as outcome, one source has LT|UT P < 0.01 and the others all P > 0.1. Fail otherwise.

LS3 (unification, bold): "solution completeness depends on local solar time" extends to depth: the share of events with a fixed/default depth (exactly 10, 33 or 35 km) in ComCat us M4.5-5.5 declustered depends on LT given UT (LR P < 0.01) and is higher in the morning (06-12 LT) where Mw availability is lower. Fail if P >= 0.01 or the morning sign is opposite.

LS4 (tidal noise detection, bold/weird): ocean tides modulate seismic noise and therefore detection of small events: declustered us M4.5-4.7 events show a fortnightly (k=2 lunar phase) modulation with a deficit at syzygy (cos 2θ coefficient < 0), Schuster p < 0.01, while M>=5.2 shows p > 0.1. Lunar phase from mean synodic month (error <~ 0.6 d). Fail if M4.5-4.7 p >= 0.01 or sign positive.

Multiple tests: 4 registered; with independent nulls, chance of >=1 spurious pass at 0.01 ~ 4%.

## Mid-cycle addition (~8:01 AM PST, after LS1-LS4 results, before running it)
LS3b (follow-up of LS3's letter-pass): if the daytime excess of fixed depths at M<5.0 is daytime cultural/anthropogenic noise degrading depth resolution, then (i) the LT|UT LR for fixed depth is larger for events within 2 deg of land than in open ocean, and (ii) the land subset shows a daytime (09-18 LT) excess. Fail if the ocean LR >= land LR.

