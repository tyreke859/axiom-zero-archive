import os, glob, csv, json, datetime
import numpy as np

def iaaft_surrogate(x, n_iter=30, rng=None):
    # Iterative Amplitude Adjusted Fourier Transform (Schreiber & Schmitz 1996)
    # Matches BOTH exact marginal distribution (sorted values) AND exact linear power spectrum!
    if rng is None:
        rng = np.random.default_rng()
    x_sorted = np.sort(x)
    amp = np.abs(np.fft.rfft(x))
    y = rng.permutation(x)
    for _ in range(n_iter):
        # Match power spectrum
        fy = np.fft.rfft(y)
        fy = amp * np.exp(1j * np.angle(fy))
        y = np.fft.irfft(fy, n=len(x))
        # Match marginal distribution
        ranks = np.argsort(np.argsort(y))
        y = x_sorted[ranks]
    return y

def peak_metrics(x):
    # Local maxima: strict x[i] > x[i-1] and x[i] >= x[i+1] (add tiny jitter? No, keep exact; note ties)
    # For discrete series with ties, add 1e-12*rng? Better: report strict peaks (x[i] > x[i-1]) & (x[i] > x[i+1])
    # Wait: IAAFT preserves exact values so ties are identical in surrogates!
    peaks = np.nonzero((x[1:-1] > x[:-2]) & (x[1:-1] > x[2:]))[0] + 1
    if len(peaks) < 60:
        return np.nan, np.nan, np.nan, len(peaks)
    L = np.diff(peaks).astype(np.float64)
    mean_L = float(np.mean(L))
    var_L = float(np.var(L, ddof=1))
    if var_L <= 0:
        return mean_L, np.nan, np.nan, len(peaks)
    # Lambda_ext(m) = Var(sum of m consecutive peak spacings) / (m * Var(L))
    # Use non-overlapping blocks for clean estimator
    def lam(m):
        nb = len(L) // m
        if nb < 10: return np.nan
        s = L[:nb*m].reshape(nb, m).sum(axis=1)
        return float(np.var(s, ddof=1) / (m * var_L))
    return mean_L, lam(4), lam(16), len(peaks)

def test_iaaft(name, seq, n_surr=40, max_n=8192, seed=123):
    rng = np.random.default_rng(seed)
    x = np.asarray(seq, dtype=np.float64)
    x = x[np.isfinite(x)]
    if len(x) > max_n:
        x = x[:max_n]
    # Make even length for irfft
    if len(x) % 2 == 1:
        x = x[:-1]
    mL, l4, l16, npk = peak_metrics(x)
    s_mL, s_l4, s_l16 = [], [], []
    for _ in range(n_surr):
        ys = iaaft_surrogate(x, n_iter=25, rng=rng)
        a, b, c, _ = peak_metrics(ys)
        s_mL.append(a); s_l4.append(b); s_l16.append(c)
    s_mL, s_l4, s_l16 = np.array(s_mL), np.array(s_l4), np.array(s_l16)
    z_mL = (mL - np.nanmean(s_mL)) / (np.nanstd(s_mL) + 1e-12)
    z_l4 = (l4 - np.nanmean(s_l4)) / (np.nanstd(s_l4) + 1e-12)
    z_l16 = (l16 - np.nanmean(s_l16)) / (np.nanstd(s_l16) + 1e-12)
    print(f"{name:<24} N={len(x):>5} pk={npk:>4} | E[L]={mL:5.2f} (surr {np.nanmean(s_mL):5.2f}, z={z_mL:+5.1f}) | L4={l4:.3f} (surr {np.nanmean(s_l4):.3f}, z={z_l4:+5.1f}) | L16={l16:.3f} (surr {np.nanmean(s_l16):.3f}, z={z_l16:+5.1f})")
    return dict(name=name, n=len(x), npk=npk, mean_L=mL, surr_L=float(np.nanmean(s_mL)), z_L=float(z_mL),
                lam4=l4, surr_lam4=float(np.nanmean(s_l4)), z_lam4=float(z_l4),
                lam16=l16, surr_lam16=float(np.nanmean(s_l16)), z_lam16=float(z_l16))

results = []

# 1. Riemann zero spacings
with open("/workspace/axiom-zero/notes/cycle70/zeros1") as f:
    z_sp = np.diff([float(l.strip()) for l in f if l.strip()])
results.append(test_iaaft("Riemann zero spacings", z_sp))

# 2. Prime gaps
N_sieve = 120000
is_p = np.ones(N_sieve, dtype=bool); is_p[:2] = False
for i in range(2, int(N_sieve**0.5) + 1):
    if is_p[i]: is_p[i*i::i] = False
pgaps = np.diff(np.nonzero(is_p)[0]).astype(np.float64)
results.append(test_iaaft("Prime gaps", pgaps))

# 3. Collatz stopping times
collatz = np.array([int(l.split()[1]) for l in open("/workspace/axiom-zero/notes/cycle8/a006577_b.txt") if len(l.split())==2 and l.split()[0].isdigit()], dtype=np.float64)
results.append(test_iaaft("Collatz stopping times", collatz))

# 4. Fantasia heartbeats Y1 & O1
fan_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle141/**/fantasia_*.txt", recursive=True))
for tag in ["Y1", "O1"]:
    match = [p for p in fan_files if p.endswith(f"fantasia_{tag}.txt")]
    if match:
        rr = np.loadtxt(match[0])
        if rr.ndim > 1: rr = rr[:, 0]
        results.append(test_iaaft(f"Fantasia RR {tag}", rr))

# 5. Old Faithful & Daisy IBE
for g in ["Old_Faithful", "Daisy"]:
    ts = np.load(f"/workspace/axiom-zero/notes/cycle142/geyser_{g}.npy")
    dt = np.diff(np.sort(ts))
    med = np.median(dt)
    dt = dt[(dt > 0.3*med) & (dt < 2.5*med)]
    results.append(test_iaaft(f"Geyser {g} IBE", dt))

# 6. Earth LOD (cycle43/eopc04.txt)
lod = []
with open("/workspace/axiom-zero/notes/cycle43/eopc04.txt") as f:
    for line in f:
        parts = line.split()
        if len(parts) >= 8 and parts[0].isdigit() and int(parts[0]) >= 1962:
            try: lod.append(float(parts[7]))
            except Exception: pass
results.append(test_iaaft("Earth LOD (daily)", lod))

# 7. Monthly sunspots (SILSO)
sn = []
with open("/workspace/axiom-zero/notes/cycle39/SN_m_tot_V2.0.csv") as f:
    for line in f:
        parts = line.strip().split(";")
        if len(parts) >= 4:
            try: sn.append(float(parts[3]))
            except Exception: pass
results.append(test_iaaft("Sunspots (monthly)", sn))

# 8. Daily HadCET temperature (cycle124/hadcet_mean.txt)
cet = []
with open("/workspace/axiom-zero/notes/cycle124/hadcet_mean.txt") as f:
    for line in f:
        parts = line.split()
        if len(parts) >= 14 and parts[0].isdigit():
            for v in parts[2:14]:
                fv = float(v)
                if fv > -900: cet.append(fv)
results.append(test_iaaft("HadCET daily temp", cet))

# 9. S&P 500 daily log returns
sp = []
with open("/workspace/axiom-zero/notes/cycle140/data/fred_sp500.csv") as f:
    rd = csv.reader(f); next(rd)
    for r in rd:
        if len(r) >= 2 and r[1] not in ("", "."): sp.append(float(r[1]))
sp_lret = np.diff(np.log(np.array(sp)))
results.append(test_iaaft("S&P 500 log returns", sp_lret))

# 10. FRB 20201124A waiting times
frb_t = []
for line in open("/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt"):
    if line.startswith("#") or not line.strip(): continue
    try: frb_t.append(float(line.split()[1]))
    except Exception: pass
frb_dt = np.diff(np.sort(frb_t)) * 86400.0
frb_dt = frb_dt[(frb_dt > 0.01) & (frb_dt < 3600.0)]
results.append(test_iaaft("FRB 20201124A wait", frb_dt))

with open("/workspace/axiom-zero/notes/cycle143/ls2_results.json", "w") as f:
    json.dump(results, f, indent=2)
