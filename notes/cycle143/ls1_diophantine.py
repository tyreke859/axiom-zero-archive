import os, glob, csv, json, re, datetime
import numpy as np

FAREY_Q5 = sorted(set(p / q for q in range(2, 6) for p in range(1, q) if np.gcd(p, q) == 1))
FAREY_ARR = np.array(FAREY_Q5, dtype=np.float64)
EPS = 0.012

def sideband_contrast(r_arr, eps=EPS):
    # Pure local sharp-peak test: fraction within eps of a Farey rational p/q (q<=5, p<q)
    # minus fraction in the immediately adjacent sideband [eps, 2*eps) of the same rationals!
    # Under ANY smooth density of r_i (even heavily skewed by autocorrelation), E[on - side] ≈ 0!
    r = r_arr[(r_arr > 0.1) & (r_arr < 0.85)]
    if len(r) < 30:
        return np.nan, np.nan, np.nan, 0
    dists = np.min(np.abs(r[:, None] - FAREY_ARR[None, :]), axis=1)
    on = (dists < eps)
    sb = (dists >= eps) & (dists < 2.0 * eps)
    n_on, n_sb = int(on.sum()), int(sb.sum())
    n_tot = n_on + n_sb
    if n_tot < 20:
        return np.nan, np.nan, np.nan, len(r)
    # Exact binomial z-score for n_on vs n_tot/2
    z_sb = (n_on - 0.5 * n_tot) / np.sqrt(0.25 * n_tot)
    return n_on / len(r), n_sb / len(r), float(z_sb), int(len(r))

def test_seq(name, seq, n_perm=100, seed=42):
    rng = np.random.default_rng(seed)
    seq = np.asarray(seq, dtype=np.float64)
    seq = seq[np.isfinite(seq) & (seq > 0)]
    if len(seq) > 25000:
        seq = seq[:25000]
    x, y = seq[:-1], seq[1:]
    r_obs = np.minimum(x, y) / np.maximum(x, y)
    on_obs, sb_obs, z_sb_obs, n_sub = sideband_contrast(r_obs)
    # Also compute permutation null of (on - sb) to cancel DISCRETE QUANTIZATION spikes!
    # If x is discrete integers (like prime gaps or Collatz), even random pairs have spikes at 1/2, 2/3!
    # So diff_sb_excess = (on - sb)_obs - mean((on - sb)_perm) cancels BOTH smooth skew AND discrete quantization!
    null_diffs = []
    for _ in range(n_perm):
        perm = rng.permutation(len(seq))
        rp = np.minimum(seq[perm[:-1]], seq[perm[1:]]) / np.maximum(seq[perm[:-1]], seq[perm[1:]])
        on_p, sb_p, _, _ = sideband_contrast(rp)
        null_diffs.append(on_p - sb_p)
    null_diffs = np.array(null_diffs)
    obs_diff = on_obs - sb_obs
    z_double = (obs_diff - np.nanmean(null_diffs)) / (np.nanstd(null_diffs) + 1e-12)
    print(f"{name:<25} N_sub={n_sub:>6} | on={on_obs:.4f} sb={sb_obs:.4f} | z_raw_sb={z_sb_obs:+6.2f} | z_double_ctrl={z_double:+6.2f}")
    return dict(name=name, n_sub=n_sub, on=on_obs, sb=sb_obs, z_raw_sb=z_sb_obs, z_double=float(z_double))

results = []

# 1. Kepler adjacent planet periods
sys_periods = {}
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    lines = [l for l in f if not l.startswith("#")]
for row in csv.DictReader(lines):
    if row["koi_disposition"] in ("CONFIRMED", "CANDIDATE") and row["koi_period"]:
        try:
            p = float(row["koi_period"])
            if p > 0: sys_periods.setdefault(row["kepid"], []).append(p)
        except Exception: pass
kep_r = []
for ps in sys_periods.values():
    if len(ps) >= 2:
        ps = sorted(ps)
        for i in range(len(ps)-1): kep_r.append(ps[i]/ps[i+1])
kep_r = np.array(kep_r)
on_k, sb_k, z_k, nk = sideband_contrast(kep_r)
print(f"{'Kepler adj P (raw sb)':<25} N_sub={nk:>6} | on={on_k:.4f} sb={sb_k:.4f} | z_raw_sb={z_k:+6.2f} | (continuous, no quant)")
# Check specific 2/3 and 1/2 in Kepler!
for p, q in [(1,2), (2,3), (3,4), (3,5)]:
    val = p/q
    n_on = np.sum(np.abs(kep_r - val) < 0.015)
    n_sb = np.sum((np.abs(kep_r - val) >= 0.015) & (np.abs(kep_r - val) < 0.030))
    print(f"   Kepler {p}/{q}: on={n_on}, sb={n_sb}")

# 2. Josquin music pitch frequencies (inspect .krn properly)
NOTE_SEMI = {'c':0, 'd':2, 'e':4, 'f':5, 'g':7, 'a':9, 'b':11}
freqs = []
krn_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle128/**/*.krn", recursive=True))[:15]
for kf in krn_files:
    with open(kf, errors="ignore") as f:
        for line in f:
            if line.startswith(("*", "!", "=")): continue
            cols = line.strip().split("\t")
            for tok in cols[:1]:
                if "r" in tok or "." == tok: continue
                m = re.search(r"([a-gA-G]+)([#-]?)", tok)
                if m:
                    letters, acc = m.group(1), m.group(2)
                    ch = letters[0]
                    octv = 4 + len(letters) - 1 if ch.islower() else 4 - len(letters)
                    semi = NOTE_SEMI[ch.lower()] + (1 if acc == "#" else -1 if acc == "-" else 0) + 12 * (octv - 4)
                    freqs.append(261.6256 * (2.0 ** (semi / 12.0)))
results.append(test_seq("Josquin pitch Hz (ctrl)", freqs))

# 3. Riemann zero spacings
with open("/workspace/axiom-zero/notes/cycle70/zeros1") as f:
    z_sp = np.diff([float(l.strip()) for l in f if l.strip()])
results.append(test_seq("Riemann zero spacings", z_sp))

# 4. Prime gaps
N_sieve = 350000
is_p = np.ones(N_sieve, dtype=bool); is_p[:2] = False
for i in range(2, int(N_sieve**0.5) + 1):
    if is_p[i]: is_p[i*i::i] = False
pgaps = np.diff(np.nonzero(is_p)[0])
results.append(test_seq("Prime gaps (p<350k)", pgaps))

# 5. Collatz stopping times
collatz = [int(l.split()[1]) for l in open("/workspace/axiom-zero/notes/cycle8/a006577_b.txt") if len(l.split())==2 and l.split()[0].isdigit()]
results.append(test_seq("Collatz stopping times", collatz))

# 6. Fantasia heartbeats (find them!)
fan_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle141/**/fantasia_*.txt", recursive=True))
for tag in ["Y1", "O1"]:
    match = [p for p in fan_files if p.endswith(f"fantasia_{tag}.txt")]
    if match:
        rr = np.loadtxt(match[0])
        if rr.ndim > 1: rr = rr[:, 0]
        results.append(test_seq(f"Fantasia RR {tag}", rr))

# 7. Geysers (Old Faithful & Daisy)
for g in ["Old_Faithful", "Daisy"]:
    ts = np.load(f"/workspace/axiom-zero/notes/cycle142/geyser_{g}.npy")
    dt = np.diff(np.sort(ts))
    med = np.median(dt)
    dt = dt[(dt > 0.3*med) & (dt < 2.5*med)]
    results.append(test_seq(f"Geyser {g} IBE", dt))

# 8. FRB 20201124A waiting times
frb_t = []
for line in open("/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt"):
    if line.startswith("#") or not line.strip(): continue
    try: frb_t.append(float(line.split()[1]))
    except Exception: pass
frb_dt = np.diff(np.sort(frb_t)) * 86400.0
frb_dt = frb_dt[(frb_dt > 0.01) & (frb_dt < 3600.0)]
results.append(test_seq("FRB 20201124A wait", frb_dt))

# 9. USGS M>=5.5 inter-event times
eq_t = []
with open("/workspace/axiom-zero/notes/cycle57/usgs_m55_1973_2025.csv") as f:
    for r in csv.DictReader(f):
        try: eq_t.append(datetime.datetime.fromisoformat(r["time"].replace("Z", "+00:00")).timestamp())
        except Exception: pass
eq_dt = np.diff(np.sort(eq_t))
eq_dt = eq_dt[eq_dt > 1.0]
results.append(test_seq("USGS M>=5.5 wait", eq_dt))

# 10. S&P 500 daily |log returns|
sp = []
with open("/workspace/axiom-zero/notes/cycle140/data/fred_sp500.csv") as f:
    rd = csv.reader(f); next(rd)
    for r in rd:
        if len(r) >= 2 and r[1] not in ("", "."): sp.append(float(r[1]))
sp_ret = np.abs(np.diff(np.log(np.array(sp))))
sp_ret = sp_ret[sp_ret > 1e-6]
results.append(test_seq("S&P 500 |log ret|", sp_ret))

with open("/workspace/axiom-zero/notes/cycle143/ls1_results.json", "w") as f:
    json.dump(results, f, indent=2)
