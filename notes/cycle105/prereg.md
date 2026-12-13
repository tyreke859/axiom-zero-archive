# Cycle 105 pre-registration — written 2026-12-13T19:55:30Z (UTC) = Dec 13, 2026 11:55:30 AM PST (from TZ=America/Los_Angeles date), before any result below.

Data: CNEOS fireball API with vel-comp=true, fetched this cycle (count 1074, newest 2026-10-04 03:14:45 — identical size to cycle 104; no held-out events, so H39.1/H39.4 held-out remains untestable). Copy: notes/cycle105/fireball_velcomp.json. Shower parameters: IMO Meteor Shower Calendar 2026, Table 5 (notes/cycle105/cal2026.txt, lines ~1125–1159): radiant at maximum (RA, Dec), lambda_sun at max, V_inf.
Seen before registering: nothing new beyond cycle 104 results (E142) and the IMO table rows.

## F1 — full follow-up of survivor H39.5′ (orbit-driven selection of velocity solutions): apex mediation
Variable: sin(apex altitude) at the event site and time, apex = ecliptic longitude lambda_sun − 90°, ecliptic latitude 0, site zenith rotated ECEF→ECI by GMST. Sample: 888 located events; y = has listed speed.
- (a) logistic y ~ era(2018) + 7 lon sectors + log10 E + sin(apex alt): coefficient < 0 with LR P < 0.01.
- (c) strongest test, apex altitude at FIXED local time (varies with season/latitude through ecliptic tilt): y ~ era + 7 sectors + log10 E + 3 six-hour local-time bins + sin(apex alt): coefficient < 0 with LR P < 0.05.
- (b) reported, not part of verdict: LS5 model (era + sectors + 3 Sun-alt bands + logE + PM) — change in PM coefficient when sin(apex alt) is added.
PASS if (a) and (c); FAIL if (a) coefficient >= 0 or (a) P > 0.2, or (c) coefficient >= 0; else INCONCLUSIVE.

## F2 — survivor secondary: evening vs morning twilight
Among speed-bearing located events with Sun altitude −30..0°: median speed PM-side lower than AM-side by >= 2 km/s with Mann-Whitney P < 0.05 → PASS; PM median >= AM median → FAIL; else INCONCLUSIVE.

## LS-S (bold, probably wrong): CNEOS contains a detectable meteor-shower component
Radiant = −(velocity) in ECI. Match = radiant within 12° of an IMO shower radiant at max, |lambda_sun − lambda_max| <= 5° (Taurids STA/NTA: <= 15°), |v − V_inf| <= 6 km/s. Showers: QUA, LYR, ETA, SDA, PER, ORI, STA, NTA, LEO, GEM. Null: keep each event's Sun-centred ecliptic radiant (lambda − lambda_sun, beta) and speed, assign uniform random lambda_sun, 2000 reps.
PASS if observed matches >= 3 AND >= 3× null mean AND P(null >= obs) < 0.01; FAIL if obs <= null mean; else INCONCLUSIVE.

## LS-D (bold, transfer of T38 duplicate shell): CNEOS contains near-duplicate records
Pairs of located events with |Δt| < 1 h and great-circle distance < 1000 km. Expected under independence ~0.01. PASS if >= 2 pairs; FAIL if 0; INCONCLUSIVE if 1.

## LS-E (bold, transfer of T36/T37 exclusion cores): an "one event at a time" processing core
All 1074 events. Pairs with |Δt| < 24 h vs null: each event's time redrawn uniformly within ±15 days of its actual time (500 reps). PASS (core) if obs/null < 0.6 and P(null <= obs) < 0.01; FAIL if ratio >= 0.85; else INCONCLUSIVE. Also reported: |Δt| < 6 h.
