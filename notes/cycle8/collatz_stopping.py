#!/usr/bin/env python3
"""Cycle 8 / T04: Collatz total stopping times vs random-walk heuristic.

Conventions
-----------
C(n)  = n/2 if even else 3n+1          # classical Collatz map
T(n)  = n/2 if even else (3n+1)//2     # accelerated 3x+1 map (Lagarias)

σ_C(n) = # of C-iterates to reach 1 (OEIS A006577; σ_C(1)=0)
σ_T(n) = # of T-iterates to reach 1 (Lagarias σ∞; σ_T(1)=0)

Heuristic (Lagarias, arXiv:2111.02635 §3.3): for T, fair-parity model gives
expected log-change per step (1/2)log(3/4) ≈ -0.14384, hence
E[σ_T(n)] ≈ 6.95212 * ln(n)   (natural log).

Under the same model, half of T-steps are odd and each odd T-step equals two
C-steps, so E[σ_C] ≈ (3/2)*6.95212*ln(n) ≈ 10.42818*ln(n).
"""
from __future__ import annotations
import json, math, time
from pathlib import Path
import numpy as np

OUT = Path(__file__).resolve().parent
PY = "/workspace/axiom-zero/.venv/bin/python"

# ---- constants from Lagarias overview (arXiv:2111.02635) ----
DRIFT = 0.5 * math.log(3 / 4)          # ≈ -0.143841036...
HEUR_T = -1.0 / DRIFT                  # ≈ 6.95212196...  (= 2/log(4/3))
HEUR_C = 1.5 * HEUR_T                  # ≈ 10.4281829... under fair T-parity

OEIS_A006577_HEAD = [
    0, 1, 7, 2, 5, 8, 16, 3, 19, 6, 14, 9, 9, 17, 17, 4, 12, 20, 20, 7,
    7, 15, 15, 10, 23, 10, 111, 18, 18, 18, 106, 5, 26, 13, 13, 21, 21, 21, 34, 8,
]


def sigma_C_all(N: int) -> np.ndarray:
    """Memoized total stopping times under C for n=0..N (index 0 unused; σ(1)=0).

    Walk until hitting a cached value; backfill the path. Values that climb above
    N are still tracked via a temporary path list (Python ints, unbounded).
    """
    sig = np.full(N + 1, -1, dtype=np.int32)
    sig[1] = 0
    for n in range(2, N + 1):
        if sig[n] >= 0:
            continue
        path = []
        x = n
        while True:
            if x <= N and sig[x] >= 0:
                base = int(sig[x])
                break
            path.append(x)
            if x % 2 == 0:
                x = x // 2
            else:
                x = 3 * x + 1
            # safety: Cap absurd excursions (should never hit for N<=1e7)
            if len(path) > 10_000_000:
                raise RuntimeError(f"runaway at start n={n}")
        # backfill
        for i, v in enumerate(reversed(path)):
            steps = base + 1 + i
            if v <= N:
                sig[v] = steps
    return sig


def sigma_T_from_C(sig_C: np.ndarray) -> np.ndarray:
    """Convert C-stopping to T-stopping by recounting along the C-path.

    Faster approach: recompute with T-memoization directly.
    """
    N = len(sig_C) - 1
    sig = np.full(N + 1, -1, dtype=np.int32)
    sig[1] = 0
    for n in range(2, N + 1):
        if sig[n] >= 0:
            continue
        path = []
        x = n
        while True:
            if x <= N and sig[x] >= 0:
                base = int(sig[x])
                break
            path.append(x)
            if x % 2 == 0:
                x = x // 2
            else:
                x = (3 * x + 1) // 2
            if len(path) > 10_000_000:
                raise RuntimeError(f"T-runaway at start n={n}")
        for i, v in enumerate(reversed(path)):
            steps = base + 1 + i
            if v <= N:
                sig[v] = steps
    return sig


def first_drop_time_C(N: int, sig_C: np.ndarray) -> np.ndarray:
    """Stopping time σ(n): least k>0 with C^k(n) < n (Terras). σ(1)=0 by convention."""
    st = np.zeros(N + 1, dtype=np.int32)
    for n in range(2, N + 1):
        x = n
        k = 0
        while True:
            k += 1
            if x % 2 == 0:
                x = x // 2
            else:
                x = 3 * x + 1
            if x < n:
                st[n] = k
                break
            if k > 100000:
                st[n] = -1
                break
    return st


def main():
    N = 10_000_000  # 1e7
    t0 = time.time()
    print(f"Computing σ_C for n=1..{N} ...", flush=True)
    sig_C = sigma_C_all(N)
    t1 = time.time()
    print(f"  done in {t1-t0:.2f}s; max σ_C = {int(sig_C[1:].max())} at n={int(sig_C[1:].argmax())+1}", flush=True)

    # OEIS sanity
    oeis_ok = all(int(sig_C[i]) == OEIS_A006577_HEAD[i - 1] for i in range(1, 41))
    # also check b-file if present
    bpath = OUT / "a006577_b.txt"
    b_checked = 0
    b_mismatches = []
    if bpath.exists():
        with bpath.open() as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split()
                if len(parts) < 2:
                    continue
                n, v = int(parts[0]), int(parts[1])
                if n > N:
                    break
                if int(sig_C[n]) != v:
                    b_mismatches.append((n, int(sig_C[n]), v))
                    if len(b_mismatches) > 10:
                        break
                b_checked += 1

    print(f"OEIS A006577 head 1..40 match: {oeis_ok}", flush=True)
    print(f"OEIS b-file checked={b_checked}, mismatches={len(b_mismatches)}", flush=True)

    print(f"Computing σ_T for n=1..{N} ...", flush=True)
    sig_T = sigma_T_from_C(sig_C)
    t2 = time.time()
    print(f"  done in {t2-t1:.2f}s; max σ_T = {int(sig_T[1:].max())} at n={int(sig_T[1:].argmax())+1}", flush=True)

    # Relation check: for each n, recount C-path odd-count vs σ_T
    # Independent: σ_C should equal σ_T + (# of odd intermediates on T-path before 1)
    # Spot-check on sample
    rng = np.random.default_rng(20261106)
    sample = rng.integers(2, N + 1, size=2000)
    rel_ok = 0
    for n in sample:
        # walk T, count steps and C-equivalent
        x = int(n)
        t_steps = 0
        c_steps = 0
        while x != 1:
            if x % 2 == 0:
                x = x // 2
                t_steps += 1
                c_steps += 1
            else:
                # T: (3x+1)/2 ; C: 3x+1 then /2  → 2 C-steps, 1 T-step
                # BUT if after (3x+1)/2 still need more — T only does one (3x+1)/2
                x = (3 * x + 1) // 2
                t_steps += 1
                c_steps += 2
        if t_steps == int(sig_T[n]) and c_steps == int(sig_C[n]):
            rel_ok += 1
    print(f"T↔C relation spot-check: {rel_ok}/{len(sample)}", flush=True)

    # First-drop (Terras stopping time): fraction with σ <= k for small k — density→1
    # Also: every n in 2..N reaches below itself (hence eventually 1 under induction + we computed σ_C)
    print("Computing first-drop times (fast: evens trivial; odds via walk)...", flush=True)
    first_drop = np.zeros(N + 1, dtype=np.int32)
    # Evens: C(n)=n/2 < n always for n>=2 → first-drop = 1
    first_drop[2:N+1:2] = 1
    # Odds: must apply 3n+1 then some /2 until < n
    for n in range(3, N + 1, 2):
        x = 3 * n + 1  # always even
        k = 1
        while x >= n:
            # x is even after 3n+1; keep dividing
            while x % 2 == 0:
                x //= 2
                k += 1
                if x < n:
                    break
            if x < n:
                break
            # odd and still >= n
            x = 3 * x + 1
            k += 1
        first_drop[n] = k
    t3 = time.time()
    print(f"  first-drop done in {t3-t2:.2f}s; all finite: {(first_drop[2:]>0).all()}", flush=True)

    # ---- Heuristic comparisons ----
    ns = np.arange(2, N + 1, dtype=np.float64)
    ln_n = np.log(ns)
    # avoid n=1

    def summarize(label, sig, heur_const):
        s = sig[2 : N + 1].astype(np.float64)
        ratio = s / ln_n
        # overall mean ratio
        mean_ratio = float(ratio.mean())
        # mean σ vs mean heur
        mean_sig = float(s.mean())
        mean_heur = float((heur_const * ln_n).mean())
        # by decade bands
        bands = {}
        for a, b in [(10, 100), (100, 1000), (10**3, 10**4), (10**4, 10**5),
                     (10**5, 10**6), (10**6, 10**7)]:
            if b > N:
                b = N + 1
            if a >= N:
                continue
            m = (ns >= a) & (ns < b)
            if not m.any():
                continue
            r = ratio[m]
            bands[f"[{a},{b})"] = {
                "count": int(m.sum()),
                "mean_sigma": float(s[m].mean()),
                "mean_heur": float((heur_const * ln_n[m]).mean()),
                "mean_ratio": float(r.mean()),
                "median_ratio": float(np.median(r)),
                "std_ratio": float(r.std()),
                "p10_ratio": float(np.percentile(r, 10)),
                "p90_ratio": float(np.percentile(r, 90)),
            }
        # OLS: σ ~ c * ln(n)  (through origin optional; free intercept)
        # fit σ = a + b ln n
        X = np.column_stack([np.ones_like(ln_n), ln_n])
        # subsample for large N speed: use every k-th
        step = max(1, N // 2_000_000)
        idx = slice(None, None, step)
        coef, *_ = np.linalg.lstsq(X[idx], s[idx], rcond=None)
        # also constrained through ~0: mean(σ/ln n)
        return {
            "label": label,
            "heur_const": heur_const,
            "mean_sigma": mean_sig,
            "mean_heur": mean_heur,
            "mean_ratio_sigma_over_ln": mean_ratio,
            "median_ratio": float(np.median(ratio)),
            "ols_intercept": float(coef[0]),
            "ols_slope": float(coef[1]),
            "bands": bands,
            "max_sigma": int(s.max()),
            "argmax_n": int(ns[np.argmax(s)]),
        }

    sum_T = summarize("sigma_T (Lagarias σ∞)", sig_T, HEUR_T)
    sum_C = summarize("sigma_C (OEIS A006577)", sig_C, HEUR_C)

    # Known record check: max A006577 for n < 1e7
    # Also compare σ_T max
    # Fraction of n with first-drop = 1 (even): should be ~1/2
    fd = first_drop[2:]
    frac_fd1 = float((fd == 1).mean())
    # Terras: density of stopping time exists; P(σ=1)=1/2, etc.

    # Residual structure: mean ratio by residue class mod 8
    mod_stats = {}
    for m in range(8):
        mask = (ns.astype(int) % 8) == m
        if not mask.any():
            continue
        mod_stats[m] = {
            "mean_ratio_T": float((sig_T[2:][mask].astype(float) / ln_n[mask]).mean()),
            "mean_ratio_C": float((sig_C[2:][mask].astype(float) / ln_n[mask]).mean()),
            "count": int(mask.sum()),
        }

    # Local clustering: in windows of 100 near N, how many distinct σ_C values?
    cluster = {}
    for center in [10**3, 10**4, 10**5, 10**6, 10**7 - 50]:
        lo = max(2, center - 50)
        hi = min(N, center + 49)
        vals = sig_C[lo : hi + 1]
        cluster[center] = {
            "window": [lo, hi],
            "n_distinct_sigma_C": int(len(set(vals.tolist()))),
            "values_sorted": sorted(set(int(v) for v in vals)),
        }

    results = {
        "N": N,
        "runtime_sec": {
            "sigma_C": t1 - t0,
            "sigma_T": t2 - t1,
            "first_drop": t3 - t2,
            "total": time.time() - t0,
        },
        "constants": {
            "drift_per_T_step": DRIFT,
            "HEUR_T": HEUR_T,
            "HEUR_C_from_fair_parity": HEUR_C,
            "Lagarias_quoted_6.95212": 6.95212,
        },
        "oeis_head_match": oeis_ok,
        "oeis_bfile_checked": b_checked,
        "oeis_bfile_mismatches": b_mismatches[:10],
        "TC_relation_spotcheck": f"{rel_ok}/{len(sample)}",
        "all_reach_1": bool((sig_C[1:] >= 0).all()),
        "all_first_drop_finite": bool((first_drop[2:] > 0).all()),
        "frac_first_drop_eq_1": frac_fd1,
        "sigma_T_summary": sum_T,
        "sigma_C_summary": sum_C,
        "mod8_mean_ratio": mod_stats,
        "local_sigma_clusters": cluster,
    }

    out_json = OUT / "results.json"
    out_json.write_text(json.dumps(results, indent=2))
    # human-readable
    lines = []
    lines.append(f"N={N}")
    lines.append(f"HEUR_T={HEUR_T:.10f}  HEUR_C={HEUR_C:.10f}  drift={DRIFT:.10f}")
    lines.append(f"OEIS head match={oeis_ok}; b-file checked={b_checked} mismatches={len(b_mismatches)}")
    lines.append(f"T↔C spot-check {rel_ok}/{len(sample)}; all reach 1: {results['all_reach_1']}")
    lines.append(f"frac first-drop=1: {frac_fd1:.6f} (heuristic 0.5)")
    for summ in (sum_T, sum_C):
        lines.append(f"\n=== {summ['label']} ===")
        lines.append(f"  mean σ={summ['mean_sigma']:.4f}  mean heur={summ['mean_heur']:.4f}")
        lines.append(f"  mean(σ/ln n)={summ['mean_ratio_sigma_over_ln']:.6f}  (heur {summ['heur_const']:.6f})")
        lines.append(f"  median ratio={summ['median_ratio']:.6f}")
        lines.append(f"  OLS: σ ≈ {summ['ols_intercept']:.3f} + {summ['ols_slope']:.6f} ln n  (heur slope {summ['heur_const']:.6f})")
        lines.append(f"  max σ={summ['max_sigma']} at n={summ['argmax_n']}")
        for k, v in summ["bands"].items():
            lines.append(
                f"  {k}: mean_ratio={v['mean_ratio']:.5f} med={v['median_ratio']:.5f} "
                f"std={v['std_ratio']:.5f} p10={v['p10_ratio']:.5f} p90={v['p90_ratio']:.5f} "
                f"mean_σ={v['mean_sigma']:.2f} vs heur {v['mean_heur']:.2f}"
            )
    lines.append("\n=== mod 8 mean(σ_T / ln n) ===")
    for m, v in mod_stats.items():
        lines.append(f"  n≡{m} (mod 8): ratio_T={v['mean_ratio_T']:.5f} ratio_C={v['mean_ratio_C']:.5f} n={v['count']}")
    lines.append("\n=== local distinct σ_C in ±50 windows ===")
    for c, v in cluster.items():
        lines.append(f"  center {c}: {v['n_distinct_sigma_C']} distinct; values={v['values_sorted'][:20]}{'...' if len(v['values_sorted'])>20 else ''}")
    text = "\n".join(lines) + "\n"
    (OUT / "results.out").write_text(text)
    print(text)
    print(f"Wrote {out_json} and results.out; total {time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()
