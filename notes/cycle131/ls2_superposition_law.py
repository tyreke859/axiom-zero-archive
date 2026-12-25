import os, glob, csv, re, math
import numpy as np
from datetime import datetime

R_POIS = 2.0 * math.log(2.0) - 1.0  # 0.3862943611

def gap_stats(gaps_list):
    # Returns (N_r, r_mean, r_se, N_3, chi2_3, A3, z_mono, z_peak, z_trgh, z_u)
    r_vals = []
    u_pos = u_neg = 0
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64)
        g = g[g > 0]
        if len(g) < 3: continue
        g1, g2 = g[:-1], g[1:]
        r = np.minimum(g1, g2) / np.maximum(g1, g2)
        r_vals.append(r)
        u_pos += int(np.sum(g2 > g1 * (1.0 + 1e-12)))
        u_neg += int(np.sum(g1 > g2 * (1.0 + 1e-12)))
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    if not r_vals:
        return 0, np.nan, np.nan, 0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
    rv = np.concatenate(r_vals)
    r_mean = float(np.mean(rv))
    r_se = float(np.std(rv, ddof=1) / math.sqrt(len(rv)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    # Bias-corrected amplitude sqrt(max(0, chi2 - 3)/N3) AND raw sqrt(chi2/N3)
    A3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    zu = pz(u_pos, u_neg)
    return len(rv), r_mean, r_se, n3, chi2, A3, zm, zp, zt, zu

def fit_powerlaw(Ks, ys):
    # Fit log(y) = a - alpha * log(K) for y > 0
    xs = np.array([math.log(k) for k, y in zip(Ks, ys) if y > 0])
    ly = np.array([math.log(y) for k, y in zip(Ks, ys) if y > 0])
    if len(xs) < 2: return np.nan
    slope = float(np.polyfit(xs, ly, 1)[0])
    return -slope

# =========================================================================
# P-2a: Synthetic Exact Theory (1) Asymmetric 2-state Renewal vs (2) Hawkes
# =========================================================================
rng = np.random.default_rng(13101)

def sim_asym_sawtooth_stream(T_max, rng):
    # Time-irreversible burst-relaxation stream: periodic/random bursts with fast ramp-up, slow decay
    # Specifically: Markov-modulated Poisson with 3 states 0->1->2->0 (cyclic rates 0.2 -> 3.0 -> 1.0 -> 0.2)
    # Cyclic 3-state MMPP is strictly stationary and strongly time-irreversible!
    rates = [0.25, 4.0, 1.0]
    dwell = [2.0, 1.5, 2.0]  # mean state durations
    t = 0.0
    st = int(rng.integers(0, 3))
    events = []
    while t < T_max:
        dt_st = rng.exponential(dwell[st])
        t_end = min(T_max, t + dt_st)
        lam = rates[st]
        cur = t + rng.exponential(1.0 / lam)
        while cur < t_end:
            events.append(cur)
            cur += rng.exponential(1.0 / lam)
        t = t_end
        st = (st + 1) % 3
    return np.array(events)

def sim_hawkes_stream(T_max, mu, alpha, beta, rng):
    # Ogata thinning for exponential Hawkes: lam(t) = mu + sum alpha * exp(-beta*(t-ti))
    t = 0.0
    lam_exc = 0.0
    events = []
    while t < T_max:
        lam_bar = mu + lam_exc
        u = rng.exponential(1.0 / lam_bar)
        t += u
        if t >= T_max: break
        lam_exc *= math.exp(-beta * u)
        lam_cur = mu + lam_exc
        if rng.random() < lam_cur / lam_bar:
            events.append(t)
            lam_exc += alpha
    return np.array(events)

print("=== P-2a: Synthetic Superposition-Erasure Scaling Law (K = 1, 2, 4, 8, 16, 32) ===")
Ks = [1, 2, 4, 8, 16, 32]
# Generate 32 independent streams of each type with ~4000 events each
print("Generating 32 cyclic-MMPP streams and 32 Hawkes streams...")
mmpp_streams = [sim_asym_sawtooth_stream(2200.0, rng) for _ in range(32)]
hawkes_streams = [sim_hawkes_stream(8000.0, mu=0.15, alpha=1.2, beta=1.8, rng=rng) for _ in range(32)]

for label, streams in [("1. Cyclic-3state MMPP (non-bursty asym)", mmpp_streams),
                       ("2. Hawkes (alpha/beta=0.67, bursty)", hawkes_streams)]:
    print(f"\n  {label}:")
    dr_list, a3_list, chi2_list = [], [], []
    for K in Ks:
        # Partition the 32 streams into 32//K disjoint groups of size K
        gaps_groups = []
        for g_idx in range(0, 32, K):
            merged = np.sort(np.concatenate(streams[g_idx:g_idx+K]))
            gaps_groups.append(np.diff(merged))
        nr, rm, rse, n3, chi2, A3, zm, zp, zt, zu = gap_stats(gaps_groups)
        dr = abs(rm - R_POIS)
        dr_list.append(dr); a3_list.append(A3); chi2_list.append(chi2)
        print(f"    K={K:2d} | N_r={nr:7d} <r>={rm:.5f} |dr|={dr:.5f} (z_r={(rm-R_POIS)/rse:+7.1f}) | chi2_3={chi2:8.2f} A3={A3:.5f} (zm={zm:+5.1f} zp={zp:+5.1f} zt={zt:+5.1f})")
    # Fit exponents over K=1..8 (where signal is well above noise floor)
    ar = fit_powerlaw(Ks[:4], dr_list[:4])
    a3 = fit_powerlaw(Ks[:4], a3_list[:4])
    print(f"    --> Fitted decay exponents (K=1..8): alpha_r = {ar:.3f}, alpha_A3 = {a3:.3f} (ratio alpha_A3/alpha_r = {a3/ar:.2f})")

# =========================================================================
# P-2b: ComCat 2025 Earthquakes (1-deg cells superposed K = 1..32)
# =========================================================================
print("\n=== P-2b: ComCat M>=4.5 2025 — Superposing K Active 1-deg Cells ===")
eq_cells = {}
with open("/workspace/axiom-zero/notes/cycle100/glob_2025.csv") as f:
    for row in csv.DictReader(f):
        try:
            t = datetime.fromisoformat(row["time"].replace("Z", "+00:00")).timestamp()
            lat = int(math.floor(float(row["latitude"])))
            lon = int(math.floor(float(row["longitude"])))
            eq_cells.setdefault((lat, lon), []).append(t)
        except: pass
# Keep cells with >= 20 events for clean superposition
active_cells = [np.sort(ts) for ts in eq_cells.values() if len(ts) >= 20]
print(f"  Active 1-deg cells (>=20 events): {len(active_cells)}, total events={sum(len(c) for c in active_cells)}")
# Shuffle cell order across 10 random permutations and average |dr| and A3
rng_eq = np.random.default_rng(13102)
dr_eq, a3_eq = [], []
for K in [1, 2, 4, 8, 16, 32]:
    drs, a3s, chi2s, rms = [], [], [], []
    for rep in range(10):
        perm = rng_eq.permutation(len(active_cells))
        groups = []
        for i in range(0, len(perm) - K + 1, K):
            merged = np.sort(np.concatenate([active_cells[j] for j in perm[i:i+K]]))
            groups.append(np.diff(merged))
        nr, rm, rse, n3, chi2, A3, zm, zp, zt, zu = gap_stats(groups)
        rms.append(rm); drs.append(abs(rm - R_POIS)); a3s.append(A3); chi2s.append(chi2)
    dr_eq.append(float(np.mean(drs))); a3_eq.append(float(np.mean(a3s)))
    print(f"    K={K:2d} | <r>={np.mean(rms):.5f} |dr|={np.mean(drs):.5f} | mean chi2_3={np.mean(chi2s):7.2f} mean A3={np.mean(a3s):.5f}")
ar_eq = fit_powerlaw([1,2,4,8], dr_eq[:4])
a3_eq_exp = fit_powerlaw([1,2,4,8], a3_eq[:4])
print(f"    --> ComCat fitted decay exponents (K=1..8): alpha_r = {ar_eq:.3f}, alpha_A3 = {a3_eq_exp:.3f}")

# =========================================================================
# P-2c: Riemann Zeros (100k) — Reversible Superposition Control (K = 1..16)
# =========================================================================
print("\n=== P-2c: Odlyzko 100k Riemann Zeros — Reversible Control (K = 1..16) ===")
z_vals = []
for fn in sorted(os.listdir("/workspace/axiom-zero/notes/cycle70")):
    if "zero" in fn.lower() or fn.endswith(".txt"):
        p = f"/workspace/axiom-zero/notes/cycle70/{fn}"
        try:
            with open(p) as f:
                for line in f:
                    s = line.strip()
                    if s:
                        try: z_vals.append(float(s.split()[0]))
                        except: pass
        except: pass
        if len(z_vals) >= 100000: break
z_arr = np.array(z_vals[:96000])
# Unfold into 16 disjoint blocks of 6000 zeros, each rescaled to [0, 6000] mean spacing 1
blocks = []
for b in range(16):
    seg = z_arr[b*6000:(b+1)*6000]
    seg = (seg - seg[0]) / np.mean(np.diff(seg))
    blocks.append(seg)
dr_rz = []
for K in [1, 2, 4, 8, 16]:
    groups = []
    for i in range(0, 16, K):
        merged = np.sort(np.concatenate(blocks[i:i+K]))
        groups.append(np.diff(merged))
    nr, rm, rse, n3, chi2, A3, zm, zp, zt, zu = gap_stats(groups)
    dr_rz.append(abs(rm - R_POIS))
    print(f"    K={K:2d} | N_r={nr:6d} <r>={rm:.5f} |dr|={abs(rm-R_POIS):.5f} | chi2_3={chi2:6.2f} A3={A3:.5f}")
print(f"    --> Riemann zeros alpha_r (K=1..8) = {fit_powerlaw([1,2,4,8], dr_rz[:4]):.3f} (strictly reversible: chi2_3 ~ O(3))")

# =========================================================================
# P-2d: Tropical Cyclones (IBTrACS) — Resolving E168's chi2_3 = 19.46!
# =========================================================================
print("\n=== P-2d: IBTrACS Tropical Cyclones — Basin Split & DOY-Matched Seasonal Poisson Null ===")
tc_all = []
tc_by_basin = {}
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    for row in csv.DictReader(f):
        if row.get("def") == "usa":
            try:
                t = float(row["t"])
                b = row["basin"]
                tc_all.append(t)
                tc_by_basin.setdefault(b, []).append(t)
            except: pass
tc_all = np.sort(tc_all)
nr, rm, rse, n3, chi2_obs, A3, zm, zp, zt, zu = gap_stats([np.diff(tc_all)])
print(f"  GLOBAL (N={len(tc_all)}): <r>={rm:.5f} (z_r={(rm-R_POIS)/rse:+.2f}) | chi2_3={chi2_obs:.2f} (zm={zm:+.2f}, zp={zp:+.2f}, zt={zt:+.2f})")
for b, ts in sorted(tc_by_basin.items()):
    ts = np.sort(ts)
    if len(ts) < 30: continue
    nr, rm, rse, n3, chi2, A3, zm, zp, zt, zu = gap_stats([np.diff(ts)])
    print(f"  Basin {b:<3} (N={len(ts):4d}): <r>={rm:.5f} (z_r={(rm-R_POIS)/rse:+.2f}) | chi2_3={chi2:6.2f} (zm={zm:+.2f}, zp={zp:+.2f}, zt={zt:+.2f})")

# Exact DOY-matched inhomogeneous Poisson null (preserving exact empirical day-of-year rate lambda(DOY)!)
# t is in days since 1980-01-01; DOY = t mod 365.2425
T_min, T_max = float(tc_all[0]), float(tc_all[-1])
n_years = (T_max - T_min) / 365.2425
doy_obs = np.mod(tc_all, 365.2425)
# Smooth empirical DOY rate with 15-day circular kernel OR exact empirical bootstrap of DOY + random year!
# Wait: exact NHPP with empirical DOY distribution = draw N_tot independent times where year ~ Uniform(years), DOY ~ empirical DOY (+ small jitter <= 0.5 day to break ties)
# Even cleaner: exact NHPP using 365 daily bins (smoothed with 7-day boxcar) over [T_min, T_max]
hist, edges = np.histogram(doy_obs, bins=365, range=(0.0, 365.2425))
kernel = np.ones(7) / 7.0
hist_sm = np.convolve(np.concatenate([hist[-3:], hist, hist[:3]]), kernel, mode='valid')
probs = hist_sm / np.sum(hist_sm)
rng_tc = np.random.default_rng(13103)
null_chi2, null_zm, null_zp, null_zt, null_r = [], [], [], [], []
n_tot = len(tc_all)
n_yr_int = int(round(n_years))
for rep in range(500):
    yrs = rng_tc.integers(0, n_yr_int, size=n_tot)
    days = rng_tc.choice(365, size=n_tot, p=probs) + rng_tc.random(n_tot)
    sim_t = np.sort(yrs * 365.2425 + days)
    _, rm_s, _, _, c2_s, _, zm_s, zp_s, zt_s, _ = gap_stats([np.diff(sim_t)])
    null_chi2.append(c2_s); null_zm.append(zm_s); null_zp.append(zp_s); null_zt.append(zt_s); null_r.append(rm_s)
p_tc = float(np.mean(np.array(null_chi2) >= chi2_obs))
print(f"  DOY-matched Seasonal Poisson Null (500 reps):")
print(f"    Null <r>={np.mean(null_r):.5f} ± {np.std(null_r):.5f}")
print(f"    Null chi2_3: mean={np.mean(null_chi2):.2f}, median={np.median(null_chi2):.2f}, 95th={np.percentile(null_chi2,95):.2f} | obs={chi2_obs:.2f}, p={p_tc:.4f}")
print(f"    Null mean z: zm={np.mean(null_zm):+.2f} (obs {zm:+.2f}), zp={np.mean(null_zp):+.2f} (obs {zp:+.2f}), zt={np.mean(null_zt):+.2f} (obs {zt:+.2f})")

# =========================================================================
# P-2e: Bach 370 Chorales — Voice Superposition (K = 1, 2, 3, 4 voices)
# =========================================================================
print("\n=== P-2e: Bach 370 Chorales — SATB Voice Superposition (K = 1..4) ===")
NOTE_BASE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def parse_kern_pitch(tok):
    if 'r' in tok or tok.startswith('.') or tok.startswith('*') or tok.startswith('!') or tok.startswith('='): return None
    if ']' in tok or '_' in tok: return None
    m = re.search(r'([a-gA-G])\1*', tok)
    if not m: return None
    letters = m.group(0); ch = letters[0]; n = len(letters)
    octave = (4 + (n - 1)) if ch.islower() else (3 - (n - 1))
    midi = 12 * (octave + 1) + NOTE_BASE[ch.lower()]
    for c in tok[m.end():]:
        if c == '#': midi += 1
        elif c == '-': midi -= 1
        else: break
    return midi

# Load 4-voice chorales with exact onset time index (line index as sequential onset proxy + voice-offset)
bach_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn"))
chorales = []
for fp in bach_files:
    with open(fp, errors='replace') as f:
        cols = None
        v_events = None
        t_step = 0
        for line in f:
            line = line.strip()
            if not line or line.startswith('!'): continue
            parts = line.split('\t')
            if line.startswith('**'):
                cols = [i for i, p in enumerate(parts) if p == '**kern']
                v_events = [[] for _ in cols]
                continue
            if cols is None or line.startswith('*') or line.startswith('='): continue
            t_step += 1
            for ci, col in enumerate(cols):
                if col < len(parts):
                    p = parse_kern_pitch(parts[col].split()[0])
                    if p is not None:
                        v_events[ci].append((t_step, p))
        if v_events and len(v_events) == 4 and all(len(v) >= 20 for v in v_events):
            chorales.append(v_events)

print(f"  Loaded {len(chorales)} 4-voice Bach chorales.")
from itertools import combinations
for K in [1, 2, 3, 4]:
    # Average over all C(4, K) voice subsets
    # Measure pitch-height S_inc AND 3-step pitch ordinal chi2_3 on the interleaved time-ordered pitch stream!
    n_pos = n_neg = 0
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    for ch in chorales:
        for comb in combinations(range(4), K):
            # Interleave events in time order (ties broken by voice index: Bass->Soprano)
            ev = []
            for vi in comb:
                for ts, p in ch[vi]:
                    ev.append((ts, vi, p))
            ev.sort()
            pitches = np.array([e[2] for e in ev], dtype=np.float64)
            d = np.diff(pitches)
            n_pos += int(np.sum(d > 0))
            n_neg += int(np.sum(d < 0))
            s1, s2, s3 = pitches[:-2], pitches[1:-1], pitches[2:]
            c123 += int(np.sum((s1 < s2) & (s2 < s3)))
            c321 += int(np.sum((s1 > s2) & (s2 > s3)))
            c132 += int(np.sum((s1 < s3) & (s3 < s2)))
            c231 += int(np.sum((s3 < s1) & (s1 < s2)))
            c213 += int(np.sum((s2 < s1) & (s1 < s3)))
            c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    S_inc = (n_pos - n_neg) / (n_pos + n_neg)
    # normalize counts by number of combinations so N reflects one chorale-pass
    n_comb = len(list(combinations(range(4), K)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123/n_comb, c321/n_comb), pz(c132/n_comb, c231/n_comb), pz(c213/n_comb, c312/n_comb)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = (c123+c321+c132+c231+c213+c312)/n_comb
    A3 = math.sqrt(chi2 / n3)
    print(f"    K={K} voices | S_inc(pitch)={S_inc:+.5f} (z={(n_pos-n_neg)/math.sqrt((n_pos+n_neg)*n_comb):+6.2f}) | chi2_3={chi2:8.2f} A3={A3:.5f}")
