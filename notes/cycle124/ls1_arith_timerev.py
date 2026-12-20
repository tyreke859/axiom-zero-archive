#!/usr/bin/env python3
"""
(A) HadCET Tmax/Tmin cross-correlation diagnostic (1878-2026) for observation-time shift.
(B) LS-1 (H45.2): Time-reversal asymmetry in Primes, Riemann zeta zeros, and Collatz tau(n) (+ 3n-1 sign-flip test).
"""
import math, os, glob
import numpy as np

rng = np.random.default_rng(12401)

# --- (A) HadCET Tmax/Tmin cross-correlation asymmetry ---
def load_hc(p):
    d, v = [], []
    with open(p) as f:
        for l in f:
            s = l.strip().split()
            if len(s) == 2 and '-' in s[0]:
                try:
                    val = float(s[1])
                    if val > -90: d.append(s[0]); v.append(val)
                except: pass
    return np.array(d), np.array(v)

dmax, vmax = load_hc("/workspace/axiom-zero/notes/cycle124/hadcet_max.txt")
dmin, vmin = load_hc("/workspace/axiom-zero/notes/cycle124/hadcet_min.txt")
cm = np.intersect1d(dmax, dmin)
ax = vmax[np.searchsorted(dmax, cm)].copy()
an = vmin[np.searchsorted(dmin, cm)].copy()
yrs = np.array([int(x[:4]) for x in cm])
doy = np.array([x[5:] for x in cm])
for k in np.unique(doy):
    m = (doy == k)
    ax[m] -= ax[m].mean(); an[m] -= an[m].mean()

print("=== (A) HadCET Tmax-Tmin Cross-Correlation Asymmetry (1878-2026) ===")
for y0, y1 in [(1878, 1899), (1900, 1919), (1920, 1939), (1940, 1959), (1960, 1979), (1980, 1999), (2000, 2026)]:
    m = (yrs >= y0) & (yrs <= y1)
    x, n = ax[m], an[m]
    c_m1 = np.corrcoef(x[1:], n[:-1])[0, 1]   # corr(Tmax(t), Tmin(t-1))
    c_0  = np.corrcoef(x, n)[0, 1]            # corr(Tmax(t), Tmin(t))
    c_p1 = np.corrcoef(x[:-1], n[1:])[0, 1]   # corr(Tmax(t), Tmin(t+1))
    # Also check DJF vs JJA S_inc for Tmin
    mo = np.array([int(d[5:7]) for d in cm[m]])
    dn = np.diff(n); mo1 = mo[:-1]
    s_djf = (dn[np.isin(mo1, [12,1,2]) & (dn!=0)] > 0).mean() - 0.5
    s_jja = (dn[np.isin(mo1, [6,7,8]) & (dn!=0)] > 0).mean() - 0.5
    print(f"  {y0}-{y1}: r(max_t,min_t-1)={c_m1:.4f} | r(t,t)={c_0:.4f} | r(max_t,min_t+1)={c_p1:.4f} | (p1-m1)={c_p1-c_m1:+.4f} | Tmin S_DJF={s_djf:+.4f} S_JJA={s_jja:+.4f}")

# --- Helper for time-reversibility stats ---
def trev_stats(x, blk=100, B=1000):
    dx = np.diff(x)
    nz = dx[dx != 0]
    S = (nz > 0).mean() - 0.5
    tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
    tau = tr.mean()
    # Non-overlapping block SE (fast & exact for large N)
    n = len(dx); nb = n // blk
    if nb < 20: blk = max(2, n // 50); nb = n // blk
    ind_p = (dx[:nb*blk] > 0).reshape(nb, blk).sum(axis=1)
    ind_n = (dx[:nb*blk] != 0).reshape(nb, blk).sum(axis=1)
    Sb = ind_p / np.maximum(1, ind_n) - 0.5
    seS = Sb.std(ddof=1) / math.sqrt(nb)
    nt = len(tr); nbt = nt // blk
    Tb = tr[:nbt*blk].reshape(nbt, blk).mean(axis=1)
    seT = Tb.std(ddof=1) / math.sqrt(nbt)
    return S, seS, S/seS, tau, seT, tau/seT, len(dx)

# --- (B1) Primes up to 10^7 ---
print("\n=== (B1) Prime Gaps p_n <= 10^7 (P2a Null Control) ===")
LIMIT = 10_000_000
is_p = np.ones(LIMIT + 1, dtype=bool)
is_p[:2] = False
for i in range(2, int(LIMIT**0.5) + 1):
    if is_p[i]:
        is_p[i*i::i] = False
primes = np.nonzero(is_p)[0]
gaps = np.diff(primes).astype(float)
# Detrended gaps: g_n / ln(p_n)
g_norm = gaps / np.log(primes[:-1])
S, seS, zS, tau, seT, zT, n = trev_stats(g_norm, blk=500)
print(f"  Primes N={len(primes)} (gaps={n}): A_gap(g/ln p)={S:+.6f}+/-{seS:.6f} (z={zS:+.2f}) | tau_rev={tau:+.6f}+/-{seT:.6f} (z={zT:+.2f})")
# Raw gaps
Sr, seSr, zSr, taur, seTr, zTr, _ = trev_stats(gaps, blk=500)
print(f"  Raw gaps: A_gap={Sr:+.6f}+/-{seSr:.6f} (z={zSr:+.2f}) | tau_rev={taur:+.6f}+/-{seTr:.6f} (z={zTr:+.2f})")

# --- (B2) Riemann Zeta Zeros (if cached in archive) ---
print("\n=== (B2) Riemann Zeta Zeros (P2a Null Control) ===")
zero_files = glob.glob("/workspace/axiom-zero/notes/**/*zero*", recursive=True)
print("  Archive zero files found:", [os.path.relpath(p, "/workspace/axiom-zero/notes") for p in zero_files[:10]])
# Check if we can load Odlyzko zeros or compute small zeros via mpmath/scipy
z_loaded = False
for zp in zero_files:
    if zp.endswith((".txt", ".npy", ".csv")) and os.path.getsize(zp) > 10000:
        try:
            if zp.endswith(".npy"):
                zarr = np.load(zp)
            else:
                zarr = np.loadtxt(zp)
            if zarr.ndim == 1 and len(zarr) > 1000:
                sp = np.diff(zarr)
                sp_norm = sp * np.log(zarr[:-1] / (2*math.pi)) / (2*math.pi)
                S, seS, zS, tau, seT, zT, n = trev_stats(sp_norm, blk=200)
                print(f"  Loaded {os.path.basename(zp)} (N={len(zarr)}): A_gap={S:+.6f}+/-{seS:.6f} (z={zS:+.2f}) | tau_rev={tau:+.6f}+/-{seT:.6f} (z={zT:+.2f})")
                z_loaded = True
                break
        except Exception as e:
            pass
if not z_loaded:
    print("  No large raw zeros array found in archive; skipping zeros file load.")

# --- (B3) Collatz tau(n) for n in [10^5, 10^6] ---
print("\n=== (B3) Collatz Total Stopping Time tau(n) for n in [10^5, 10^6] (P2b) ===")
NMAX = 1_000_000
cache = np.zeros(NMAX + 1, dtype=np.int32)
cache[1] = 0
for n0 in range(2, NMAX + 1):
    x = n0
    steps = 0
    path = []
    while x > NMAX or (x != 1 and cache[x] == 0):
        path.append(x)
        if x & 1:
            x = 3 * x + 1
        else:
            x >>= 1
        steps += 1
    total = steps + (int(cache[x]) if x <= NMAX else 0)
    for k, v in enumerate(path):
        if v <= NMAX:
            cache[v] = total - k

ns = np.arange(100_000, NMAX + 1, dtype=float)
tau_c = cache[100_000:NMAX + 1].astype(float)
# Detrend by ln(n)
sl, ic = np.polyfit(np.log(ns), tau_c, 1)
tau_det = tau_c - (sl * np.log(ns) + ic)
S, seS, zS, tau, seT, zT, n = trev_stats(tau_det, blk=500)
print(f"  Collatz 3n+1 (N={len(tau_det)}, detrended): S_inc={S:+.6f}+/-{seS:.6f} (z={zS:+.2f}) | tau_rev={tau:+.5f}+/-{seT:.5f} (z={zT:+.2f})")
# Raw (with ties!)
dx_raw = np.diff(tau_c)
tie_frac = (dx_raw == 0).mean()
Sr, seSr, zSr, taur, seTr, zTr, _ = trev_stats(tau_c, blk=500)
print(f"  Collatz 3n+1 (raw, tie_frac={tie_frac:.4f}): S_inc={Sr:+.6f}+/-{seSr:.6f} (z={zSr:+.2f}) | tau_rev={taur:+.5f}+/-{seTr:.5f} (z={zTr:+.2f})")
# Also check lag=2, 3, 4, 8 to see if asymmetry is purely mod-2/mod-8 parity or persists!
for lag in [2, 3, 4, 8, 16]:
    dx = tau_det[lag:] - tau_det[:-lag]
    nz = dx[dx != 0]
    S_l = (nz > 0).mean() - 0.5
    tr_l = np.sign(dx[:-lag]) * dx[lag:] - dx[:-lag] * np.sign(dx[lag:])
    # block SE
    nb = len(dx) // 500
    Sb = (dx[:nb*500] > 0).reshape(nb, 500).mean(axis=1) - 0.5
    seSl = Sb.std(ddof=1) / math.sqrt(nb)
    nbt = len(tr_l) // 500
    Tb = tr_l[:nbt*500].reshape(nbt, 500).mean(axis=1)
    seTl = Tb.std(ddof=1) / math.sqrt(nbt)
    print(f"    lag={lag:2d}: S_inc={S_l:+.6f} (z={S_l/seSl:+.2f}) | tau_rev={tr_l.mean():+.5f} (z={tr_l.mean()/seTl:+.2f})")

# --- (B4) Sign-reversal flip test: 3n-1 vs 3n+1 (P2c) ---
print("\n=== (B4) Sign-Reversal Flip Test: 3n+1 vs 3n-1 (P2c) ===")
# For 3n-1, cycles are {1,2}, {5,14,7,20,10}, {17,50,25,74,37,110,55,164,82,41,122,61,182,91,272,136,68,34}
# Define stopping time tau_-(n) = steps to hit any cycle member (1, 5, or 17)
# ALSO test fixed-step log-change: log2(T^K(n)/n) for K=30 steps (completely cycle-free!)
def compute_3nm1(nmax):
    c = np.full(nmax + 1, -1, dtype=np.int32)
    for base in [1, 5, 17]: c[base] = 0
    for n0 in range(2, nmax + 1):
        if c[n0] >= 0: continue
        x = n0; steps = 0; path = []
        while x > nmax or c[x] < 0:
            path.append(x)
            x = (3 * x - 1) if (x & 1) else (x >> 1)
            steps += 1
            if steps > 5000: break
        tot = steps + (int(c[x]) if x <= nmax and c[x] >= 0 else 0)
        for k, v in enumerate(path):
            if v <= nmax: c[v] = tot - k
    return c

c_m1 = compute_3nm1(NMAX)
tau_m1 = c_m1[100_000:NMAX + 1].astype(float)
sl2, ic2 = np.polyfit(np.log(ns), tau_m1, 1)
tau_m1_det = tau_m1 - (sl2 * np.log(ns) + ic2)
S2, seS2, zS2, t2, seT2, zT2, _ = trev_stats(tau_m1_det, blk=500)
print(f"  3n-1 stopping time (N={len(tau_m1_det)}, detrended): S_inc={S2:+.6f}+/-{seS2:.6f} (z={zS2:+.2f}) | tau_rev={t2:+.5f}+/-{seT2:.5f} (z={zT2:+.2f})")
# Raw 3n-1
S2r, seS2r, zS2r, t2r, seT2r, zT2r, _ = trev_stats(tau_m1, blk=500)
print(f"  3n-1 stopping time (raw, tie_frac={(np.diff(tau_m1)==0).mean():.4f}): S_inc={S2r:+.6f}+/-{seS2r:.6f} (z={zS2r:+.2f}) | tau_rev={t2r:+.5f}+/-{seT2r:.5f} (z={zT2r:+.2f})")

# Also check parity-split of ties & jumps for 3n+1 vs 3n-1!
for label, arr in [("3n+1", tau_c), ("3n-1", tau_m1)]:
    dx = np.diff(arr)
    even_to_odd = dx[0::2] # n=100000 (even) -> 100001 (odd)
    odd_to_even = dx[1::2] # n=100001 (odd) -> 100002 (even)
    print(f"  {label} parity split: even->odd (tie={(even_to_odd==0).mean():.4f}, mean={even_to_odd.mean():+.4f}, P>0={(even_to_odd>0).mean():.4f}) | odd->even (tie={(odd_to_even==0).mean():.4f}, mean={odd_to_even.mean():+.4f}, P>0={(odd_to_even>0).mean():.4f})")
