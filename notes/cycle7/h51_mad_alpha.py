#!/usr/bin/env python3
"""H5.1: Theoretical + Monte Carlo first-digit MAD vs Benford for truncated
power laws pdf ∝ x^(-α) on a fixed decade window.

Window A (E044 GR energies): M∈[4.5, 8.5] → E=10^(4.8+1.5M)
  → [10^11.55, 10^17.55] = 6.00 decades.
Window B (optional): 4.00 decades [1e3, 1e7].

Closed form: for α≠1,
  F(x) = (x^{1-α} - a^{1-α}) / (b^{1-α} - a^{1-α})  on [a,b]
for α=1 (log-uniform):
  F(x) = log(x/a) / log(b/a)

P(digit=d) = sum over k of F(min(b, (d+1)*10^k)) - F(max(a, d*10^k))
for all k where the mantissa interval intersects [a,b].
"""
from __future__ import annotations
import json, math
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent
DIGITS = np.arange(1, 10)
P_BENFORD = np.log10(1.0 + 1.0 / DIGITS)


def cdf_trunc_power(x, a, b, alpha):
    """CDF of truncated power-law pdf∝x^{-α} on [a,b], evaluated at x (clipped)."""
    x = np.clip(np.asarray(x, dtype=float), a, b)
    if abs(alpha - 1.0) < 1e-12:
        return np.log(x / a) / np.log(b / a)
    g = 1.0 - alpha
    return (x**g - a**g) / (b**g - a**g)


def digit_probs_theory(a, b, alpha):
    """Exact first-digit probabilities under truncated power law on [a,b]."""
    # k range: intervals [d*10^k, (d+1)*10^k) that can intersect [a,b]
    k_min = int(math.floor(math.log10(a))) - 1
    k_max = int(math.ceil(math.log10(b))) + 1
    probs = np.zeros(9, dtype=float)
    for d in range(1, 10):
        p = 0.0
        for k in range(k_min, k_max + 1):
            lo = d * 10.0**k
            hi = (d + 1) * 10.0**k
            left = max(a, lo)
            right = min(b, hi)
            if right > left:
                p += float(cdf_trunc_power(right, a, b, alpha)
                           - cdf_trunc_power(left, a, b, alpha))
        probs[d - 1] = p
    # numerical cleanup
    s = probs.sum()
    if abs(s - 1.0) > 1e-9:
        # tiny leakage at endpoints; renormalize if needed but flag
        probs = probs / s
    return probs


def mad_vs_benford(probs):
    return float(np.mean(np.abs(probs - P_BENFORD)))


def sample_trunc_power(n, a, b, alpha, rng):
    """Inverse-CDF sample from truncated power law on [a,b]."""
    u = rng.random(n)
    if abs(alpha - 1.0) < 1e-12:
        return a * (b / a) ** u
    g = 1.0 - alpha
    return (a**g + u * (b**g - a**g)) ** (1.0 / g)


def first_digit(x):
    ax = abs(float(x))
    if not np.isfinite(ax) or ax == 0:
        return None
    exp = math.floor(math.log10(ax))
    mant = ax / (10.0 ** exp)
    d = int(mant)
    if d < 1:
        d = int(ax / (10.0 ** (exp - 1)))
    elif d > 9:
        d = int(ax / (10.0 ** (exp + 1)))
    return d if 1 <= d <= 9 else None


def mad_empirical(samples):
    counts = np.zeros(9, dtype=float)
    n = 0
    for v in samples:
        d = first_digit(v)
        if d is not None:
            counts[d - 1] += 1
            n += 1
    obs = counts / n
    return float(np.mean(np.abs(obs - P_BENFORD))), counts.astype(int).tolist(), n


def sweep(a, b, alphas, n_mc=200_000, seed=20261106):
    rng = np.random.default_rng(seed)
    decades = math.log10(b / a)
    rows = []
    for alpha in alphas:
        probs = digit_probs_theory(a, b, alpha)
        mad_th = mad_vs_benford(probs)
        samples = sample_trunc_power(n_mc, a, b, alpha, rng)
        mad_mc, counts, n = mad_empirical(samples)
        rows.append({
            "alpha": float(alpha),
            "MAD_theory": mad_th,
            "MAD_MC": mad_mc,
            "theory_probs": [float(x) for x in probs],
            "MC_counts": counts,
            "MC_N": n,
            "sum_theory_probs": float(probs.sum()),
        })
    return {
        "a": a, "b": b, "decades": decades,
        "n_mc": n_mc, "seed": seed,
        "rows": rows,
    }


def main():
    # Window A: E044 GR energy window, 6.00 decades
    aA = 10 ** (4.8 + 1.5 * 4.5)  # 10^11.55
    bA = 10 ** (4.8 + 1.5 * 8.5)  # 10^17.55
    # Window B: 4 decades
    aB, bB = 1e3, 1e7

    alphas = np.round(np.concatenate([
        np.arange(0.50, 2.50 + 1e-9, 0.10),
        [1.0, 5/3, 0.8, 1.2, 2.0],
    ]), 10)
    alphas = np.unique(np.sort(alphas))

    results = {
        "window_A_GR6dec": sweep(aA, bA, alphas),
        "window_B_4dec": sweep(aB, bB, alphas),
        "P_BENFORD": [float(x) for x in P_BENFORD],
        "notes": (
            "H5.1: MAD vs Benford for truncated power-law pdf∝x^{-α}. "
            "Expect minimum near α=1 (exact Benford for α=1 on decade-aligned "
            "or any window when α=1), growing with |α−1|."
        ),
    }

    # Summary table for window A
    print("H5.1 MAD(α) — Window A (GR energies, 6.00 decades)")
    print(f"  a={aA:.6e}  b={bA:.6e}  decades={math.log10(bA/aA):.4f}")
    print(f"{'alpha':>8} {'MAD_th':>12} {'MAD_MC':>12}  |α-1|")
    for r in results["window_A_GR6dec"]["rows"]:
        print(f"{r['alpha']:8.4f} {r['MAD_theory']:12.6f} {r['MAD_MC']:12.6f}  {abs(r['alpha']-1):.4f}")

    # Find min
    rowsA = results["window_A_GR6dec"]["rows"]
    best = min(rowsA, key=lambda r: r["MAD_theory"])
    print(f"\nMin MAD_theory on A: α={best['alpha']} MAD={best['MAD_theory']:.6e}")
    # Check monotonicity in |α-1| on the grid (rough)
    by_dist = sorted(rowsA, key=lambda r: (abs(r["alpha"] - 1.0), r["alpha"]))
    print("Sorted by |α−1| (first few):")
    for r in by_dist[:8]:
        print(f"  |α-1|={abs(r['alpha']-1):.4f} α={r['alpha']:.4f} MAD={r['MAD_theory']:.6f}")

    print("\nH5.1 MAD(α) — Window B (4.00 decades [1e3,1e7])")
    print(f"{'alpha':>8} {'MAD_th':>12} {'MAD_MC':>12}")
    for r in results["window_B_4dec"]["rows"]:
        print(f"{r['alpha']:8.4f} {r['MAD_theory']:12.6f} {r['MAD_MC']:12.6f}")

    # Spot-check E044: α=5/3 and α=1
    p53 = digit_probs_theory(aA, bA, 5/3)
    mad53 = mad_vs_benford(p53)
    p1 = digit_probs_theory(aA, bA, 1.0)
    mad1 = mad_vs_benford(p1)
    print(f"\nE044 spot-check Window A: α=5/3 MAD_th={mad53:.10f} (E044 reported 0.03231466)")
    print(f"  α=1 MAD_th={mad1:.3e} (E044 ~0)")
    print(f"  probs α=5/3: {[round(x,6) for x in p53]}")

    results["spotcheck_E044"] = {
        "alpha_5_3_MAD": mad53,
        "alpha_5_3_probs": [float(x) for x in p53],
        "alpha_1_MAD": mad1,
        "E044_gr_theory_MAD": 0.0323146613161083,
    }

    out_path = OUT / "h51_results.json"
    with out_path.open("w") as f:
        json.dump(results, f, indent=2)
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    main()
