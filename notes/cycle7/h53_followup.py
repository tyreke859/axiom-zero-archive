#!/usr/bin/env python3
"""H5.3 follow-up: (i) confirm integer 10^K leaves every first digit unchanged;
(ii) continuous 10^U mixture distribution of MAD; (iii) bootstrap null MAD at N=355;
(iv) non-decade unit factors (e.g. random log-uniform multipliers not power-of-10).
"""
from __future__ import annotations
import json, math, re
from pathlib import Path
import numpy as np
from scipy import stats

OUT = Path(__file__).resolve().parent
CYCLE6 = OUT.parent / "cycle6"
P_BENFORD = np.log10(1.0 + 1.0 / np.arange(1, 10))


def first_digit(x):
    if not np.isfinite(x) or x == 0:
        return None
    ax = abs(float(x))
    exp = math.floor(math.log10(ax))
    mant = ax / (10.0 ** exp)
    d = int(mant)
    if d < 1:
        d = int(ax / (10.0 ** (exp - 1)))
    elif d > 9:
        d = int(ax / (10.0 ** (exp + 1)))
    return d if 1 <= d <= 9 else None


def digits_of(values):
    return np.array([first_digit(v) for v in values])


def mad_from_digits(digs):
    digs = digs[digs != None].astype(int)
    n = len(digs)
    counts = np.bincount(digs, minlength=10)[1:10].astype(float)
    obs = counts / n
    mad = float(np.mean(np.abs(obs - P_BENFORD)))
    chi2 = float(np.sum((counts - n * P_BENFORD) ** 2 / (n * P_BENFORD)))
    p = float(1 - stats.chi2.cdf(chi2, 8))
    return mad, chi2, p, counts.astype(int).tolist(), n


def load_codata():
    text = (CYCLE6 / "allascii.txt").read_text().splitlines()
    vals = []
    started = False
    for line in text:
        if set(line.strip()) == {"-"} and len(line.strip()) > 20:
            started = True
            continue
        if not started or len(line) < 65:
            continue
        rest = line[60:]
        vm = re.match(
            r"([-+]?[0-9][0-9 ]*(?:\.[0-9 ]*)?(?:\.\.\.)?(?:\s*e[+-]?\s*[0-9]+)?)",
            rest,
        )
        if not vm:
            continue
        parts = vm.group(1)
        if "..." in parts:
            before = parts.split("...")[0]
            em = re.search(r"e[+-]?\s*[0-9]+", parts, flags=re.I)
            cleaned = re.sub(r"\s+", "", before)
            if em:
                cleaned += re.sub(r"\s+", "", em.group(0))
        else:
            cleaned = re.sub(r"\s+", "", parts)
        cleaned = cleaned.replace("E", "e")
        try:
            val = float(cleaned)
        except ValueError:
            continue
        if np.isfinite(val) and val != 0:
            vals.append(val)
    return np.asarray(vals, dtype=float)


def main():
    vals = load_codata()
    assert len(vals) == 355
    base_d = digits_of(np.abs(vals))
    base_mad, base_chi2, base_p, base_c, base_n = mad_from_digits(base_d)
    print(f"Base: N={base_n} MAD={base_mad:.10f} counts={base_c}")

    # (i) Integer K: digit-by-digit identity
    rng = np.random.default_rng(7)
    K = rng.integers(-20, 21, size=len(vals))
    scaled = np.abs(vals) * (10.0 ** K)
    d_scaled = digits_of(scaled)
    n_same = int(np.sum(base_d == d_scaled))
    n_diff = int(np.sum(base_d != d_scaled))
    # also check for overflow/underflow to 0/inf
    n_bad = int(np.sum(~np.isfinite(scaled) | (scaled == 0)))
    print(f"Integer random K∈[-20,20]: digits identical {n_same}/{len(vals)}; "
          f"different {n_diff}; nonfinite/zero {n_bad}")
    mad_i, _, _, c_i, _ = mad_from_digits(d_scaled)
    print(f"  MAD after={mad_i:.10f} counts={c_i}")

    # Extreme K that might overflow float
    K_ext = np.where(rng.random(len(vals)) < 0.5, 300, -300)
    scaled_ext = np.abs(vals) * (10.0 ** K_ext.astype(float))
    n_bad_ext = int(np.sum(~np.isfinite(scaled_ext) | (scaled_ext == 0)))
    print(f"Extreme |K|=300: nonfinite/zero={n_bad_ext}/{len(vals)} "
          f"(float64 overflow risk)")

    # (ii) Continuous U~Unif(-W,W): many seeds
    results_cont = {}
    for W in [1, 3, 6, 12]:
        mads = []
        for seed in range(200):
            rng = np.random.default_rng(5000 + W * 1000 + seed)
            U = rng.uniform(-W, W, size=len(vals))
            mad, _, _, _, _ = mad_from_digits(digits_of(np.abs(vals) * (10.0 ** U)))
            mads.append(mad)
        mads = np.asarray(mads)
        results_cont[f"W={W}"] = {
            "n_seeds": 200,
            "MAD_mean": float(mads.mean()),
            "MAD_median": float(np.median(mads)),
            "MAD_std": float(mads.std()),
            "MAD_min": float(mads.min()),
            "MAD_max": float(mads.max()),
            "frac_below_base": float((mads < base_mad).mean()),
            "frac_PASS_0.012": float((mads <= 0.012).mean()),
            "frac_le_0.015": float((mads <= 0.015).mean()),
            "p05": float(np.percentile(mads, 5)),
            "p95": float(np.percentile(mads, 95)),
        }
        r = results_cont[f"W={W}"]
        print(f"Continuous U~Unif(-{W},{W}), 200 seeds: "
              f"MAD mean={r['MAD_mean']:.6f} med={r['MAD_median']:.6f} "
              f"[{r['MAD_min']:.6f},{r['MAD_max']:.6f}] "
              f"frac<base={r['frac_below_base']:.3f} PASS={r['frac_PASS_0.012']:.3f}")

    # (iii) Bootstrap null: draw N=355 from exact Benford, MAD distribution
    rng = np.random.default_rng(20261106)
    null_mads = []
    for _ in range(5000):
        digs = rng.choice(np.arange(1, 10), size=355, p=P_BENFORD)
        mad, _, _, _, _ = mad_from_digits(digs)
        null_mads.append(mad)
    null_mads = np.asarray(null_mads)
    print(f"\nNull Benford bootstrap N=355, 5000 draws:")
    print(f"  mean MAD={null_mads.mean():.6f} med={np.median(null_mads):.6f} "
          f"p95={np.percentile(null_mads,95):.6f}")
    print(f"  frac null MAD ≥ base {base_mad:.6f}: {(null_mads >= base_mad).mean():.4f}")

    # (iv) Random positive multiplier from log-uniform decades (same as continuous)
    # and from a set of common unit-conversion factors that are NOT powers of 10
    UNIT_FACTORS = np.array([
        0.3048,      # ft → m
        0.0254,      # inch → m
        1609.344,    # mile → m
        0.45359237,  # lb → kg
        4.184,       # cal → J
        1.602176634e-19,  # eV → J (exact CODATA-related)
        101325.0,    # atm → Pa
        133.322,     # torr → Pa
        0.001,       # L → m^3  (IS power of 10 — include for contrast)
        1000.0,      # t → kg   (IS power of 10)
        math.pi,
        math.e,
        1 / 60.0,    # min → s? wait hour pieces
        3600.0,
        86400.0,
        365.25 * 86400.0,  # year → s
    ])
    # For each constant, pick a random unit factor; report MAD over seeds
    mads_u = []
    for seed in range(200):
        rng = np.random.default_rng(9000 + seed)
        fac = rng.choice(UNIT_FACTORS, size=len(vals))
        mad, _, _, _, _ = mad_from_digits(digits_of(np.abs(vals) * fac))
        mads_u.append(mad)
    mads_u = np.asarray(mads_u)
    print(f"\nRandom choice from {len(UNIT_FACTORS)} unit-conversion factors, 200 seeds:")
    print(f"  MAD mean={mads_u.mean():.6f} med={np.median(mads_u):.6f} "
          f"[{mads_u.min():.6f},{mads_u.max():.6f}] "
          f"frac<base={(mads_u < base_mad).mean():.3f} PASS={(mads_u <= 0.012).mean():.3f}")

    # Deterministic: each constant × each non-decade factor (exclude pure 10^K)
    non_decade = UNIT_FACTORS[np.array([abs(math.log10(f)) % 1 > 1e-12 for f in UNIT_FACTORS])]
    stacked = np.concatenate([np.abs(vals) * f for f in non_decade])
    mad_s, chi2_s, p_s, c_s, n_s = mad_from_digits(digits_of(stacked))
    print(f"Deterministic stack × {len(non_decade)} non-decade factors: "
          f"N={n_s} MAD={mad_s:.6f} χ²p={p_s:.4g} counts={c_s}")

    out = {
        "base": {"MAD": base_mad, "counts": base_c, "N": base_n},
        "integer_K_identity": {"n_same": n_same, "n_diff": n_diff, "MAD": mad_i},
        "continuous": results_cont,
        "null_bootstrap_N355": {
            "mean": float(null_mads.mean()),
            "median": float(np.median(null_mads)),
            "p95": float(np.percentile(null_mads, 95)),
            "frac_ge_base": float((null_mads >= base_mad).mean()),
            "n_draws": 5000,
        },
        "unit_factor_random": {
            "MAD_mean": float(mads_u.mean()),
            "MAD_median": float(np.median(mads_u)),
            "MAD_min": float(mads_u.min()),
            "MAD_max": float(mads_u.max()),
            "frac_below_base": float((mads_u < base_mad).mean()),
            "frac_PASS": float((mads_u <= 0.012).mean()),
            "n_factors": len(UNIT_FACTORS),
        },
        "unit_factor_stack_non_decade": {
            "n_factors": int(len(non_decade)),
            "N": n_s, "MAD": mad_s, "chi2": chi2_s, "p_chi2": p_s, "counts": c_s,
        },
    }
    path = OUT / "h53_followup.json"
    with path.open("w") as f:
        json.dump(out, f, indent=2)
    print(f"\nWrote {path}")


if __name__ == "__main__":
    main()
