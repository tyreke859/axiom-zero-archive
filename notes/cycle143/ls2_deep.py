import os, glob, csv, json
import numpy as np

def iaaft_surrogate(x, n_iter=30, rng=None):
    if rng is None: rng = np.random.default_rng()
    x_sorted = np.sort(x)
    amp = np.abs(np.fft.rfft(x))
    y = rng.permutation(x)
    for _ in range(n_iter):
        fy = np.fft.rfft(y)
        fy = amp * np.exp(1j * np.angle(fy))
        y = np.fft.irfft(fy, n=len(x))
        y = x_sorted[np.argsort(np.argsort(y))]
    return y

def peak_metrics(x, break_ties=False, rng=None):
    if break_ties:
        # tiny deterministic/random jitter smaller than min non-zero diff to eliminate flat-plateau tie artifacts
        s = np.std(x)
        x = x + (rng.normal(0, 1e-10 * (s if s > 0 else 1.0), size=len(x)))
    peaks = np.nonzero((x[1:-1] > x[:-2]) & (x[1:-1] > x[2:]))[0] + 1
    if len(peaks) < 60:
        return np.nan, np.nan, np.nan, len(peaks)
    L = np.diff(peaks).astype(np.float64)
    var_L = float(np.var(L, ddof=1))
    if var_L <= 0: return float(np.mean(L)), np.nan, np.nan, len(peaks)
    def lam(m):
        nb = len(L) // m
        if nb < 10: return np.nan
        s = L[:nb*m].reshape(nb, m).sum(axis=1)
        return float(np.var(s, ddof=1) / (m * var_L))
    return float(np.mean(L)), lam(4), lam(16), len(peaks)

def run_series(name, seq, break_ties=True, n_surr=40, max_n=8192, seed=123):
    rng = np.random.default_rng(seed)
    x = np.asarray(seq, dtype=np.float64)
    x = x[np.isfinite(x)]
    if len(x) > max_n: x = x[:max_n]
    if len(x) % 2 == 1: x = x[:-1]
    mL, l4, l16, npk = peak_metrics(x, break_ties=break_ties, rng=rng)
    s_mL, s_l4, s_l16 = [], [], []
    for _ in range(n_surr):
        ys = iaaft_surrogate(x, n_iter=25, rng=rng)
        a, b, c, _ = peak_metrics(ys, break_ties=break_ties, rng=rng)
        s_mL.append(a); s_l4.append(b); s_l16.append(c)
    s_mL, s_l4, s_l16 = np.array(s_mL), np.array(s_l4), np.array(s_l16)
    zL = (mL - np.nanmean(s_mL)) / (np.nanstd(s_mL) + 1e-12)
    z4 = (l4 - np.nanmean(s_l4)) / (np.nanstd(s_l4) + 1e-12)
    z16 = (l16 - np.nanmean(s_l16)) / (np.nanstd(s_l16) + 1e-12)
    print(f"{name:<24} N={len(x):>5} | E[L]={mL:5.2f}({np.nanmean(s_mL):5.2f}, z={zL:+6.1f}) | L4={l4:.3f}({np.nanmean(s_l4):.3f}, z={z4:+5.1f}) | L16={l16:.3f}({np.nanmean(s_l16):.3f}, z={z16:+5.1f})")
    return dict(name=name, n=len(x), mL=mL, surr_L=float(np.nanmean(s_mL)), zL=float(zL),
                l4=l4, surr_l4=float(np.nanmean(s_l4)), z4=float(z4),
                l16=l16, surr_l16=float(np.nanmean(s_l16)), z16=float(z16))

print("--- LS-2 TIE-BROKEN IAAFT TEST (eliminating flat-plateau artifacts) ---")
res = []

# Collatz (tie-broken!)
col = np.array([int(l.split()[1]) for l in open("/workspace/axiom-zero/notes/cycle8/a006577_b.txt") if len(l.split())==2 and l.split()[0].isdigit()], dtype=np.float64)
res.append(run_series("Collatz (tie-broken)", col, break_ties=True))

# Riemann zeros (continuous, no ties)
with open("/workspace/axiom-zero/notes/cycle70/zeros1") as f:
    z_sp = np.diff([float(l.strip()) for l in f if l.strip()])
res.append(run_series("Riemann zeros", z_sp, break_ties=True))

# Prime gaps (tie-broken)
N_sieve = 120000
is_p = np.ones(N_sieve, dtype=bool); is_p[:2] = False
for i in range(2, int(N_sieve**0.5) + 1):
    if is_p[i]: is_p[i*i::i] = False
res.append(run_series("Prime gaps (tie-brk)", np.diff(np.nonzero(is_p)[0]), break_ties=True))

# Old Faithful & Daisy (tie-broken)
for g in ["Old_Faithful", "Daisy"]:
    ts = np.load(f"/workspace/axiom-zero/notes/cycle142/geyser_{g}.npy")
    dt = np.diff(np.sort(ts)); med = np.median(dt)
    dt = dt[(dt > 0.3*med) & (dt < 2.5*med)]
    res.append(run_series(f"Geyser {g} (tb)", dt, break_ties=True))

# Earth LOD (tie-broken)
lod = []
for line in open("/workspace/axiom-zero/notes/cycle43/eopc04.txt"):
    p = line.split()
    if len(p) >= 8 and p[0].isdigit() and int(p[0]) >= 1962:
        try: lod.append(float(p[7]))
        except Exception: pass
res.append(run_series("Earth LOD (tb)", lod, break_ties=True))

# HadCET daily temp (inspect format & parse properly!)
cet = []
for line in open("/workspace/axiom-zero/notes/cycle124/hadcet_mean.txt"):
    p = line.split()
    if len(p) >= 3 and p[0].isdigit() and p[1].isdigit():
        # year, day, 12 monthly columns? Let's check first non-empty
        for v in p[2:]:
            try:
                fv = float(v)
                if fv > -900: cet.append(fv)
            except Exception: pass
if len(cet) < 100:
    # try whitespace-separated date/val
    for line in open("/workspace/axiom-zero/notes/cycle124/hadcet_mean.txt"):
        p = line.split()
        if len(p) == 2:
            try: cet.append(float(p[1]))
            except Exception: pass
print(f"  [HadCET parsed N={len(cet)}]")
if len(cet) >= 200:
    res.append(run_series("HadCET daily temp", cet, break_ties=True))

# S&P 500 log returns
sp = []
with open("/workspace/axiom-zero/notes/cycle140/data/fred_sp500.csv") as f:
    rd = csv.reader(f); next(rd)
    for r in rd:
        if len(r) >= 2 and r[1] not in ("", "."): sp.append(float(r[1]))
sp_lret = np.diff(np.log(np.array(sp)))
res.append(run_series("S&P 500 log returns", sp_lret, break_ties=True))

# FRB 20201124A wait
frb_t = []
for line in open("/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt"):
    if line.startswith("#") or not line.strip(): continue
    try: frb_t.append(float(line.split()[1]))
    except Exception: pass
frb_dt = np.diff(np.sort(frb_t)) * 86400.0
frb_dt = frb_dt[(frb_dt > 0.01) & (frb_dt < 3600.0)]
res.append(run_series("FRB 20201124A wait", frb_dt, break_ties=True))

# ALL 10 Fantasia subjects (Y1..Y5 vs O1..O5)!
print("\n--- ALL 10 FANTASIA HEARTBEAT SUBJECTS (YOUNG vs ELDERLY, TIE-BROKEN IAAFT) ---")
fan_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle141/**/fantasia_*.txt", recursive=True))
for tag in ["Y1", "Y2", "Y3", "Y4", "Y5", "O1", "O2", "O3", "O4", "O5"]:
    match = [p for p in fan_files if p.endswith(f"fantasia_{tag}.txt")]
    if match:
        rr = np.loadtxt(match[0])
        if rr.ndim > 1: rr = rr[:, 0]
        res.append(run_series(f"Fantasia {tag}", rr, break_ties=True))

with open("/workspace/axiom-zero/notes/cycle143/ls2_deep_results.json", "w") as f:
    json.dump(res, f, indent=2)
