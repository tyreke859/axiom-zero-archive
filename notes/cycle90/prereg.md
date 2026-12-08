# Cycle 90 pre-registration (written 2026-12-08 ~11:57 AM PST, before any computation this cycle)

## S1 — survivor follow-up of H35.4 (core vs storm size), within-basin, size AT THE TIME
Data/defs as E127 (IBTrACS v04r01 since1980, USA genesis >=34 kt, seasons 1981-2025, within-(basin,season) permutation,
rigid track shift, distance from the EARLIER storm's concurrent position, dt<3 d).
Size = earlier storm's USA_ROCI at the concurrent fix (the 6-h fix at the later storm's genesis time); pairs with
missing concurrent ROCI are dropped (in obs and sims alike). Split at each REGION's own median of concurrent ROCI over
all fixes of storms in that region (WP; NA+EP; SH=SI+SP).
Prediction S1a: in at least 2 of the 3 regions, 750-1500 km ratio for LARGE-at-the-time is lower than for SMALL by >= 0.2.
Fails otherwise.
S1b (scale-free form): distance normalised by concurrent ROCI (km). Pooled over the three regions: ratio for d < 2 ROCI
is <= 0.3, and ratio for 2-4 ROCI is >= 0.7. Fails otherwise. (Bold claim: the exclusion zone is the storm's own outer
circulation, ~2 ROCI, and nothing more.)

## LS-A — "liquid packing": TC genesis shell height grows with seasonal density
Genesis-point Knox (knox2.py engine), USA defs, dt<3 d. Seasons split within each basin at the basin's median count of
geneses (>median = busy, <=median = quiet). Pooled WP+NA+EP+SI+SP.
Prediction: shell ratio (1500-3000 km) busy minus quiet >= +0.15, and core ratio (<750 km) busy <= quiet. Fails otherwise.
(Hard-sphere liquids: first-peak height of g(r) rises with packing fraction.)

## LS-B — global earthquake "trigger shell"
USGS ComCat M>=7, 1973-2025 (notes/cycle83/usgs_m7_1900_2026.csv). Decluster: drop any event within 1000 km and 365 d
after an earlier event of >= its magnitude, and within 1000 km and 30 d before a larger event (foreshocks).
Null: permute event times among all remaining events (keeps locations and time set).
Prediction: pairs at 1000-3000 km with |dt| < 30 d have ratio >= 1.3 and P(>=) < 0.05. Fails otherwise.
(Probably wrong: literature (Parsons & Velasco 2011) finds no remote triggering of large quakes.)

## LS-C — T35.a shape quadrant (first test)
Two-number shape: core = pair ratio at short range, shell = ratio at first-neighbour range.
Zeros: zeros6 (first 2,001,052 zeros), unfolded with Riemann–von Mangoldt N(t); pair counts at unfolded separation x vs
uniform 1 (Poisson): core x<0.5, shell 1.0-2.0 (each, over the whole sample, normalised by window counts).
Prediction: zeros core < 0.3 and shell in [0.97, 1.02] (no overshoot >2%); TC (E127 values) core < 0.5 & shell > 1.15;
M>=7 undeclustered (LS-B data before declustering, <1000 km/<30 d, time-permutation null) core > 1.5.
Pass = all three fall in distinct quadrants as stated.

## Addendum (~11:58 AM PST, after seeing lsc2.out; post hoc lead, prediction written before running lsd.py)
Observation prompting it: zeros' binned R2 exceeds 1 at x 0.9-1.0 (1.018) and 1.8-1.9 (1.014), where GUE gives 0.996/0.994.
LS-D prediction (finite-height arithmetic correction): splitting the 2e6 zeros into height quartiles, the R2[0.9,1.0) excess
over 1 is smaller in the top quartile than in the bottom quartile, and the excess is > 3 se in the bottom quartile. Fails otherwise.
