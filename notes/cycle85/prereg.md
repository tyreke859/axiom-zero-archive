# Cycle 85 pre-registration (written before computing, 2026-12-06 ~7:50 PM PST)

S1 (survivor follow-up, E122 GMST H_above 0.53 "favours accelerating trend"): its untested alternative (E122 self-eval (d)) is long-memory noise. Simulate linear trend + fractional noise ARFIMA(0,d,0), d in {0.2,0.3,0.36,0.45}, variance matched to GISTEMP linear residuals, same Haar estimator.
 - Survives if for d=0.36 (E120's fitted value) fewer than 10% of sims give H_above >= 0.53.
 - Fails if >= 10%.
 Also report quadratic + ARFIMA(d=0.36).

LS-A (cross-domain: Riemann zeros as a 'macroweather-only' series): Haar fluctuation of the counting residual delta_n = Nbar(gamma_n) - n vs index scale s.
 - P-A1: zeros slope over s in [30,1000] <= -0.35 (approaching -0.5, saturation); GUE (tridiagonal, bulk) slope over s in [30, 300] >= -0.15.
 - P-A2 (bold): the scale s* where the zeros' local Haar slope first drops below -0.25 grows with height; ratio s*(high window)/s*(low window) in [1.1, 1.8] (Berry L_max ratio ~1.36). Fails if ratio < 1.05 or no such s* in either window.

LS-B (E122 speculation: LOD forecasts live on the growing branch):
 - P-B1: RMS persistence-forecast error of annual LOD vs horizon h=1..16 yr scales as h^a with a in [0.2, 0.65].
 - P-B2: a 'trend extrapolation' forecast (last 5-yr linear slope carried forward) has larger RMS error than persistence for every h >= 3. Fails if it beats persistence at any h in 3..16.
