# Cycle 111 pre-registration (written ~11:58 AM PST 2026-12-15, before any LS computation)

Question: is the open-ocean local-time dependence of ComCat fixed depth (H40.3) and the USGS-Mw local-time effect (H40.2) a property of the *recording side* (stations / product type) rather than the event's own local time?

Data: archive only (cycle100 ComCat CSVs, cycle107 arrays/near.npy, cycle110 loaders). Sample as E148: net us, GK mainshocks.

LS1 (station-longitude, from E148 speculation). Open-ocean (no land within 2 deg) M4.5-5.0 declustered events. Proxy network longitude = longitude of nearest land cell on a 1-deg global_land_mask grid (great-circle). LT_land = UT + lon_land/15.
  Prediction: LR(H(LT_land) | base+H(UT)+H(LT_event)) > LR(H(LT_event) | base+H(UT)+H(LT_land)), and the first has P<0.05. FAIL if reversed or if LT_land adds P>0.05.
  Secondary proxy (reported, not deciding): circular mean longitude of land cells within 30 deg.
LS2 (mechanism via station counts). Same sample. If daytime station noise hinders depth-phase picking, a low-nst indicator (nst below its 5-yr-block median) depends on LT|UT with P<0.01 AND the 12-15 h LT bin (fixed-depth peak) has above-average low-nst share. FAIL otherwise (also report if nst is missing for most rows -> inconclusive).
LS3 (product type carrier, E148 self-eval (d)). M5.0-5.5 declustered, E145 eras (2007-13, 2021-23). Bold claim: the LT effect is carried by one magType; specifically predict mwb (body-wave Mw). Prediction: indicator magType=='mwb' LT|UT P<0.01 and mww P>0.1. FAIL otherwise. Other types reported.
LS4 (T41 check on any LS1 pass). If LS1 passes, repeat with 5-deg cells instead of 10-deg; prediction: LT_land advantage survives (LR difference same sign). If LS1 fails, LS4 is reported as not run.
Tests this cycle: ~8; crude multiplicity x8 to be stated.

## Addendum ~12:12 PM PST (after LS1-LS3 and placebo results, before running it)
LS1-post (H40.4 lead, post hoc origin): the 30-deg land-mean-longitude proxy's gain over event LT (25.9; beats 150 random-cell and 70 map-displaced placebos) must replicate in BOTH even-year and odd-year halves separately: in each half, gain > 95th percentile of that half's map-displaced placebo set. FAIL if either half misses.
