#!/usr/bin/env python3
"""
Cycle 10 / T11: Galton–Watson branching-process avalanches at critical and
subcritical branching ratios, with Clauset–Shalizi–Newman-style discrete
power-law MLE, KS gof (bootstrap), and Vuong likelihood-ratio vs exponential.

Also reports naive log-log OLS slopes (the method Beggs & Plenz 2003 used).

Assumptions:
- Offspring ~ Poisson(σ); avalanche size = total progeny of a single ancestor.
- Discrete power-law: P(x) ∝ x^{-α} for x ≥ xmin (exact zeta MLE).
- KS p via parametric bootstrap of discrete PL with fitted (α, xmin).
- Exponential alternative: P(x) ∝ e^{-λ(x-xmin)} for x ≥ xmin (discrete geometric).
"""
from __future__ import annotations

import json
import math
import time
from pathlib import Path

import numpy as np
from scipy import special, stats

OUT = Path(__file__).resolve().parent
RNG = np.random.default_rng(20261107)


def simulate_avalanche_sizes(sigma: float, n_avalanches: int, max_gen: int = 10_000) -> np.ndarray:
    """Galton–Watson total progeny sizes; truncate runaway (supercritical) chains."""
    sizes = np.empty(n_avalanches, dtype=np.int64)
    for i in range(n_avalanches):
        active = 1
        total = 1
        gen = 0
        while active > 0 and gen < max_gen:
            # sum of Poisson(σ) for each of `active` individuals
            offspring = RNG.poisson(sigma, size=active).sum()
            active = int(offspring)
            total += active
            gen += 1
            if total > 10_000_000:  # hard safety
                break
        sizes[i] = total
    return sizes


def discrete_pl_alpha_mle(x: np.ndarray, xmin: int) -> float:
    """Exact discrete MLE via zeta (Clauset eq. for discrete case)."""
    x = x[x >= xmin]
    n = len(x)
    if n < 20:
        return float("nan")
    # Continuous approx (Hill) as start
    alpha0 = 1.0 + n / np.sum(np.log(x / (xmin - 0.5)))

    def negll(alpha: float) -> float:
        if alpha <= 1.01:
            return 1e30
        # ζ(α, xmin) = Hurwitz zeta
        hz = special.zeta(alpha, xmin)
        if not np.isfinite(hz) or hz <= 0:
            return 1e30
        return n * math.log(hz) + alpha * np.sum(np.log(x))

    # 1-D golden search on [1.01, 5]
    lo, hi = 1.01, 5.0
    # use scipy minimize_scalar
    res = stats.optimize.minimize_scalar(negll, bounds=(lo, hi), method="bounded", options={"xatol": 1e-5})
    # fallback if import path wrong
    return float(res.x)


# fix: scipy.optimize not stats.optimize
import scipy.optimize as opt


def discrete_pl_alpha_mle(x: np.ndarray, xmin: int) -> float:
    x = x[x >= xmin]
    n = len(x)
    if n < 20:
        return float("nan")

    def negll(alpha: float) -> float:
        if alpha <= 1.01:
            return 1e30
        hz = special.zeta(alpha, xmin)
        if not np.isfinite(hz) or hz <= 0:
            return 1e30
        return n * math.log(hz) + alpha * np.sum(np.log(x))

    res = opt.minimize_scalar(negll, bounds=(1.01, 5.0), method="bounded", options={"xatol": 1e-5})
    return float(res.x)


def discrete_pl_cdf(xvals: np.ndarray, alpha: float, xmin: int) -> np.ndarray:
    """CDF of discrete power law at integer points xvals (>=xmin)."""
    # P(X <= k) = 1 - ζ(α, k+1)/ζ(α, xmin)
    hz0 = special.zeta(alpha, xmin)
    out = np.empty_like(xvals, dtype=float)
    for i, k in enumerate(xvals):
        out[i] = 1.0 - special.zeta(alpha, int(k) + 1) / hz0
    return out


def ks_statistic_discrete(x: np.ndarray, alpha: float, xmin: int) -> float:
    x = np.sort(x[x >= xmin])
    n = len(x)
    if n == 0:
        return float("nan")
    # empirical CDF vs model CDF at data points (Clauset discrete KS)
    unique, counts = np.unique(x, return_counts=True)
    ecdf = np.cumsum(counts) / n
    model = discrete_pl_cdf(unique, alpha, xmin)
    # also need left-limit of ecdf
    ecdf_left = np.concatenate([[0.0], ecdf[:-1]])
    d_plus = np.max(ecdf - model)
    d_minus = np.max(model - ecdf_left)
    return float(max(d_plus, d_minus))


def sample_discrete_pl(n: int, alpha: float, xmin: int, xmax: int = 100_000) -> np.ndarray:
    """Inverse-CDF sample from discrete PL via rejection / truncated table for speed."""
    # Build truncated mass on [xmin, xmax]
    xs = np.arange(xmin, xmax + 1)
    # unnormalized: x^{-alpha}
    logp = -alpha * np.log(xs)
    logp -= special.logsumexp(logp)
    p = np.exp(logp)
    return RNG.choice(xs, size=n, p=p)


def ks_p_value(x: np.ndarray, alpha: float, xmin: int, n_boot: int = 200) -> float:
    """Parametric bootstrap p-value (Clauset)."""
    x = x[x >= xmin]
    n = len(x)
    d_obs = ks_statistic_discrete(x, alpha, xmin)
    # Use xmax ~ max(x)*2 for sampling efficiency
    xmax = max(int(x.max() * 2), xmin + 100)
    count = 0
    for _ in range(n_boot):
        synth = sample_discrete_pl(n, alpha, xmin, xmax=xmax)
        a_s = discrete_pl_alpha_mle(synth, xmin)
        if not np.isfinite(a_s):
            continue
        d_s = ks_statistic_discrete(synth, a_s, xmin)
        if d_s >= d_obs - 1e-12:
            count += 1
    return count / n_boot


def choose_xmin(x: np.ndarray, candidates: list[int]) -> tuple[int, float, float]:
    """Pick xmin minimizing KS distance of fitted PL (Clauset)."""
    best = None
    for xmin in candidates:
        xt = x[x >= xmin]
        if len(xt) < 50:
            continue
        alpha = discrete_pl_alpha_mle(xt, xmin)
        if not np.isfinite(alpha):
            continue
        d = ks_statistic_discrete(xt, alpha, xmin)
        if best is None or d < best[2]:
            best = (xmin, alpha, d)
    return best  # type: ignore


def exp_mle_lambda(x: np.ndarray, xmin: int) -> float:
    """Discrete exponential (geometric) MLE for x >= xmin: P(x)= (1-e^{-λ}) e^{-λ(x-xmin)}."""
    x = x[x >= xmin]
    mean = np.mean(x - xmin)
    # for continuous exp, λ=1/mean; discrete geometric analogous
    if mean <= 0:
        return float("nan")
    # MLE for geometric starting at 0: p = 1/(1+mean), λ = -log(1-p)
    p = 1.0 / (1.0 + mean)
    return float(-math.log(1.0 - p))


def loglik_pl(x: np.ndarray, alpha: float, xmin: int) -> float:
    x = x[x >= xmin]
    n = len(x)
    hz = special.zeta(alpha, xmin)
    return -n * math.log(hz) - alpha * np.sum(np.log(x))


def loglik_exp(x: np.ndarray, lam: float, xmin: int) -> float:
    x = x[x >= xmin]
    # P(x) = (1-e^{-λ}) e^{-λ(x-xmin)}
    c = 1.0 - math.exp(-lam)
    return len(x) * math.log(c) - lam * np.sum(x - xmin)


def vuong_pl_vs_exp(x: np.ndarray, alpha: float, lam: float, xmin: int) -> dict:
    x = x[x >= xmin]
    n = len(x)
    # per-point log likelihood ratio
    hz = special.zeta(alpha, xmin)
    ll_pl_i = -math.log(hz) - alpha * np.log(x)
    c = 1.0 - math.exp(-lam)
    ll_exp_i = math.log(c) - lam * (x - xmin)
    lr_i = ll_pl_i - ll_exp_i
    R = float(np.sum(lr_i))
    sigma = float(np.std(lr_i, ddof=1))
    if sigma == 0:
        return {"R": R, "n": n, "p": 1.0, "prefer": "tie"}
    VUONG = R / (sigma * math.sqrt(n))
    p = float(2 * (1 - stats.norm.cdf(abs(VUONG))))
    prefer = "powerlaw" if R > 0 else "exponential"
    return {"R": R, "vuong": VUONG, "p": p, "prefer": prefer, "n_tail": n}


def naive_loglog_ols(sizes: np.ndarray, s_max_fit: int | None = None) -> dict:
    """Beggs-style: histogram counts, log-log linear regression on positive bins."""
    # use sizes up to s_max_fit (e.g. before cutoff)
    s = sizes.copy()
    if s_max_fit is not None:
        s = s[s <= s_max_fit]
    # integer histogram from 1..max
    mx = int(s.max())
    counts = np.bincount(s, minlength=mx + 1)[1:]
    xs = np.arange(1, mx + 1)
    mask = counts > 0
    if s_max_fit is not None:
        mask &= xs <= s_max_fit
    lx = np.log10(xs[mask].astype(float))
    ly = np.log10(counts[mask].astype(float))
    # OLS
    slope, intercept, r, p, se = stats.linregress(lx, ly)
    return {"slope": float(slope), "r": float(r), "n_bins": int(mask.sum()), "se": float(se)}


def summarize(sigma: float, sizes: np.ndarray, n_boot: int = 150) -> dict:
    sizes = sizes.astype(np.int64)
    out: dict = {
        "sigma": sigma,
        "n": int(len(sizes)),
        "mean_size": float(np.mean(sizes)),
        "median_size": float(np.median(sizes)),
        "max_size": int(np.max(sizes)),
        "p_size_ge_10": float(np.mean(sizes >= 10)),
        "p_size_ge_100": float(np.mean(sizes >= 100)),
        "p_size_ge_1000": float(np.mean(sizes >= 1000)),
    }
    # Theoretical critical: mean infinite; subcritical mean = 1/(1-σ)
    out["theory_mean_size"] = None if abs(sigma - 1.0) < 1e-12 else float(1.0 / (1.0 - sigma))

    # Naive OLS on full support and on truncated small-s window (s<=50) mimicking finite array
    out["ols_full"] = naive_loglog_ols(sizes)
    out["ols_s_le_50"] = naive_loglog_ols(sizes, s_max_fit=50)
    out["ols_s_le_20"] = naive_loglog_ols(sizes, s_max_fit=20)

    # Clauset xmin selection
    candidates = [1, 2, 3, 5, 8, 10, 15, 20, 30, 50]
    xmin, alpha, dks = choose_xmin(sizes, candidates)
    out["clauset_xmin"] = int(xmin)
    out["clauset_alpha"] = float(alpha)
    out["clauset_KS"] = float(dks)
    out["clauset_n_tail"] = int(np.sum(sizes >= xmin))

    # KS p (bootstrap) — expensive
    t0 = time.time()
    p_ks = ks_p_value(sizes, alpha, xmin, n_boot=n_boot)
    out["clauset_KS_p"] = float(p_ks)
    out["clauset_KS_boot_sec"] = float(time.time() - t0)
    out["clauset_pl_plausible"] = bool(p_ks > 0.1)  # Clauset threshold

    # Likelihood ratio vs exponential
    lam = exp_mle_lambda(sizes, xmin)
    out["exp_lambda"] = float(lam)
    out["vuong"] = vuong_pl_vs_exp(sizes, alpha, lam, xmin)

    # Also force xmin=1 (common naive choice) for comparison
    a1 = discrete_pl_alpha_mle(sizes, 1)
    out["alpha_xmin1"] = float(a1)
    out["KS_xmin1"] = float(ks_statistic_discrete(sizes, a1, 1))
    lam1 = exp_mle_lambda(sizes, 1)
    out["vuong_xmin1"] = vuong_pl_vs_exp(sizes, a1, lam1, 1)

    return out


def main():
    results = {"seed": 20261107, "note": "Poisson offspring Galton–Watson; Clauset discrete PL"}
    configs = [
        ("critical_s1.00", 1.00, 50_000),
        ("subcrit_s0.95", 0.95, 50_000),
        ("subcrit_s0.90", 0.90, 50_000),
        ("subcrit_s0.80", 0.80, 50_000),
    ]
    all_out = {}
    for name, sigma, n in configs:
        print(f"=== simulating {name} σ={sigma} n={n} ===", flush=True)
        t0 = time.time()
        sizes = simulate_avalanche_sizes(sigma, n)
        np.save(OUT / f"sizes_{name}.npy", sizes)
        print(f"  sim done in {time.time()-t0:.1f}s; mean={sizes.mean():.2f} max={sizes.max()}", flush=True)
        # fewer boots for speed; 100 is ok for directional claim
        summary = summarize(sigma, sizes, n_boot=100)
        all_out[name] = summary
        print(json.dumps(summary, indent=2), flush=True)
        with open(OUT / f"summary_{name}.json", "w") as f:
            json.dump(summary, f, indent=2)

    with open(OUT / "results.json", "w") as f:
        json.dump(all_out, f, indent=2)
    print("WROTE", OUT / "results.json")


if __name__ == "__main__":
    main()
