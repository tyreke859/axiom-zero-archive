#!/usr/bin/env python3
"""LS-3: Reversible Coarse-Graining of an Irreversible Chaotic Map —
Gauss Continued-Fraction Map x_{n+1} = {1/x_n} vs partial quotients a_n,
and perturbed map T_eps(x) = {(1+eps)/x_n}."""
import math, time
from decimal import Decimal, getcontext
import numpy as np

t0 = time.time()

# 1. Exact analytical S_inc(x) for Gauss map T(x) = {1/x} under Gauss measure dmu = dx / ((1+x) ln 2)
# On I_k = (1/(k+1), 1/k], T(x) = 1/x - k > x  <=>  x < x_k^* = (-k + sqrt(k^2 + 4)) / 2.
p_pos_exact = 0.0
for k in range(1, 200000):
    xk = (-k + math.sqrt(k*k + 4.0)) / 2.0
    p_pos_exact += math.log((1.0 + xk) / (1.0 + 1.0 / (k + 1.0)))
p_pos_exact += 1.0 / 200000.0
p_pos_exact /= math.log(2.0)
S_exact = (2.0 * p_pos_exact - 1.0) / 2.0
print("=== ANALYTICAL GAUSS MAP S_inc(x) ===")
print(f"  P(x_{{n+1}} > x_n) = {p_pos_exact:.8f}")
print(f"  S_inc(x) exact  = {S_exact:+.8f}")

def seq_stats(arr, tiers=(1, 3)):
    dx = np.diff(arr)
    pos = int((dx > 0).sum()); neg = int((dx < 0).sum()); nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    zS = S / (0.5 / math.sqrt(nz))
    tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
    tau = float(tr.mean())
    zT = tau / math.sqrt(max(1e-18, float(tr.var())) / len(tr))
    t = np.where(arr <= tiers[0], 0, np.where(arr <= tiers[1], 1, 2))
    pair = t[:-1] * 3 + t[1:]
    bc = np.bincount(pair, minlength=9)
    J10 = int(bc[3] - bc[1])
    zJ = J10 / math.sqrt(max(1, int(bc[3] + bc[1])))
    return S, zS, tau, zT, J10, zJ, nz

# 2. Famous constants: prec=4500, N=4000 steps (~3.5s total)
getcontext().prec = 4500
def compute_pi(digits):
    C = 426880 * Decimal(10005).sqrt()
    K = 6; M = 1; X = 1; L = 13591409; S = Decimal(L)
    for i in range(1, digits // 14 + 5):
        M = (M * (K**3 - 16*K)) // (i**3)
        L += 545140134
        X *= -262537412640768000
        S += Decimal(M * L) / Decimal(X)
        K += 12
    return C / S

def cbrt_dec(n_int):
    x = Decimal(n_int ** (1/3))
    n = Decimal(n_int)
    for _ in range(18):
        x = (2 * x + n / (x * x)) / 3
    return x

pi_d = compute_pi(4500)
cbrt2_d = cbrt_dec(2)
ln2_d = Decimal(2).ln()
e_d = Decimal(1).exp()

N_CONST = 4000
print(f"\n=== FAMOUS CONSTANTS (Decimal prec=4500, N={N_CONST:,} steps each) ===")
for name, x0 in [("pi", pi_d - 3), ("2^(1/3)", cbrt2_d - 1), ("ln(2)", ln2_d), ("e (quasi-per)", e_d - 2)]:
    x = x0
    xs = np.empty(N_CONST, dtype=np.float64)
    a_s = np.empty(N_CONST, dtype=np.int64)
    for i in range(N_CONST):
        xs[i] = float(x)
        inv = Decimal(1) / x
        a = int(inv)
        a_s[i] = a
        x = inv - a
    Sx, zSx, tx, zTx, Jx, zJx, nzx = seq_stats(xs, tiers=(0.33, 0.67))
    Sa, zSa, ta, zTa, Ja, zJa, nza = seq_stats(a_s.astype(np.float64), tiers=(1, 3))
    z_diff = (Sx - S_exact) / (0.5 / math.sqrt(nzx))
    print(f"  {name:14s} | x_n: S={Sx:+.5f} (z={zSx:+6.2f}, diff={z_diff:+.2f}s) | a_n: S={Sa:+.5f} (z={zSa:+.2f}), tau={ta:+.4f} (z={zTa:+.2f}), J10={Ja:+d} (zJ={zJa:+.2f})")

# 3. High-power ensemble: 200 independent random 500-digit reals x 400 steps = 80,000 steps per eps!
# At prec=550, 400 steps loses ~412 digits, leaving >130 exact digits! Super fast (~1.5s per eps)!
getcontext().prec = 550
rng = np.random.default_rng(127)
seeds = ["0." + "".join(str(d) for d in rng.integers(0, 10, size=500)) for _ in range(200)]

print(f"\n=== PERTURBED GAUSS MAP T_eps(x) = {{(1+eps)/x}} (200 orbits x 400 steps = 80,000 steps, prec=550) ===")
for eps_s in ["0.0", "0.01", "0.05", "0.10", "-0.05", "-0.10"]:
    c = Decimal("1") + Decimal(eps_s)
    pos_x = neg_x = 0
    pos_a = neg_a = 0
    tr_a_s = 0.0; tr_a_sq = 0.0; tr_a_n = 0
    T_a = np.zeros((3, 3), dtype=np.int64)
    for sd in seeds:
        x = Decimal(sd)
        # 50-step burn-in to reach stationary measure
        for _ in range(50):
            inv = c / x
            x = inv - int(inv)
        xs = np.empty(400, dtype=np.float64)
        a_s = np.empty(400, dtype=np.int64)
        for i in range(400):
            xs[i] = float(x)
            inv = c / x
            a = int(inv)
            a_s[i] = a
            x = inv - a
        dx = np.diff(xs)
        pos_x += int((dx > 0).sum()); neg_x += int((dx < 0).sum())
        da = np.diff(a_s.astype(np.float64))
        pos_a += int((da > 0).sum()); neg_a += int((da < 0).sum())
        tr = np.sign(da[:-1]) * da[1:] - da[:-1] * np.sign(da[1:])
        tr_a_s += float(tr.sum()); tr_a_sq += float((tr**2).sum()); tr_a_n += len(tr)
        t = np.where(a_s <= 1, 0, np.where(a_s <= 3, 1, 2))
        np.add.at(T_a, (t[:-1], t[1:]), 1)
    nzx = pos_x + neg_x; Sx = (pos_x - neg_x) / (2.0 * nzx); zSx = Sx / (0.5 / math.sqrt(nzx))
    nza = pos_a + neg_a; Sa = (pos_a - neg_a) / (2.0 * nza); zSa = Sa / (0.5 / math.sqrt(nza))
    ta = tr_a_s / tr_a_n; zTa = ta / math.sqrt(max(1e-18, tr_a_sq/tr_a_n - ta**2) / tr_a_n)
    Ja = int(T_a[1,0] - T_a[0,1]); zJa = Ja / math.sqrt(max(1, int(T_a[1,0] + T_a[0,1])))
    z_diff = (Sx - S_exact) / (0.5 / math.sqrt(nzx)) if eps_s == "0.0" else float("nan")
    extra = f", diff_exact={z_diff:+.2f}s" if eps_s == "0.0" else ""
    print(f"  eps={eps_s:>5s} | x_n: S={Sx:+.5f} (z={zSx:+7.2f}{extra}) | a_n: S={Sa:+.5f} (z={zSa:+6.2f}), tau={ta:+.4f} (z={zTa:+6.2f}), J10={Ja:+5d} (zJ={zJa:+6.2f})")

print(f"\nDone in {time.time()-t0:.1f}s")
