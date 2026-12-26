import csv, glob, math
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

# =========================================================================
# LS-2 (Cycle 133): H45.18 — Envelope-Resolution Anti-L-SUPER Theory
# =========================================================================

def motif_chi2_a3(gaps_list):
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    npos = nneg = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64)
        g = g[g > 0]
        if len(g) < 3: continue
        d = np.diff(g)
        npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    s_inc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return n3, chi2, zm, zp, zt, a3, s_inc

rng = np.random.default_rng(13304)

# -------------------------------------------------------------------------
# P-E1: Synthetic Verification — Non-Monotonic A3(K) under Shared Asymmetric Envelope
# -------------------------------------------------------------------------
print("=== P-E1: Synthetic Conditionally-Independent Inhomogeneous Poisson Streams ===")
# Shared rate envelope: N_bursts=800 fast-rise (instant jump), slow-decay (exp tau=10) bursts
# spaced by T_period=50 (total T=40000), baseline rate=0.01, burst integral per stream = B_int
T_per = 50.0
N_b = 800
tau_dec = 8.0
lam0 = 0.005
B_amp = 0.05  # expected events per burst per single stream = B_amp * tau_dec = 0.40 (< 1!)

def sim_superposed_envelope(K):
    # Exact thinning / direct sampling per period (exact inhomogeneous Poisson!)
    # Rate in [0, T_per]: lam(u) = K * (lam0 + B_amp * exp(-u / tau_dec))
    # Integral = K * (lam0 * T_per + B_amp * tau_dec * (1 - exp(-T_per/tau_dec)))
    mu_bg = K * lam0 * T_per
    mu_b = K * B_amp * tau_dec * (1.0 - math.exp(-T_per / tau_dec))
    ts = []
    for b in range(N_b):
        t_start = b * T_per
        nb = rng.poisson(mu_bg)
        if nb > 0:
            ts.append(t_start + rng.uniform(0.0, T_per, size=nb))
        ne = rng.poisson(mu_b)
        if ne > 0:
            # Truncated exponential on [0, T_per]
            u = rng.uniform(0.0, 1.0 - math.exp(-T_per / tau_dec), size=ne)
            ts.append(t_start - tau_dec * np.log(1.0 - u))
    arr = np.sort(np.concatenate(ts))
    return np.diff(arr)

print(f"  Envelope: B_events_per_burst(K=1) = {B_amp*tau_dec:.2f}, tau_dec={tau_dec}, T_per={T_per}")
for K in [1, 2, 3, 5, 8, 12, 20, 40, 80]:
    g = sim_superposed_envelope(K)
    n3, c2, zm, zp, zt, a3, si = motif_chi2_a3([g])
    print(f"  K={K:2d} (ev/burst={K*B_amp*tau_dec:5.2f}) | N3={n3:6d} | chi2_3={c2:7.2f} (z={zm:+.1f},{zp:+.1f},{zt:+.1f}) | A3={a3:.4f} | S_inc={si:+.4f}")

# -------------------------------------------------------------------------
# P-E2: Real-Data Thinning on ComCat 26-Yr M>=4.5 Earthquakes (L=1 deg & L=2 deg)
# -------------------------------------------------------------------------
print("\n=== P-E2: Real-Data Random Thinning on ComCat 26-Yr M>=4.5 ===")
t0 = datetime(2000, 1, 1, tzinfo=timezone.utc)
evs = []
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv")):
    with open(fp) as f:
        for r in csv.DictReader(f):
            try:
                dt = datetime.fromisoformat(r["time"].replace("Z", "+00:00"))
                evs.append(((dt - t0).total_seconds()/86400.0, float(r["latitude"]), float(r["longitude"])))
            except Exception:
                continue
evs.sort(key=lambda x: x[0])
print(f"  Loaded ComCat events: {len(evs):,}")

for L in [1.0, 5.0]:
    print(f"  -- Spatial scale L={L:g} deg --")
    cells = defaultdict(list)
    for t, lat, lon in evs:
        cells[(math.floor((lat+90)/L), math.floor((lon+180)/L))].append(t)
    cell_arrs = [np.sort(np.array(ts)) for ts in cells.values() if len(ts) >= 20]
    for p in [1.0, 0.5, 0.25, 0.10, 0.05]:
        a3s, c2s, sis, n3s = [], [], [], []
        nrep = 1 if p == 1.0 else 10
        for _ in range(nrep):
            gl = []
            for arr in cell_arrs:
                sub = arr if p == 1.0 else arr[rng.random(len(arr)) < p]
                if len(sub) >= 5:
                    gl.append(np.diff(sub))
            n3, c2, zm, zp, zt, a3, si = motif_chi2_a3(gl)
            a3s.append(a3); c2s.append(c2); sis.append(si); n3s.append(n3)
        print(f"    p={p:4.2f} | N3={int(np.mean(n3s)):6d} | chi2_3={np.mean(c2s):7.2f} | A3={np.mean(a3s):.4f} | S_inc={np.mean(sis):+.4f}")

# -------------------------------------------------------------------------
# P-E3: IBTrACS Empirical Smooth Envelope Test (sigma = 3d, 7d, 15d, 30d)
# -------------------------------------------------------------------------
print("\n=== P-E3: IBTrACS USA>=34kt Empirical Envelope Realizations ===")
t0_ib = datetime(1980, 1, 1, tzinfo=timezone.utc)
ib_ts = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    reader = csv.DictReader(f); next(reader)
    for r in reader:
        if r.get("TRACK_TYPE", "").strip() != "main": continue
        sid = r["SID"].strip()
        if sid in ib_ts: continue
        try: uw = float(r.get("USA_WIND", "").strip())
        except: continue
        if uw >= 34.0:
            dt = datetime.strptime(r["ISO_TIME"].strip(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
            ib_ts[sid] = (dt - t0_ib).total_seconds() / 86400.0

ts_obs = np.sort(np.array(list(ib_ts.values())))
T_max = int(math.ceil(ts_obs[-1])) + 1
daily = np.bincount(np.floor(ts_obs).astype(int), minlength=T_max).astype(np.float64)

for sig in [3.0, 7.0, 15.0, 30.0]:
    # Gaussian kernel smooth of daily storm rate
    rad = int(4 * sig)
    kx = np.arange(-rad, rad + 1, dtype=np.float64)
    ker = np.exp(-0.5 * (kx / sig)**2); ker /= np.sum(ker)
    lam_hat = np.convolve(daily, ker, mode="same")
    c2s, a3s, sis, zms, zps, zts = [], [], [], [], [], []
    for _ in range(50):
        # Inhomogeneous Poisson draw from daily rate lam_hat
        counts = rng.poisson(lam_hat)
        days = np.repeat(np.arange(T_max, dtype=np.float64), counts)
        t_sim = np.sort(days + rng.uniform(0.0, 1.0, size=len(days)))
        n3, c2, zm, zp, zt, a3, si = motif_chi2_a3([np.diff(t_sim)])
        c2s.append(c2); a3s.append(a3); sis.append(si)
        zms.append(zm); zps.append(zp); zts.append(zt)
    print(f"  Envelope sigma={sig:4.1f}d | mean chi2_3={np.mean(c2s):6.2f} (sd={np.std(c2s):4.2f}, p>=17.7={np.mean(np.array(c2s)>=17.7):.3f}) | mean z=({np.mean(zms):+.2f},{np.mean(zps):+.2f},{np.mean(zts):+.2f}) | A3={np.mean(a3s):.4f} | S_inc={np.mean(sis):+.4f}")
