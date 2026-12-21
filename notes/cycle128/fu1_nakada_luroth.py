#!/usr/bin/env python3
"""FU-1 (H45.8 full follow-up): Nakada alpha-continued fractions & Luroth map."""
import math, random
from decimal import Decimal, getcontext
import numpy as np

getcontext().prec = 650

def metrics_seq(arr):
    """Compute S_inc, z_S, tau_rev, z_tau, J10, z_J for a 1D numeric sequence."""
    a = np.asarray(arr, dtype=np.float64)
    n = len(a) - 1
    diff = a[1:] - a[:-1]
    n_pos = int(np.sum(diff > 0))
    n_neg = int(np.sum(diff < 0))
    n_nz = n_pos + n_neg
    S = (n_pos - n_neg) / (2.0 * n) if n > 0 else 0.0
    z_S = (n_pos - n_neg) / math.sqrt(n_nz) if n_nz > 0 else 0.0

    # tau_rev on consecutive pairs: rank-based or sign of (a[t+1]-a[t]) vs (a[t+2]-a[t+1])?
    # Standard E160-E165 metrics:
    # S_inc = (P(x_{t+1} > x_t) - P(x_{t+1} < x_t)) / 2
    # tau_rev: correlation / sign asymmetry of rank(x_{t+1}) - rank(x_t) across tiers,
    # and J10: 3-tier cyclic current (low=0, mid=1, high=2) = (N01+N12+N20) - (N10+N21+N02)
    # Using exact frequency-rank tiers (tertiles of value or rank)
    # Wait: for discrete positive integers a_n (1, 2, 3+): tier 0 = (a==1), tier 1 = (a==2), tier 2 = (a>=3)
    # For general seq, use 33/67 percentiles
    uniq = np.unique(a)
    if len(uniq) >= 3 and np.all(a == np.floor(a)) and np.min(a) >= 1:
        t = np.where(a == np.min(a), 0, np.where(a == np.min(a) + 1, 1, 2))
    else:
        q1, q2 = np.percentile(a, [33.333, 66.667])
        t = np.where(a <= q1, 0, np.where(a <= q2, 1, 2))
    t0, t1 = t[:-1], t[1:]
    c = np.zeros((3, 3), dtype=np.int64)
    np.add.at(c, (t0, t1), 1)
    cyc_fwd = int(c[0, 1] + c[1, 2] + c[2, 0])
    cyc_bwd = int(c[1, 0] + c[2, 1] + c[0, 2])
    J10 = cyc_fwd - cyc_bwd
    z_J = J10 / math.sqrt(cyc_fwd + cyc_bwd) if (cyc_fwd + cyc_bwd) > 0 else 0.0

    # KL entropy production on top-K integer states (1..8, 9+)
    if np.all(a == np.floor(a)) and np.min(a) >= 1:
        K = 8
        st = np.minimum(a.astype(np.int64) - int(np.min(a)), K - 1)
        M = np.zeros((K, K), dtype=np.int64)
        np.add.at(M, (st[:-1], st[1:]), 1)
        # Chi-square / G-test of symmetry: sum_{i<j} (M_ij - M_ji)^2 / (M_ij + M_ji)
        chi2 = 0.0
        df = 0
        kl = 0.0
        tot = float(M.sum())
        for i in range(K):
            for j in range(i + 1, K):
                s = M[i, j] + M[j, i]
                if s >= 10:
                    chi2 += (M[i, j] - M[j, i]) ** 2 / s
                    df += 1
                if M[i, j] > 0 and M[j, i] > 0:
                    pij, pji = M[i, j] / tot, M[j, i] / tot
                    kl += (pij - pji) * math.log(pij / pji)
        # Also report max pairwise |z|
        max_z = 0.0
        max_pair = None
        for i in range(K):
            for j in range(i + 1, K):
                s = M[i, j] + M[j, i]
                if s >= 20:
                    zp = (M[i, j] - M[j, i]) / math.sqrt(s)
                    if abs(zp) > abs(max_z):
                        max_z = zp
                        max_pair = (i + int(np.min(a)), j + int(np.min(a)), int(M[i, j]), int(M[j, i]))
        return dict(n=n, S=S, z_S=z_S, J10=J10, z_J=z_J, chi2=chi2, df=df, kl=kl, max_z=max_z, max_pair=max_pair)
    return dict(n=n, S=S, z_S=z_S, J10=J10, z_J=z_J)

def run_nakada(alpha_val, n_seeds=200, n_steps=500):
    rng = random.Random(128001)
    alpha = Decimal(str(alpha_val))
    one_minus_alpha = Decimal(1) - alpha
    xs_all, as_all, ds_all = [], [], []
    # Burn-in 30 steps
    for s in range(n_seeds):
        # Generate random 600-digit Decimal in (alpha-1, alpha)
        digits = "".join(str(rng.randint(0, 9)) for _ in range(600))
        u = Decimal("0." + digits)
        x = (alpha - Decimal(1)) + u
        if x == 0:
            x = Decimal("0.123456789")
        for _ in range(30):
            ax = abs(x)
            inv = Decimal(1) / ax
            a = int((inv + one_minus_alpha).to_integral_value(rounding="ROUND_FLOOR"))
            x = inv - Decimal(a)
            if x == 0:
                break
        xs, a_s, d_s = [], [], []
        for _ in range(n_steps):
            if x == 0:
                break
            sgn = 1 if x > 0 else -1
            ax = abs(x)
            inv = Decimal(1) / ax
            a = int((inv + one_minus_alpha).to_integral_value(rounding="ROUND_FLOOR"))
            xs.append(float(x))
            a_s.append(a)
            d_s.append(sgn * a)
            x = inv - Decimal(a)
        xs_all.append(xs)
        as_all.append(a_s)
        ds_all.append(d_s)
    # Concatenate transitions without crossing seed boundaries by computing transition counts across seeds
    # Actually simple trick: compute per-seed counts and sum!
    # For metrics_seq, let's do exact per-seed transition aggregation
    def agg_int(seqs):
        n_pos = n_neg = n_tot = 0
        # find min
        mn = min(min(s) for s in seqs)
        # 3-tier
        c = np.zeros((3, 3), dtype=np.int64)
        K = 8
        M = np.zeros((K, K), dtype=np.int64)
        for s in seqs:
            a = np.asarray(s, dtype=np.int64)
            d = a[1:] - a[:-1]
            n_pos += int(np.sum(d > 0))
            n_neg += int(np.sum(d < 0))
            n_tot += len(d)
            t = np.where(a == mn, 0, np.where(a == mn + 1, 1, 2))
            np.add.at(c, (t[:-1], t[1:]), 1)
            st = np.minimum(a - mn, K - 1)
            np.add.at(M, (st[:-1], st[1:]), 1)
        S = (n_pos - n_neg) / (2.0 * n_tot)
        z_S = (n_pos - n_neg) / math.sqrt(n_pos + n_neg)
        cf = int(c[0, 1] + c[1, 2] + c[2, 0])
        cb = int(c[1, 0] + c[2, 1] + c[0, 2])
        J10 = cf - cb
        z_J = J10 / math.sqrt(cf + cb) if (cf + cb) > 0 else 0.0
        chi2 = 0.0; df = 0; kl = 0.0; tot = float(M.sum())
        max_z = 0.0; max_pair = None
        for i in range(K):
            for j in range(i + 1, K):
                sm = M[i, j] + M[j, i]
                if sm >= 10:
                    chi2 += (M[i, j] - M[j, i]) ** 2 / sm
                    df += 1
                if M[i, j] > 0 and M[j, i] > 0:
                    pij, pji = M[i, j] / tot, M[j, i] / tot
                    kl += (pij - pji) * math.log(pij / pji)
                if sm >= 20:
                    zp = (M[i, j] - M[j, i]) / math.sqrt(sm)
                    if abs(zp) > abs(max_z):
                        max_z = zp
                        max_pair = (i + mn, j + mn, int(M[i, j]), int(M[j, i]))
        return dict(n=n_tot, S=S, z_S=z_S, J10=J10, z_J=z_J, chi2=chi2, df=df, kl=kl, max_z=max_z, max_pair=max_pair)

    def agg_float(seqs):
        n_pos = n_neg = n_tot = 0
        for s in seqs:
            a = np.asarray(s, dtype=np.float64)
            d = a[1:] - a[:-1]
            n_pos += int(np.sum(d > 0))
            n_neg += int(np.sum(d < 0))
            n_tot += len(d)
        S = (n_pos - n_neg) / (2.0 * n_tot)
        z_S = (n_pos - n_neg) / math.sqrt(n_pos + n_neg)
        return dict(n=n_tot, S=S, z_S=z_S)

    return agg_float(xs_all), agg_int(as_all), agg_float(ds_all)

print("=== NAKADA ALPHA-CONTINUED FRACTIONS (200 seeds x 500 steps = 100,000, prec=650) ===")
for alpha in [0.5, 0.6180339887498949, 0.75, 0.85, 0.95, 1.0]:
    rx, ra, rd = run_nakada(alpha)
    print(f"alpha={alpha:8.4f} | x: S={rx['S']:+.5f} (z={rx['z_S']:+6.2f}) | "
          f"a_n: S={ra['S']:+.5f} (z={ra['z_S']:+6.2f}) J10={ra['J10']:+6d} (z={ra['z_J']:+6.2f}) "
          f"chi2={ra['chi2']:7.1f} (df={ra['df']}) KL={ra['kl']:.6f} max_pair={ra['max_pair']} (z={ra['max_z']:+.2f}) | "
          f"d_n: S={rd['S']:+.5f} (z={rd['z_S']:+6.2f})")

# Luroth map: T_L(x) = a(a-1)x - (a-1), where a = floor(1/x) + 1 >= 2
# Exact analytical P(x_{n+1} > x_n) = sum_{k=3}^inf (k-2) / ((k-1)*(k^2 - k - 1))
exact_p = sum((k - 2) / ((k - 1) * (k * k - k - 1)) for k in range(3, 500000))
exact_S = exact_p - 0.5  # since P(x_{n+1} == x_n) = 0, (p - (1-p))/2 = p - 0.5
print(f"\n=== LUROTH MAP (Analytical vs 200 seeds x 500 steps = 100,000, prec=650) ===")
print(f"Analytical: P(x_{{n+1}} > x_n) = {exact_p:.8f}, S_inc(x) = {exact_S:+.8f}")

rng = random.Random(128002)
l_xs, l_as = [], []
for s in range(200):
    digits = "".join(str(rng.randint(0, 9)) for _ in range(600))
    x = Decimal("0." + digits)
    if x == 0:
        x = Decimal("0.314159")
    xs, a_s = [], []
    for _ in range(500):
        if x <= 0:
            break
        a = int((Decimal(1) / x).to_integral_value(rounding="ROUND_FLOOR")) + 1
        xs.append(float(x))
        a_s.append(a)
        x = Decimal(a * (a - 1)) * x - Decimal(a - 1)
    l_xs.append(xs)
    l_as.append(a_s)

# Aggregate Luroth
n_pos_x = sum(int(np.sum(np.diff(np.asarray(s)) > 0)) for s in l_xs)
n_neg_x = sum(int(np.sum(np.diff(np.asarray(s)) < 0)) for s in l_xs)
n_tot_x = sum(len(s) - 1 for s in l_xs)
S_lx = (n_pos_x - n_neg_x) / (2.0 * n_tot_x)
z_lx = (n_pos_x - n_neg_x) / math.sqrt(n_pos_x + n_neg_x)
se_lx = math.sqrt(exact_p * (1 - exact_p) / n_tot_x)
z_vs_exact = (S_lx - exact_S) / se_lx

# Digits a_n (min is 2)
n_pos_a = sum(int(np.sum(np.diff(np.asarray(s)) > 0)) for s in l_as)
n_neg_a = sum(int(np.sum(np.diff(np.asarray(s)) < 0)) for s in l_as)
n_tot_a = sum(len(s) - 1 for s in l_as)
S_la = (n_pos_a - n_neg_a) / (2.0 * n_tot_a)
z_la = (n_pos_a - n_neg_a) / math.sqrt(n_pos_a + n_neg_a)
c = np.zeros((3, 3), dtype=np.int64)
M = np.zeros((8, 8), dtype=np.int64)
for s in l_as:
    a = np.asarray(s, dtype=np.int64)
    t = np.where(a == 2, 0, np.where(a == 3, 1, 2))
    np.add.at(c, (t[:-1], t[1:]), 1)
    st = np.minimum(a - 2, 7)
    np.add.at(M, (st[:-1], st[1:]), 1)
cf = int(c[0, 1] + c[1, 2] + c[2, 0])
cb = int(c[1, 0] + c[2, 1] + c[0, 2])
J10_la = cf - cb
z_Jla = J10_la / math.sqrt(cf + cb)
chi2_la = sum((M[i, j] - M[j, i])**2 / (M[i, j] + M[j, i]) for i in range(8) for j in range(i+1, 8) if M[i, j] + M[j, i] >= 10)
df_la = sum(1 for i in range(8) for j in range(i+1, 8) if M[i, j] + M[j, i] >= 10)
print(f"Observed x_n: S={S_lx:+.6f} (z={z_lx:+.2f}, z_vs_exact={z_vs_exact:+.2f}, N={n_tot_x})")
print(f"Observed a_n: S={S_la:+.6f} (z={z_la:+.2f}), J10={J10_la:+d} (z={z_Jla:+.2f}), chi2={chi2_la:.1f} (df={df_la})")
