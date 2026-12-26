import csv, math
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0

def stats_from_cm(cm, npos_m, nneg_m, N_events):
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(cm[0], cm[1]), pz(cm[2], cm[3]), pz(cm[4], cm[5])
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = float(np.sum(cm))
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    sinc = (npos_m - nneg_m) / (npos_m + nneg_m) if (npos_m + nneg_m) > 0 else 0.0
    return {"N": N_events, "n3": n3, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "a3": a3, "sinc": sinc}

def conditioned_triplet_stats(events, cond_fn, rng, M=100, half_w=0.125):
    # events: list of tuples (td, month, omi_amp, basin, phase)
    times = np.array([e[0] for e in events], dtype=np.float64)
    cnt_sum = np.zeros(6, dtype=np.float64)
    npos_sum = 0.0; nneg_sum = 0.0
    for _ in range(M):
        tj = times + rng.uniform(-half_w, half_w, size=len(times))
        order = np.argsort(tj)
        ts = tj[order]
        g = np.diff(ts)
        c = np.zeros(6, dtype=np.float64)
        npos = 0; nneg = 0
        for i in range(len(g) - 2):
            ev4 = (events[order[i]], events[order[i+1]], events[order[i+2]], events[order[i+3]])
            if not cond_fn(ev4): continue
            s1, s2, s3 = g[i], g[i+1], g[i+2]
            if s1 < s2 < s3: c[0] += 1
            elif s1 > s2 > s3: c[1] += 1
            elif s1 < s3 < s2: c[2] += 1
            elif s3 < s1 < s2: c[3] += 1
            elif s2 < s1 < s3: c[4] += 1
            elif s2 < s3 < s1: c[5] += 1
            if s2 > s1: npos += 1
            elif s2 < s1: nneg += 1
        cnt_sum += c; npos_sum += npos; nneg_sum += nneg
    return stats_from_cm(cnt_sum / M, npos_sum / M, nneg_sum / M, len(events))

def gap_decomp(g, rng, n_perm=30):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r_obs = float(np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
    rp_list = [float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
               for gp in (rng.permutation(g) for _ in range(n_perm))]
    r_gp = float(np.mean(rp_list))
    rho1 = float(np.corrcoef(g[:-1], g[1:])[0, 1]) if len(g) > 2 and np.std(g) > 0 else 0.0
    return {"n_pairs": len(g)-1, "r_obs": r_obs, "r_gp": r_gp, "dmarg": r_gp - R_EXP, "dord": r_obs - r_gp, "se_gp": float(np.std(rp_list)), "rho1": rho1}

rng = np.random.default_rng(13599)

# =========================================================================
# V1: Exact E172 Unbroken-Stream Triplet Conditioning for F1 (dP/dt, SH-only, Phases)
# =========================================================================
print("=== V1: Exact Unbroken-Stream Triplet Conditioning (Apples-to-Apples with E172) ===")
omi = {}
with open("/workspace/axiom-zero/notes/cycle134/omi_7921.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 7: omi[(int(p[0]), int(p[1]), int(p[2]))] = (float(p[4]), float(p[5]), float(p[6]))
with open("/workspace/axiom-zero/notes/cycle134/omi_9126.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 6:
            k = (int(p[0]), int(p[1]), int(p[2]))
            if k not in omi: omi[k] = (float(p[3]), float(p[4]), float(p[5]))

def omi_phase_wh04(pc1, pc2):
    ang = math.degrees(math.atan2(-pc1, pc2))
    if ang < 0: ang += 360.0
    return int(((ang - 180.0) % 360.0) // 45.0) + 1

t0 = datetime(1980, 1, 1, tzinfo=timezone.utc)
storms = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    reader = csv.DictReader(f); next(reader)
    for r in reader:
        if r.get("TRACK_TYPE", "").strip() != "main": continue
        sid = r["SID"].strip()
        try: dt = datetime.strptime(r["ISO_TIME"].strip(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        except: continue
        td = (dt - t0).total_seconds() / 86400.0
        basin = r["BASIN"].strip() or "NA"
        def pf(k):
            try: return float(r.get(k, "").strip())
            except: return math.nan
        uw, ww, up, wp = pf("USA_WIND"), pf("WMO_WIND"), pf("USA_PRES"), pf("WMO_PRES")
        if sid not in storms:
            storms[sid] = {"basin": basin, "u34": None, "u34_dt": None, "w34": None, "w34_dt": None, "up_pts": [], "wp_pts": []}
        s = storms[sid]
        if s["u34"] is None and not math.isnan(uw) and uw >= 34.0: s["u34"], s["u34_dt"] = td, dt
        if s["w34"] is None and not math.isnan(ww) and ww >= 34.0: s["w34"], s["w34_dt"] = td, dt
        if not math.isnan(up): s["up_pts"].append((td, dt, up))
        if not math.isnan(wp): s["wp_pts"].append((td, dt, wp))

def first_deepening(pts, thresh):
    pts.sort(key=lambda x: x[0])
    by_q = {round(t*4): (t, dt, p) for t, dt, p in pts}
    for t, dt, p in pts:
        q0 = round(t*4) - 4
        if q0 in by_q and p - by_q[q0][2] <= -thresh: return t, dt
    return None, None

for s in storms.values():
    for th in (5, 8):
        s[f"udp{th}"], s[f"udp{th}_dt"] = first_deepening(s["up_pts"], th)
        s[f"wdp{th}"], s[f"wdp{th}_dt"] = first_deepening(s["wp_pts"], th)

def build_evs(tk, dtk, basin_filter=None):
    evs = []
    for s in storms.values():
        if basin_filter and s["basin"] not in basin_filter: continue
        if s[tk] is not None and s[dtk] is not None:
            dt = s[dtk]
            om = omi.get((dt.year, dt.month, dt.day))
            if om: evs.append((s[tk], dt.month, om[2], s["basin"], omi_phase_wh04(om[0], om[1])))
    evs.sort(key=lambda x: x[0])
    return evs

sh_act_fn = lambda ev4: ev4[0][1] in (12,1,2,3) and np.mean([e[2] for e in ev4]) >= 1.0
sh_qui_fn = lambda ev4: ev4[0][1] in (12,1,2,3) and np.mean([e[2] for e in ev4]) < 1.0
nh_act_fn = lambda ev4: ev4[0][1] in (8,9,10) and np.mean([e[2] for e in ev4]) >= 1.0
nh_qui_fn = lambda ev4: ev4[0][1] in (8,9,10) and np.mean([e[2] for e in ev4]) < 1.0

for label, tk, dtk, bf in [
    ("USA>=34kt (Global stream)", "u34", "u34_dt", None),
    ("USA>=34kt (SH basins SI+SP only)", "u34", "u34_dt", {"SI","SP"}),
    ("WMO>=34kt (Global stream)", "w34", "w34_dt", None),
    ("WMO>=34kt (SH basins SI+SP only)", "w34", "w34_dt", {"SI","SP"}),
    ("USA dP/24h<=-5 (Global)", "udp5", "udp5_dt", None),
    ("USA dP/24h<=-8 (Global)", "udp8", "udp8_dt", None),
    ("WMO dP/24h<=-5 (Global)", "wdp5", "wdp5_dt", None),
    ("WMO dP/24h<=-8 (Global)", "wdp8", "wdp8_dt", None),
]:
    evs = build_evs(tk, dtk, bf)
    sa = conditioned_triplet_stats(evs, sh_act_fn, rng, M=80)
    sq = conditioned_triplet_stats(evs, sh_qui_fn, rng, M=80)
    na = conditioned_triplet_stats(evs, nh_act_fn, rng, M=80)
    nq = conditioned_triplet_stats(evs, nh_qui_fn, rng, M=80)
    print(f"  {label:33s} | SH_Act: n3={sa['n3']:5.0f} chi2={sa['chi2']:5.2f}({sa['sinc']:+.3f}) | SH_Qui: chi2={sq['chi2']:5.2f} | NH_Act: chi2={na['chi2']:5.2f} | NH_Qui: chi2={nq['chi2']:5.2f}({nq['sinc']:+.3f})")

# Check OMI phase quadrants on UNBROKEN USA>=34kt SH Peak Active!
evs_u34 = build_evs("u34", "u34_dt", None)
print("  Unbroken USA>=34kt SH Peak Active by OMI phase of onset ev4[0]:")
for qn, ps in [("P1-2 (W.Hemi/Afr)", {1,2}), ("P3-4 (IndOc/MC)", {3,4}), ("P5-6 (MC/WPac)", {5,6}), ("P7-8 (WPac/WHem)", {7,8})]:
    st = conditioned_triplet_stats(evs_u34, lambda ev4, ps=ps: ev4[0][1] in (12,1,2,3) and np.mean([e[2] for e in ev4]) >= 1.0 and ev4[0][4] in ps, rng, M=80)
    print(f"    {qn:18s} | n3={st['n3']:5.0f} | chi2={st['chi2']:5.2f} | s_inc={st['sinc']:+.4f}")

# =========================================================================
# V2: Cysteine (C) Universal Prokaryotic Q4 (Delta_r_ord ≈ -0.03) Mechanism Test
# =========================================================================
print("\n=== V2: Cysteine (C) Universal Prokaryotic Q4 Mechanism (CxxC Dimer Collapse) ===")
CODON = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G',
}
def load_all_prots(path):
    prots = []; seq = []
    with open(path) as f:
        for line in f:
            if line.startswith(">"):
                if seq:
                    s = "".join(seq).upper()
                    aa = "".join(CODON.get(s[i:i+3], "") for i in range(0, len(s)-2, 3)).split("*")[0]
                    if len(aa) >= 100: prots.append(aa)
                    seq = []
            else: seq.append(line.strip())
    if seq:
        s = "".join(seq).upper()
        aa = "".join(CODON.get(s[i:i+3], "") for i in range(0, len(s)-2, 3)).split("*")[0]
        if len(aa) >= 100: prots.append(aa)
    return prots

def cys_test(prots, collapse_max_gap=0):
    obs_s = 0.0; gp_s = 0.0; n_p = 0; short_cnt = defaultdict(int); alt_sl = 0; total_g = 0
    for p in prots:
        idx = [i for i, ch in enumerate(p) if ch == 'C']
        if collapse_max_gap > 0 and len(idx) >= 2:
            # Collapse any consecutive C within <= collapse_max_gap into a single cluster center
            collapsed = [idx[0]]
            for x in idx[1:]:
                if x - collapsed[-1] > collapse_max_gap:
                    collapsed.append(x)
            idx = collapsed
        if len(idx) < 5: continue
        g = np.diff(idx)
        for v in g:
            if v <= 6: short_cnt[int(v)] += 1
            total_g += 1
        r = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
        obs_s += float(np.sum(r)); n_p += len(r)
        # Count short-long alternations (one <= 5, other >= 15)
        alt_sl += int(np.sum(((g[:-1] <= 5) & (g[1:] >= 15)) | ((g[:-1] >= 15) & (g[1:] <= 5))))
        for _ in range(25):
            gp = rng.permutation(g)
            gp_s += float(np.sum(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))) / 25.0
    dord = (obs_s - gp_s) / n_p if n_p else 0.0
    return dord, n_p, short_cnt, alt_sl / n_p if n_p else 0.0

for sp, path in [
    ("E. coli (ALL)", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B. subtilis (ALL)", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("M. jannaschii (ALL)", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
]:
    prots = load_all_prots(path)
    d0, n0, sc0, alt0 = cys_test(prots, 0)
    d3, n3, _, _ = cys_test(prots, 3)   # collapse CC, CxC, CxxC (g<=3)
    d5, n5, _, _ = cys_test(prots, 5)   # collapse up to CxxxxC (g<=5)
    print(f"  {sp:20s} (Np={len(prots):4d}) | Raw: pairs={n0:5d} d_ord={d0:+.5f} (g=2:{sc0[2]}, g=3:{sc0[3]}, g=4:{sc0[4]}) | Collapse g<=3: d_ord={d3:+.5f} ({100*(1-d3/d0):.1f}% gone) | Collapse g<=5: d_ord={d5:+.5f} ({100*(1-d5/d0):.1f}% gone)")

# =========================================================================
# V3: SPC Tornadoes >=10/day Seasonal-Matched Null Test
# =========================================================================
print("\n=== V3: SPC Tornadoes >=10/day Calendar-Day Year-Shuffle Null ===")
daily_counts = defaultdict(int)
with open("/workspace/axiom-zero/notes/cycle99/torn.csv") as f:
    for r in csv.DictReader(f):
        try:
            if int(r["mag"]) >= 0: daily_counts[r["date"]] += 1
        except: pass

t0_t = datetime(1950, 1, 1)
outbreak_dates = [datetime.strptime(d, "%Y-%m-%d") for d, c in daily_counts.items() if c >= 10]
outbreak_dates.sort()
obs_days = np.array([(d - t0_t).days for d in outbreak_dates], dtype=np.float64)

def motif_chi2_sinc(days):
    dj = np.sort(days + rng.uniform(-0.5, 0.5, size=len(days)))
    g = np.diff(dj)
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c = [int(np.sum((s1<s2)&(s2<s3))), int(np.sum((s1>s2)&(s2>s3))),
         int(np.sum((s1<s3)&(s3<s2))), int(np.sum((s3<s1)&(s1<s2))),
         int(np.sum((s2<s1)&(s1<s3))), int(np.sum((s2<s3)&(s3<s1)))]
    pz = lambda a,b: (a-b)/math.sqrt(a+b) if (a+b)>0 else 0.0
    chi2 = pz(c[0],c[1])**2 + pz(c[2],c[3])**2 + pz(c[4],c[5])**2
    d = np.diff(g)
    sinc = (np.sum(d>0) - np.sum(d<0)) / (np.sum(d>0) + np.sum(d<0))
    return chi2, float(sinc)

obs_res = [motif_chi2_sinc(obs_days) for _ in range(100)]
obs_chi2 = float(np.mean([x[0] for x in obs_res]))
obs_sinc = float(np.mean([x[1] for x in obs_res]))

# Null: preserve exact calendar day-of-year (DOY) of every outbreak, randomly reassign its year uniformly among 1950-2024!
# This preserves the EXACT seasonal envelope (spring ramp-up & summer cutoff) while destroying multi-day synoptic weather fronts!
doys = np.array([d.timetuple().tm_yday for d in outbreak_dates])
years_pool = np.arange(1950, 2025)
null_chi2s = []; null_sincs = []
for _ in range(300):
    ry = rng.choice(years_pool, size=len(doys), replace=True)
    syn_days = (ry - 1950) * 365.25 + doys
    c2, si = motif_chi2_sinc(syn_days)
    null_chi2s.append(c2); null_sincs.append(si)
p_val = float(np.mean(np.array(null_chi2s) >= obs_chi2))
print(f"  Observed >=10/day (N={len(obs_days)}): chi2={obs_chi2:.2f}, s_inc={obs_sinc:+.4f}")
print(f"  DOY-matched Seasonal Null (300 reps): mean chi2={np.mean(null_chi2s):.2f} (sd={np.std(null_chi2s):.2f}), mean s_inc={np.mean(null_sincs):+.4f}, p={p_val:.4f}")

# =========================================================================
# V4a: Asymptotic Eratosthenes Sieve Convergence (q <= 17, 50, 100, 300, 1000)
# =========================================================================
print("\n=== V4a: Asymptotic Eratosthenes Sieve Convergence on [10^4, 1.5*10^6] ===")
N_MIN, N_MAX = 10000, 1500000
is_p = np.ones(N_MAX + 1, dtype=bool); is_p[:2] = False
for i in range(2, int(N_MAX**0.5) + 1):
    if is_p[i]: is_p[i*i::i] = False
small_primes = np.nonzero(is_p[:1250])[0]
true_primes = np.nonzero(is_p)[0]
true_primes = true_primes[true_primes >= N_MIN]
st_true = gap_decomp(np.diff(true_primes), rng, n_perm=30)
print(f"  TRUE PRIMES: d_ord={st_true['dord']:+.5f}, rho1={st_true['rho1']:+.5f}")

n_arr = np.arange(N_MIN, N_MAX + 1, dtype=np.int64)
inv_ln = 1.0 / np.log(n_arr.astype(np.float64))
for qmax in [17, 50, 100, 300, 600, 1000]:
    qs = small_primes[small_primes <= qmax]
    mask = np.ones(len(n_arr), dtype=bool)
    ratio = 1.0
    for q in qs:
        mask &= (n_arr % q != 0)
        ratio *= q / (q - 1.0)
    cand = n_arr[mask]
    # Note: for large qmax, Mertens' theorem gives ratio ~ e^gamma * ln(qmax), so cap p <= 1.0
    # Better: match EXACT target count len(true_primes) by scaling inv_ln[mask] so mean prob matches true density!
    w = inv_ln[mask]
    probs = np.minimum(1.0, w * (len(true_primes) / np.sum(w)))
    dords = []; rhos = []
    for _ in range(8):
        sel = cand[rng.random(len(cand)) < probs]
        gd = gap_decomp(np.diff(sel), rng, n_perm=10)
        dords.append(gd["dord"]); rhos.append(gd["rho1"])
    md = float(np.mean(dords)); sd = float(np.std(dords) / math.sqrt(len(dords)))
    print(f"  Sieve q<={qmax:4d} ({len(qs):3d} primes, cand={len(cand):6d}) | d_ord={md:+.5f}+-{sd:.5f} ({100*md/st_true['dord']:5.1f}% of primes) | rho1={np.mean(rhos):+.5f}")

# =========================================================================
# V4b: Standard Map K=0.971635 — KAM Torus vs Chaotic Sea Orbit
# =========================================================================
print("\n=== V4b: Standard Map K=0.971635 — KAM Torus vs Chaotic Sea ===")
TWO_PI = 2.0 * math.pi
K = 0.971635
for lab, p0, th0, box in [
    ("KAM Torus (p0=0.5, th0=pi)", 0.5, 3.14159, lambda p, th: 2.8 < th < 3.5 and p < 1.0),
    ("Chaotic Sea near (0,0) (p0=0.02, th0=0.02)", 0.02, 0.02, lambda p, th: (th < 0.35 or th > TWO_PI-0.35) and (p < 0.35 or p > TWO_PI-0.35)),
    ("Chaotic Sea K=1.5 near (0,0)", 0.02, 0.02, lambda p, th: (th < 0.35 or th > TWO_PI-0.35) and (p < 0.35 or p > TWO_PI-0.35)),
]:
    KK = 1.5 if "K=1.5" in lab else K
    p, th = p0, th0
    hits = []
    for t in range(500000):
        p = (p + KK * math.sin(th)) % TWO_PI
        th = (th + p) % TWO_PI
        if box(p, th): hits.append(t)
    g = np.diff(hits)
    gd = gap_decomp(g, rng, n_perm=20)
    uniq = len(np.unique(g))
    print(f"  {lab:44s} | hits={len(hits):6d} uniq_g={uniq:4d} max_g={int(np.max(g)):5d} | d_marg={gd['dmarg']:+.5f} | d_ord={gd['dord']:+.5f} | rho1={gd['rho1']:+.5f}")
