# Predictions written BEFORE fitting (session_kleiber), 2026-11-01 12:27 PST (from `date`)
Data: BAS Clarke & Johnston 2025 compilation (639 mammal rows), AnimalTraits (mammals+birds).
From memory of the literature (not yet re-checked): White & Seymour 2003 raw mammal BMR slope ~0.69;
Savage et al. 2004 ~0.71-0.74; Kolokotrones 2010 convex curvature; Dodds et al. 2001 ~2/3 below ~10 kg.
P1 OLS log-log slope, BAS mammals (Usage==1): in [0.68, 0.74].
P2 RMA slope exceeds OLS by ~OLS*(1/r - 1), i.e. ~+0.01 to +0.03.
P3 quadratic coefficient in log10 mass is positive (convex) and > 2 SE.
P4 slope for M < 10 kg is lower than slope for M > 10 kg.
P5 mean within-order slope (orders with n>=10) is lower than the pooled slope.
P6 correcting to a common Tb (Arrhenius/Q10) moves slope toward 2/3 (White & Seymour claim) -- direction unsure.
