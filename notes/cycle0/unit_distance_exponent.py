"""Cycle 0: recompute the explicit exponent in eq (2.2) of Alon et al., arXiv:2605.20695v1 (simplified unit-distance disproof).
exponent - 1 = log(u*pi/(36 v)) / log(36/delta^2), r = 2*3*5*7*11*13*17, v = r/2, k = ceil(18 r^3/pi) - 1,
u = (k+1) r^-2, delta = 101^(-2k)."""
from mpmath import mp, mpf, pi, log, ceil
mp.dps = 50
r = mpf(2*3*5*7*11*13*17); v = r/2
K1 = ceil(18*r**3/pi)          # = k+1
u = K1 / r**2; k = K1 - 1
log_delta = -2*k*log(101)
eps = log(u*pi/(36*v)) / (log(36) - 2*log_delta)
print("r =", int(r), " k+1 =", int(K1)); print("u*pi/(36v) =", u*pi/(36*v), "(>1 needed)"); print("exponent - 1 =", mp.nstr(eps, 6))
