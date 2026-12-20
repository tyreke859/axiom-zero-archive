# Cycle 124 (E162) Pre-registration — 2026-12-20

## FU-1 (H46.4 SURVIVOR full follow-up — T45 × T25)
Question: Why does HadCET daily deseasonalized S_inc jump from 0 in 1772–1919 to +0.015 in 1920–2026 while tau_rev stays stationary (-0.025)?
- H46.4a (HadCET-specific pipeline/definition/station/Tmax-adjustment artifact): Stockholm daily mean temperature (1756–2020, Bolin Centre Database) does NOT show a matching ~1920 jump (|z(Delta S_inc)| < 2 or different sign/timing), and/or HadCET Tmax vs Tmin (1878–2026) decouple around 1920–1921 (cf. Legg 2025 §3.2 Ross-on-Wye Tmax adjustment ending 1921).
- H46.4b (Real 20th-century European/North Atlantic synoptic shift): Stockholm daily mean temperature (both homogenized and non-homogenized) shows S_inc ≈ 0 in 1772–1919 and jumps to S_inc > +0.008 in 1920+ (Delta S_inc > +0.008, z > 3) while tau_rev stays stationary, and HadCET Tmax & Tmin jump together.

## LS-1 (H45.2 — T45 × T04 × T10 × T35.a: Time-reversal asymmetry in arithmetic/deterministic sequences)
- P2a (Null controls): Detrended prime gaps g_n / ln(p_n) for p_n <= 10^7 and Riemann zeta zero spacings have |z(A_gap)| < 2.5 and |z(tau_rev)| < 2.5.
- P2b (Collatz stopping times): Detrended Collatz total stopping time tau(n) for n in [10^5, 10^6] has |z| > 5 on S_inc and/or tau_rev.
- P2c (Sign-reversal flip): Replacing 3n+1 by 3n-1 (on a well-defined bounded-horizon or cycle-stopping analog) flips the sign of the asymmetry.

## LS-2 (H45.3 — T45 × T36 × T15/T38: Sunspot-group excitatory-vs-repulsive irreversibility & Earthquake multivariate irreversibility)
- P3a (Sunspot groups, notes/cycle97/groups.npz): Test A_gap across heliographic cell sizes (3°, 5°, 10°, 15°, 30°, 60°, global). Excitatory cascade predicts A_gap > 0 (z > 3) at 5°–15° monotonically erased at larger scales; repulsive/non-excitatory catalog predicts |z| < 2.5 at all scales.
- P3b (Earthquakes M>=5.0, 2000–2025): Test magnitude increments (S_inc(M), tau_rev(M)) and consecutive spatial step lengths (A_dist) across scales 0.25°–global, raw vs 30d/200km declustered. Predicts |z| > 3 at R <= 1°, monotonically erased by superposition, and vanishing under declustering.

## LS-3 (H39.10 — T39 leftover: CNEOS .9-km altitude deficit)
- P4: Test standard unit conversions (kft, 500ft, miles, nmi, 0.5km) and rounding rules against the full tenth-digit histogram of post-2012.56 CNEOS altitudes (N=424) to determine whether a unit grid explains the .9 depletion (5/424).
