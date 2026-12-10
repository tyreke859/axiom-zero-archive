# Cycle 96 pre-registration (2026-12-10, ~11:57 AM PST), written before any of these numbers were computed

Data: HURDAT2 Atlantic (notes/cycle92/hurdat2-1851-2025-092326.txt) and NE/C Pacific (notes/cycle92/hurdat2-nepac-1949-2025-092926.txt). Synoptic fixes only (00/06/12/18 UTC). EP = genesis lon > -140.

## S1 — assumption test: the genesis definition carried untested through E126–E133
Definitions: G0 first fix >=34 kt any status (the archive's definition, s1c.py); G1 first fix of the track (any status, incl. LO/WV/DB); G2 first fix with status TD/TS/HU/SD/SS; G3 first fix with status TS/HU/SS and >=34 kt; G4 first fix >=64 kt (HU-reaching storms only, exploratory).
A. Directional NA(genesis west of 75W) -> EP, 1988–2025, season-swap null on the 6-h grid (as cycle93/c_relay.py), lag 1–7 d. "Survives definition" if, for each of G1, G2, G3: after-ratio <= 0.80 and P(<=) <= 0.05. Fails if any of G1–G3 gives after-ratio >= 0.90. In between = weakened.
   The before-direction (1–7 d before) is registered as its own test (E133 adjustment): directional if before-ratio >= 0.90 under each definition.
B. Within-basin Knox (<750 km, <3 d, within-season time permutation), NA and EP 1988–2025. Survives if ratio <= 0.60 under G1, G2, G3 in both basins.
Designation-artefact reading predicts G1 (track start, pre-designation fixes) weakens both; physical-suppression reading predicts no weakening (or stronger under G1/G2).

## LS1 — "Båth law for hurricane seasons" (long shot)
Theory: within a season, one dominant storm suppresses rivals, so the gap between the season's strongest and second-strongest lifetime max wind is larger than if storms were shuffled across seasons (season counts kept), NA 1966–2025 and EP 1971–2025 (G0 storms, lon>-140 genesis for EP).
Prediction: mean gap observed > permutation mean, P(>=) <= 0.05 in both basins. Fails if P > 0.2 in either, or observed < permutation (common-driver reading predicts smaller gaps).

## LS2 — temporal regularity of basin-wide genesis (long shot)
Theory: the local exclusion makes basin-wide genesis more regular than Poisson. Time-rescale each season's G0 genesis days by the climatological day-of-year CDF (1966–2025 pooled, Gaussian-smoothed, sigma 7 d), condition on each season's count; the rescaled within-season gaps should have pooled CV < Poisson-uniform simulations.
Prediction: CV_obs below sim, P(<=) <= 0.05, NA and EP. Fails if P > 0.2 in either.

## LS3 — dwell-time dose-response for the NA->EP deficit (long shot)
Theory: the EP deficit is caused by the Atlantic storm's presence over the Gulf/Caribbean/Central America; triggers whose storm spends more 6-h fixes in the box 8–30N, 100–75W during days 0–7 after genesis should produce a deeper EP deficit (1–7 d after).
Test: G0 NA triggers west of 75W, 1988–2025, split at median dwell; prediction ratio(high) <= ratio(low) - 0.15. Fails if ratio(high) >= ratio(low).

Correction to the header: the box clock reads UTC; this file was actually written at about 11:51 AM PST, not 11:57.

## Addendum 1 (about 11:56 AM PST, after s1–s5 results; follow-up of the LS2 survivor in EP)
Post hoc (s4/s5) found EP genesis gaps < 2 d at 0.65 of a nonparametric climatology null, in both eras. Two readings:
(i) it is the known local (< 1,500 km) exclusion seen in time; (ii) a basin-wide one-at-a-time pacing (e.g. waves).
F1: null = each EP genesis keeps its position but takes a day-of-year drawn from other years' EP geneses; count pairs |dt| < 2 d split by distance (< 1,500 / >= 1,500 km). Reading (ii) predicts far pairs <= 0.80 (P <= 0.05); reading (i) predicts far >= 0.95 with the deficit only in near pairs.
F2 (long shot, "one Central-American genesis channel"): pooled timeline of EP geneses + NA geneses west of 75W, cross pairs only (one EP, one NA), |dt| < 2 d, same null type: prediction <= 0.80 (P <= 0.05). Fails if >= 0.95.
