# Cycle 91 pre-registration (written 2026-12-08 ~7:57 PM PST, before any computation this cycle)

Formula source for S1/LS-1 (retrieved this cycle, before computing): Bogomolny, "Quantum and arithmetical chaos",
arXiv:nlin/0312061, §2.2: R2(e) = d^2 + R2diag + R2off; R2diag = -(1/4pi^2) d^2/de^2 ln[|zeta(1+ie)|^2 Phi_diag(e)],
Phi_diag = exp(2 sum_p sum_m (1-m)/(m^2 p^m) cos(m e ln p)); R2off = (1/4pi^2)|zeta(1+ie)|^2 exp(2 pi i d e) Phi_off(e) + c.c.,
Phi_off = prod_p (1 - (1-p^{ie})^2/(p-1)^2); 2 pi d = ln(E/2pi). Normalised R2(s) = 1 + (R2diag+R2off)/d^2 at e = s/d.

## S1 — follow-up of the E128 post-hoc finding (zeros' R2 overshoot) = H28.x
Data: zeros6 (2,001,052 zeros), same unfolding and 0.1-bins as notes/cycle90/lsc2.py.
Theory: BK formula above, evaluated at 16 heights (medians of 16 equal-count blocks of zeros), averaged equally,
bin-averaged on 21 points per bin.
Prediction S1: |data - BK| <= 0.005 in every 0.1 bin on [0.8, 2.0) (12 bins), AND BK > 1 on bin [0.9,1.0).
Fails otherwise. (Also report CUE_Neff and GUE for comparison; not part of pass/fail.)

## LS-1 — mechanism long shot: the overshoot is the off-diagonal arithmetic factor, and p=2 alone carries most of it
Prediction: (i) replacing Phi_off by 1 (keep everything else) removes >= 80% of BK's excess over 1 in bin [0.9,1.0)
(i.e. BK_noPhi_off excess <= 0.2 * BK excess, or it falls below 1); (ii) Phi_off truncated to p = 2 alone recovers >= 70%
of BK's [0.9,1.0) excess. Fails if either clause fails. Only evaluated if BK excess on [0.9,1.0) > 0.

## LS-2 — common-driver long shot for the TC "first shell" (T35, causal openness): cross-basin co-genesis
Data: notes/cycle89/genesis.csv, def=usa, seasons 1981-2025 (NH basins share calendar-year season).
Pairs of geneses in DIFFERENT basins, same season, |dt| < 3 d. Null: within-(basin, season) permutation of genesis
times (as knox2.py), 2000 perms, seed 9101.
Prediction: NA-EP pairs ratio >= 1.15 with P(>=) < 0.05 (same MJO phase favours both), AND WP-NA ratio <= 1.0.
Fails otherwise. (Bold claim: shared intraseasonal forcing is visible across basins at the 3-day scale.)

## LS-3 — global "repulsion" long shot for M>=7 (borrowing the TC core idea)
Data/declustering as notes/cycle90/lsb.py (494 declustered events 1973-2025), time-permutation null, 5000 perms.
Prediction: declustered pairs at distance >= 1000 km with |dt| < 3 d have ratio <= 0.7 and P(<=) < 0.05.
Fails otherwise. (Expected to fail: no known mechanism; E121 found near-Poisson.)

## Addendum (~8:01 PM PST, before any LS-2 count was computed or seen)
Design error caught: the registered LS-2 null (within-(basin,season) permutation) is degenerate for cross-basin pairs
(it reshuffles which storm carries which time but leaves each basin-season's time set, hence every cross-basin |dt|,
unchanged). Replacement null, same predictions and thresholds: keep basin A's real geneses; for basin B replace each
season y by the geneses of a randomly drawn other season y' (y' != y, 1981-2025), re-dated by (y - y') seasons of
365.2422 d, so B keeps its seasonal cycle and count distribution but loses same-year timing. 2000 draws, seed 9101.

## Addendum 2 (~8:05 PM PST, post hoc, after seeing ls2.out: NA-EP 0.82, SI-SP 0.80, depleted)
Two candidate readings: (a) the T35 spatial exclusion zone straddles adjacent basin boundaries; (b) interannual
anticorrelation of basin counts (ENSO) makes same-year cross pairs rarer than random-year pairs at all lags/distances.
Post-hoc check LS-2b (no pass/fail claimed as confirmatory): (a) predicts depletion concentrated in pairs < 1500 km and
ratio ~1 beyond 3000 km; (b) predicts similar depletion at all distances and also at 10-30 d lags. Also a second null
that keeps the real season (counts) and shifts basin B's times by a random +-(10..40) d per season.
