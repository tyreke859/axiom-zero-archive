#!/usr/bin/env python3
"""Finite-array truncation: cap avalanche size at N_elec (like Beggs 60-electrode MEA).
Compare OLS slopes for critical vs subcritical under the same cutoff."""
import json
from pathlib import Path
import numpy as np
from scipy import stats

OUT = Path(__file__).resolve().parent
RNG = np.random.default_rng(20261107)

def sim(sigma, n, max_size_cap=None, max_gen=5000):
    sizes = np.empty(n, dtype=np.int64)
    for i in range(n):
        active, total, gen = 1, 1, 0
        while active > 0 and gen < max_gen:
            active = int(RNG.poisson(sigma, size=active).sum())
            total += active
            gen += 1
            if max_size_cap and total >= max_size_cap:
                total = max_size_cap
                break
        sizes[i] = total
    return sizes

def ols(sizes, smax):
    s = sizes[sizes <= smax]
    mx = int(s.max())
    counts = np.bincount(s, minlength=mx+1)[1:]
    xs = np.arange(1, mx+1)
    mask = (counts > 0) & (xs <= smax)
    lx = np.log10(xs[mask].astype(float))
    ly = np.log10(counts[mask].astype(float))
    slope, intercept, r, p, se = stats.linregress(lx, ly)
    return {"slope": float(slope), "r": float(r), "se": float(se)}

results = {}
for sigma in [1.0, 0.95, 0.90, 0.80]:
    # uncapped small-window OLS (s<=60) and capped-at-60 process
    sizes_free = sim(sigma, 40_000)
    sizes_cap = sim(sigma, 40_000, max_size_cap=60)
    results[str(sigma)] = {
        "free_mean": float(sizes_free.mean()),
        "free_max": int(sizes_free.max()),
        "ols_free_s60": ols(sizes_free, 60),
        "ols_free_s20": ols(sizes_free, 20),
        "cap60_mean": float(sizes_cap.mean()),
        "cap60_frac_at_cap": float(np.mean(sizes_cap == 60)),
        "ols_cap_s60": ols(sizes_cap, 60),
        "ols_cap_s20": ols(sizes_cap, 20),
    }
    print(sigma, json.dumps(results[str(sigma)], indent=2))

with open(OUT / "truncated_array.json", "w") as f:
    json.dump(results, f, indent=2)
print("WROTE truncated_array.json")
