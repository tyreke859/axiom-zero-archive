#!/usr/bin/env python3
"""H5.3: Does randomly rescaling each CODATA constant by 10^K
(K drawn from a wide integer range) move the collection toward Benford?

Original (E044): N=355, MAD=0.017216 FAIL.

Tests:
  1. Random: for each constant independently, K ~ Unif{-Kmax..Kmax}; several seeds.
  2. Deterministic mixture: stack each constant once at each K in a fixed set
     (e.g. K=-6..6) → N = 355 * n_K.
  3. Control: same K for ALL constants (pure global scale) — should NOT change
     first digits at all when K integer (10^K just shifts exponent).
"""
from __future__ import annotations
import json, math, re
from pathlib import Path
import numpy as np
from scipy import stats

OUT = Path(__file__).resolve().parent
CYCLE6 = OUT.parent / "cycle6"
DIGITS = np.arange(1, 10)
P_BENFORD = np.log10(1.0 + 1.0 / DIGITS)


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


def summarize(values):
    digits = [d for v in values if (d := first_digit(v)) is not None]
    n = len(digits)
    counts = np.bincount(digits, minlength=10)[1:10].astype(float)
    obs = counts / n
    expected = n * P_BENFORD
    chi2 = float(np.sum((counts - expected) ** 2 / expected))
    p = float(1 - stats.chi2.cdf(chi2, 8))
    mad = float(np.mean(np.abs(obs - P_BENFORD)))
    return {
        "N": n,
        "MAD": mad,
        "chi2": chi2,
        "p_chi2": p,
        "counts": counts.astype(int).tolist(),
        "obs_props": [float(x) for x in obs],
        "decision": ("PASS" if mad <= 0.012 else ("MARGINAL" if mad <= 0.015 else "FAIL")),
    }


def load_codata():
    """Parse allascii.txt the same way as cycle6/benford_test.py (incl. negatives via abs)."""
    text = (CYCLE6 / "allascii.txt").read_text().splitlines()
    vals, labels = [], []
    started = False
    for line in text:
        if set(line.strip()) == {"-"} and len(line.strip()) > 20:
            started = True
            continue
        if not started or len(line) < 65:
            continue
        qty = line[:60].rstrip()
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
        if not np.isfinite(val) or val == 0:
            continue
        vals.append(val)
        labels.append(qty)
    return np.asarray(vals, dtype=float), labels


def main():
    vals, labels = load_codata()
    assert len(vals) == 355, f"expected 355, got {len(vals)}"
    # sanity from E044
    assert abs(abs(vals[0]) - 7294.29954171) < 1e-6 or abs(vals[0] - 7294.29954171) < 1e-6

    base = summarize(vals)
    print("Original CODATA |value|:")
    print(f"  N={base['N']} MAD={base['MAD']:.6f} decision={base['decision']} "
          f"χ²={base['chi2']:.4f} p={base['p_chi2']:.4f}")
    print(f"  counts={base['counts']}")
    # Match E044
    print(f"  E044 reference MAD=0.017216 counts=[126,65,32,29,30,25,11,18,19]")

    # Control: global integer scale (all same K) — first digits unchanged
    ctrl = summarize(vals * (10 ** 3))
    print(f"\nControl global ×10^3: MAD={ctrl['MAD']:.6f} (should equal original)")

    # Random independent K per constant
    Kmax = 6
    seeds = [20261106 + i for i in range(20)]
    random_runs = []
    for seed in seeds:
        rng = np.random.default_rng(seed)
        K = rng.integers(-Kmax, Kmax + 1, size=len(vals))
        scaled = vals * (10.0 ** K)
        r = summarize(scaled)
        r["seed"] = seed
        r["K_mean"] = float(K.mean())
        r["K_min"] = int(K.min())
        r["K_max"] = int(K.max())
        random_runs.append(r)
        print(f"  seed={seed} MAD={r['MAD']:.6f} {r['decision']} χ²p={r['p_chi2']:.4f}")

    mads = np.array([r["MAD"] for r in random_runs])
    print(f"\nRandom K∈[−{Kmax},{Kmax}] over {len(seeds)} seeds:")
    print(f"  MAD mean={mads.mean():.6f} median={np.median(mads):.6f} "
          f"min={mads.min():.6f} max={mads.max():.6f} std={mads.std():.6f}")
    print(f"  frac MAD < original ({base['MAD']:.6f}): {(mads < base['MAD']).mean():.2f}")
    print(f"  frac PASS (≤0.012): {(mads <= 0.012).mean():.2f}")
    print(f"  frac MARGINAL-or-better (≤0.015): {(mads <= 0.015).mean():.2f}")

    # Wider random range
    Kmax2 = 12
    seeds2 = [30261106 + i for i in range(20)]
    random_runs2 = []
    for seed in seeds2:
        rng = np.random.default_rng(seed)
        K = rng.integers(-Kmax2, Kmax2 + 1, size=len(vals))
        r = summarize(vals * (10.0 ** K))
        r["seed"] = seed
        random_runs2.append(r)
    mads2 = np.array([r["MAD"] for r in random_runs2])
    print(f"\nRandom K∈[−{Kmax2},{Kmax2}] over {len(seeds2)} seeds:")
    print(f"  MAD mean={mads2.mean():.6f} median={np.median(mads2):.6f} "
          f"min={mads2.min():.6f} max={mads2.max():.6f}")
    print(f"  frac MAD < original: {(mads2 < base['MAD']).mean():.2f}")
    print(f"  frac PASS (≤0.012): {(mads2 <= 0.012).mean():.2f}")

    # Deterministic mixture: each constant at each K in range
    for Kset_name, Kset in [
        ("K=-6..6", list(range(-6, 7))),
        ("K=-3..3", list(range(-3, 4))),
        ("K=-12..12", list(range(-12, 13))),
        ("K=0 only (baseline)", [0]),
    ]:
        stacked = np.concatenate([vals * (10.0 ** K) for K in Kset])
        r = summarize(stacked)
        print(f"\nDeterministic mixture {Kset_name}: N={r['N']} MAD={r['MAD']:.6f} "
              f"{r['decision']} χ²={r['chi2']:.2f} p={r['p_chi2']:.4g}")
        print(f"  counts={r['counts']}")

    # Also: Hill-style — random continuous scale factor (not just 10^K)
    # Multiply by 10^U, U~Unif(-6,6) continuous → should approach Benford if mixture works
    cont_runs = []
    for seed in [40261106 + i for i in range(10)]:
        rng = np.random.default_rng(seed)
        U = rng.uniform(-6, 6, size=len(vals))
        r = summarize(vals * (10.0 ** U))
        r["seed"] = seed
        cont_runs.append(r)
    mads_c = np.array([r["MAD"] for r in cont_runs])
    print(f"\nContinuous U~Unif(-6,6) rescale (10^U), 10 seeds:")
    print(f"  MAD mean={mads_c.mean():.6f} min={mads_c.min():.6f} max={mads_c.max():.6f}")
    print(f"  frac PASS: {(mads_c <= 0.012).mean():.2f}")

    results = {
        "original": base,
        "E044_MAD": 0.017216020506858002,
        "control_global_x1e3": ctrl,
        "random_K_pm6": {
            "Kmax": Kmax,
            "n_seeds": len(seeds),
            "MAD_mean": float(mads.mean()),
            "MAD_median": float(np.median(mads)),
            "MAD_min": float(mads.min()),
            "MAD_max": float(mads.max()),
            "MAD_std": float(mads.std()),
            "frac_below_original": float((mads < base["MAD"]).mean()),
            "frac_PASS": float((mads <= 0.012).mean()),
            "frac_MARGINAL_or_better": float((mads <= 0.015).mean()),
            "runs": random_runs,
        },
        "random_K_pm12": {
            "Kmax": Kmax2,
            "n_seeds": len(seeds2),
            "MAD_mean": float(mads2.mean()),
            "MAD_median": float(np.median(mads2)),
            "MAD_min": float(mads2.min()),
            "MAD_max": float(mads2.max()),
            "frac_below_original": float((mads2 < base["MAD"]).mean()),
            "frac_PASS": float((mads2 <= 0.012).mean()),
            "runs": [{"seed": r["seed"], "MAD": r["MAD"], "decision": r["decision"],
                       "chi2": r["chi2"], "p_chi2": r["p_chi2"]} for r in random_runs2],
        },
        "deterministic_mixtures": {},
        "continuous_U_pm6": {
            "MAD_mean": float(mads_c.mean()),
            "MAD_min": float(mads_c.min()),
            "MAD_max": float(mads_c.max()),
            "frac_PASS": float((mads_c <= 0.012).mean()),
            "runs": [{"seed": r["seed"], "MAD": r["MAD"], "decision": r["decision"]}
                     for r in cont_runs],
        },
        "n_constants": int(len(vals)),
        "labels_sample": labels[:5],
    }
    # recompute det mixtures into dict
    for Kset_name, Kset in [
        ("K_-6_to_6", list(range(-6, 7))),
        ("K_-3_to_3", list(range(-3, 4))),
        ("K_-12_to_12", list(range(-12, 13))),
        ("K_0_only", [0]),
    ]:
        stacked = np.concatenate([vals * (10.0 ** K) for K in Kset])
        results["deterministic_mixtures"][Kset_name] = summarize(stacked)

    out_path = OUT / "h53_results.json"
    with out_path.open("w") as f:
        json.dump(results, f, indent=2)
    print(f"\nWrote {out_path}")


if __name__ == "__main__":
    main()
