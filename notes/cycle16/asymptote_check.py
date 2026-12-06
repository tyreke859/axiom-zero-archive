#!/usr/bin/env python3
"""Validation of crackling.py fitting code on large-scale windows (seed 7)."""
import json, math, numpy as np
from scipy import optimize
RNG = np.random.default_rng(7)
def simulate(sigma, n, TCAP=4000):
    active = np.ones(n, np.int64); size = np.ones(n, np.int64); life = np.ones(n, np.int64)
    alive = np.arange(n); g = 1
    while alive.size and g < TCAP:
        off = RNG.poisson(sigma * active[alive]); active[alive] = off; size[alive] += off
        g += 1; st = off > 0; life[alive[st]] = g; alive = alive[st]
    return size, life
def mle(v, lo, hi):
    x = v[(v >= lo) & (v <= hi)].astype(float); ks = np.arange(lo, hi + 1, dtype=float); s = np.log(x).sum(); n = len(x)
    f = lambda a: n * np.log(np.sum(ks ** -a)) + a * s
    a = optimize.minimize_scalar(f, bounds=(1.0001, 5), method="bounded").x
    h = 1e-4; return float(a), float(1 / math.sqrt((f(a + h) - 2 * f(a) + f(a - h)) / h**2)), n
def gam(S, T, lo, hi):
    ts, ms = [], []
    for t in np.unique(np.round(np.logspace(np.log10(lo), np.log10(hi), 25)).astype(int)):
        m = (T >= t) & (T < t * 1.1 + 1)
        if m.sum() >= 30: ts.append(T[m].mean()); ms.append(S[m].mean())
    return float(np.polyfit(np.log(ts), np.log(ms), 1)[0])
out = {}
for sigma in (1.0, 0.95):
    S, T = simulate(sigma, 2_000_000)
    tau = mle(S, 1000, 200000); taut = mle(T, 50, 1000); g = gam(S, T, 50, 1000)
    out[str(sigma)] = {"tau_S1e3-2e5": tau, "tau_t_T50-1000": taut, "gamma_T50-1000": g,
                       "pred": (taut[0] - 1) / (tau[0] - 1) if tau[2] > 50 else None}
    print(sigma, out[str(sigma)])
json.dump(out, open("asymptote_check.json", "w"), indent=1)
