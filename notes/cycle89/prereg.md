# Cycle 89 pre-registration (written 2026-12-08 ~7:52 AM PST, before any computation on ib80.csv)
Data: IBTrACS v04r01 since1980 CSV (downloaded 7:48 AM PST, ib80.csv). Main tracks only. Seasons 1981-2025.
Genesis(agency) = first 6-hourly fix (hours 00/06/12/18) with agency wind >= 34 kt (USA_WIND; TOKYO_WIND or TOKYO_GRADE>=3).
Knox test: times permuted among storms within the same (basin, season); pairs within R km and |dt|<T d; 4000 perms.

P1 (survivor H35.1, full follow-up): WNP, JTWC (USA) genesis: obs/perm ratio at <750 km & <3 d in [0.3, 0.6] and P<0.01.
    Same for RSMC Tokyo. Pairs >3000 km & <3 d: ratio >= 0.8 (no deficit).
P2 (convention check): zero or near-zero same-day (<1 d) pairs within 750 km in WNP under both agencies (expected under
    'analysts merge near-simultaneous systems' and also physical — not discriminating alone). Discriminating part:
    if pure agency convention, the two agencies' near-pair SETS should differ substantially; if physical, ratios similar (|diff|<0.2).
LS1 (deformation-radius theory: exclusion radius ~ 1/f): global pooled (USA winds, all basins), annulus 750-1500 km & <3 d:
    pairs with mean |lat| < 13 deg have ratio < 0.7 AND pairs with mean |lat| >= 17 deg ratio >= 0.9. Fails otherwise.
LS2 (exclusion acts on intensification, not seeding): using FIRST fix of any status (track start) instead of TS genesis,
    WNP+NA+EP pooled ratio at <750 km & <3 d is closer to 1 by >= 0.2 than the TS-genesis ratio. Fails otherwise.
LS3 (direction, H35.2): global pooled, pairs <1500 km & <3 d: second genesis WEST of first (bearing 180-360 east-of-north
    measured as dlon<0 in NH/SH both) has lower ratio than EAST by >= 0.2. Fails otherwise.
Southern Hemisphere: replicate exclusion (<750 km/<3 d ratio < 0.7, P<0.05) — part of P1 generality.

## Addendum (8:00 AM PST, after entry E127 was written, before computing): H35.4
Earlier storm's size = median USA_ROCI (nmi) over its fixes; split at the pooled median across storms.
Using LS4's concurrent-position distance (<3 d), pooled WP+NA+EP+SI+SP: ratio at 750-1500 km for pairs whose EARLIER storm is
large is lower than for small by >= 0.2. Also <750 km: no prediction (near zero for both). Fails otherwise.
