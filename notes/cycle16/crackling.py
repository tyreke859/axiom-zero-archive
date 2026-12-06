#!/usr/bin/env python3
"""Cycle 16 / T11, H11.2 + H11.4.
Poisson Galton-Watson avalanches; record size S (total progeny) and lifetime T
(number of generations with >=1 active unit, ancestor generation = 1).
For sigma in {1.00, 0.95, 0.90}: fit size exponent tau, lifetime exponent tau_t,
and gamma from <S|T> ~ T^gamma; compare gamma with crackling prediction
(tau_t-1)/(tau-1). Two fitting styles:
 (A) Beggs-style log-log OLS on a finite window (S<=60, T<=W);
 (B) discrete power-law MLE on a fixed range [xmin, xmax] (truncated PL, as in
     Fontenele-type analyses that fit between cutoffs).
Seed 20261109. Vectorised over avalanches per generation.
"""
import json, math, sys
import numpy as np
from scipy import optimize

RNG = np.random.default_rng(20261109)
N = 400_000
TCAP = 5000          # generation cap (only matters for sigma=1)

def simulate(sigma, n=N):
    active = np.ones(n, dtype=np.int64)
    size = np.ones(n, dtype=np.int64)
    life = np.ones(n, dtype=np.int64)
    alive = np.arange(n)
    g = 1
    while alive.size and g < TCAP:
        off = RNG.poisson(sigma * active[alive])   # sum of Poisson = Poisson(sigma*k)
        active[alive] = off
        size[alive] += off
        g += 1
        still = off > 0
        life[alive[still]] = g
        alive = alive[still]
    capped = alive.size
    return size, life, capped

def ols_slope(x, y):
    A = np.vstack([np.log(x), np.ones_like(x, dtype=float)]).T
    c, *_ = np.linalg.lstsq(A, np.log(y), rcond=None)
    return float(c[0])

def hist_slope(v, lo, hi):
    vals, cnt = np.unique(v[(v >= lo) & (v <= hi)], return_counts=True)
    return ols_slope(vals.astype(float), cnt / len(v))

def trunc_pl_mle(v, lo, hi):
    x = v[(v >= lo) & (v <= hi)].astype(float)
    ks = np.arange(lo, hi + 1, dtype=float)
    slx = np.log(x).sum(); n = len(x)
    def nll(a):
        return n * np.log(np.sum(ks ** -a)) + a * slx
    r = optimize.minimize_scalar(nll, bounds=(1.0001, 5), method="bounded", options={"xatol": 1e-6})
    a = r.x
    # standard error from observed Fisher information (numeric second derivative)
    h = 1e-4
    d2 = (nll(a + h) - 2 * nll(a) + nll(a - h)) / h**2
    return float(a), float(1 / math.sqrt(d2)), int(n)

def mean_size_given_T(S, T, lo, hi):
    ts, ms = [], []
    for t in range(lo, hi + 1):
        m = T == t
        if m.sum() >= 20:
            ts.append(t); ms.append(S[m].mean())
    return ols_slope(np.array(ts, float), np.array(ms)), ts, ms

out = {}
for sigma in (1.00, 0.95, 0.90):
    S, T, capped = simulate(sigma)
    r = {"sigma": sigma, "n": N, "capped": capped,
         "mean_S": float(S.mean()), "mean_T": float(T.mean()),
         "max_S": int(S.max()), "max_T": int(T.max())}
    # (A) Beggs-style OLS windows
    r["ols_tau_S2_60"] = hist_slope(S, 2, 60)
    for W in (8, 12, 20):
        r[f"ols_taut_T2_{W}"] = hist_slope(T, 2, W)
        g, _, _ = mean_size_given_T(S, T, 2, W)
        r[f"ols_gamma_T2_{W}"] = g
    # (B) truncated PL MLE between fixed cutoffs
    for (slo, shi, tlo, thi) in ((2, 60, 2, 12), (5, 200, 3, 30)):
        tau, tse, ns = trunc_pl_mle(S, slo, shi)
        taut, ttse, nt = trunc_pl_mle(T, tlo, thi)
        gam, _, _ = mean_size_given_T(S, T, tlo, thi)
        pred = (taut - 1) / (tau - 1)
        r[f"mle_S{slo}-{shi}_T{tlo}-{thi}"] = {"tau": tau, "tau_se": tse, "n_S": ns,
            "tau_t": taut, "tau_t_se": ttse, "n_T": nt,
            "gamma_fit": gam, "gamma_pred": pred, "diff": gam - pred}
    # survival of lifetime: fraction with T > t, for reference
    r["P_T_gt"] = {str(t): float((T > t).mean()) for t in (5, 10, 20, 40, 80)}
    out[str(sigma)] = r
    print(json.dumps(r, indent=1)); sys.stdout.flush()
json.dump(out, open("crackling.json", "w"), indent=1)
