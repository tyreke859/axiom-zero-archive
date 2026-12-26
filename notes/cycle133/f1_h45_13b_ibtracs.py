import csv, math, itertools
from collections import defaultdict, Counter
from datetime import datetime, timezone
import numpy as np

# =========================================================================
# F1 (Cycle 133): H45.13b Survivor Follow-up — IBTrACS Cross-Basin Coupling
# =========================================================================

def motif_stats(g):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 4:
        return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3)))
    c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2)))
    c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3)))
    c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    if n3 == 0:
        return None
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    s_inc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    r = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
    return {
        "n": len(g) + 1, "n3": n3, "r": float(np.mean(r)),
        "chi2": chi2, "zm": zm, "zp": zp, "zt": zt,
        "a3": math.sqrt(chi2 / n3), "s_inc": s_inc,
        "counts": np.array([c123, c321, c132, c231, c213, c312], dtype=np.float64),
    }

def jitter_stats(times, rng, M=200, half_w=0.125):
    times = np.asarray(times, dtype=np.float64)
    if len(times) < 10:
        return None
    cnt_sum = np.zeros(6, dtype=np.float64)
    sincs, rs = [], []
    for _ in range(M):
        tj = np.sort(times + rng.uniform(-half_w, half_w, size=len(times)))
        st = motif_stats(np.diff(tj))
        if st is None: continue
        cnt_sum += st["counts"]
        sincs.append(st["s_inc"]); rs.append(st["r"])
    if not sincs: return None
    cm = cnt_sum / len(sincs)
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(cm[0], cm[1]), pz(cm[2], cm[3]), pz(cm[4], cm[5])
    chi2_mc = zm*zm + zp*zp + zt*zt
    n3 = float(np.sum(cm))
    a3_mc = math.sqrt(chi2_mc / n3) if n3 > 0 else 0.0
    return {
        "N": len(times), "n3": n3, "r": float(np.mean(rs)),
        "chi2_mc": chi2_mc, "zm": zm, "zp": zp, "zt": zt,
        "a3_mc": a3_mc, "s_inc": float(np.mean(sincs)), "cm": cm
    }

t0 = datetime(1980, 1, 1, tzinfo=timezone.utc)
storms = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    reader = csv.DictReader(f)
    next(reader) # skip units row
    for r in reader:
        if r.get("TRACK_TYPE", "").strip() != "main":
            continue
        sid = r["SID"].strip()
        iso = r["ISO_TIME"].strip()
        try:
            dt = datetime.strptime(iso, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        except Exception:
            continue
        td = (dt - t0).total_seconds() / 86400.0
        basin = r["BASIN"].strip()
        if basin == "": basin = "NA"
        u_ag = r.get("USA_AGENCY", "").strip()
        w_ag = r.get("WMO_AGENCY", "").strip()
        def pfloat(v):
            try: return float(v.strip())
            except: return math.nan
        uw = pfloat(r.get("USA_WIND", ""))
        ww = pfloat(r.get("WMO_WIND", ""))
        up = pfloat(r.get("USA_PRES", ""))
        if sid not in storms:
            storms[sid] = {
                "basin": basin, "year": dt.year, "first_t": td,
                "u34_t": None, "u50_t": None, "u64_t": None,
                "w34_t": None, "p995_t": None,
                "u_ag": u_ag, "w_ag": w_ag, "u34_dt": None
            }
        s = storms[sid]
        if not s["u_ag"] and u_ag: s["u_ag"] = u_ag
        if not s["w_ag"] and w_ag: s["w_ag"] = w_ag
        if s["u34_t"] is None and not math.isnan(uw) and uw >= 34.0:
            s["u34_t"] = td; s["u34_dt"] = dt
        if s["u50_t"] is None and not math.isnan(uw) and uw >= 50.0:
            s["u50_t"] = td
        if s["u64_t"] is None and not math.isnan(uw) and uw >= 64.0:
            s["u64_t"] = td
        if s["w34_t"] is None and not math.isnan(ww) and ww >= 34.0:
            s["w34_t"] = td
        if s["p995_t"] is None and not math.isnan(up) and up <= 995.0:
            s["p995_t"] = td

rng = np.random.default_rng(13301)

print("=== F1a: Agency, Threshold, Era & Hemisphere Decomposition ===")
def report(label, ts):
    st = jitter_stats(ts, rng, M=200)
    if st is None:
        print(f"  {label:<32} | N={len(ts):4d} (too few)")
        return None
    print(f"  {label:<32} | N={st['N']:4d} | chi2_mc={st['chi2_mc']:6.2f} (z={st['zm']:+.2f},{st['zp']:+.2f},{st['zt']:+.2f}) | A3={st['a3_mc']:.4f} | S_inc={st['s_inc']:+.4f} | <r>={st['r']:.4f}")
    return st

u34_all = [s for s in storms.values() if s["u34_t"] is not None]
report("ALL USA>=34kt (1980-2025)", [s["u34_t"] for s in u34_all])
report("ALL WMO>=34kt (1980-2025)", [s["w34_t"] for s in storms.values() if s["w34_t"] is not None])
report("ALL USA>=50kt", [s["u50_t"] for s in storms.values() if s["u50_t"] is not None])
report("ALL USA>=64kt (Hurricane)", [s["u64_t"] for s in storms.values() if s["u64_t"] is not None])
report("ALL USA_PRES<=995mb", [s["p995_t"] for s in storms.values() if s["p995_t"] is not None])

print("\n  -- By Agency / Basin Group (USA>=34kt) --")
report("NHC-only (NA+EP)", [s["u34_t"] for s in u34_all if s["basin"] in ("NA","EP")])
report("JTWC-only (WP+SI+SP+NI)", [s["u34_t"] for s in u34_all if s["basin"] in ("WP","SI","SP","NI")])
report("JTWC-NH (WP+NI)", [s["u34_t"] for s in u34_all if s["basin"] in ("WP","NI")])
report("JTWC-SH (SI+SP)", [s["u34_t"] for s in u34_all if s["basin"] in ("SI","SP")])
report("NH-all (NA+EP+WP+NI)", [s["u34_t"] for s in u34_all if s["basin"] in ("NA","EP","WP","NI")])
report("NA+WP (NHC+JTWC cross-ocean)", [s["u34_t"] for s in u34_all if s["basin"] in ("NA","WP")])
report("EP+WP (Pacific only)", [s["u34_t"] for s in u34_all if s["basin"] in ("EP","WP")])

print("\n  -- By Agency / Basin Group (WMO>=34kt) --")
w34_all = [s for s in storms.values() if s["w34_t"] is not None]
report("WMO NH-all (NA+EP+WP+NI)", [s["w34_t"] for s in w34_all if s["basin"] in ("NA","EP","WP","NI")])
report("WMO SH-all (SI+SP)", [s["w34_t"] for s in w34_all if s["basin"] in ("SI","SP")])
report("WMO NHC (NA+EP)", [s["w34_t"] for s in w34_all if s["basin"] in ("NA","EP")])
report("WMO non-NHC (WP+SI+SP+NI)", [s["w34_t"] for s in w34_all if s["basin"] in ("WP","SI","SP","NI")])

print("\n  -- By Era (USA>=34kt & WMO>=34kt) --")
report("USA>=34kt 1980-2002", [s["u34_t"] for s in u34_all if s["year"] <= 2002])
report("USA>=34kt 2003-2025", [s["u34_t"] for s in u34_all if s["year"] >= 2003])
report("WMO>=34kt 1980-2002", [s["w34_t"] for s in w34_all if s["year"] <= 2002])
report("WMO>=34kt 2003-2025", [s["w34_t"] for s in w34_all if s["year"] >= 2003])

print("\n  -- By Season Phase (USA>=34kt) --")
report("NH Peak (Aug-Oct)", [s["u34_t"] for s in u34_all if s["u34_dt"].month in (8,9,10)])
report("NH Shoulder (May-Jul,Nov)", [s["u34_t"] for s in u34_all if s["u34_dt"].month in (5,6,7,11)])
report("SH Peak (Dec-Mar)", [s["u34_t"] for s in u34_all if s["u34_dt"].month in (12,1,2,3)])

# -------------------------------------------------------------------------
# F1b: 3-Timescale Null Shuffles (exact coupling timescale)
# -------------------------------------------------------------------------
print("\n=== F1b: 3-Timescale Null Shuffles (USA>=34kt, 50 reps each) ===")
by_basin_yr = defaultdict(lambda: defaultdict(list))
by_yr = defaultdict(list)
for s in u34_all:
    dt = s["u34_dt"]
    y0 = (datetime(dt.year, 1, 1, tzinfo=timezone.utc) - t0).total_seconds() / 86400.0
    doy = s["u34_t"] - y0
    by_basin_yr[s["basin"]][dt.year].append(doy)
    by_yr[dt.year].append(doy)

years = sorted(by_yr.keys())
basins = sorted(by_basin_yr.keys())

def run_null(name, gen_fn, nrep=50):
    c2s, zms, zps, zts = [], [], [], []
    for _ in range(nrep):
        ts = gen_fn()
        st = jitter_stats(ts, rng, M=20)
        c2s.append(st["chi2_mc"]); zms.append(st["zm"]); zps.append(st["zp"]); zts.append(st["zt"])
    print(f"  {name:<38} | mean chi2_mc={np.mean(c2s):6.2f} (sd={np.std(c2s):4.2f}, p>=obs={np.mean(np.array(c2s)>=17.74):.3f}) | mean z=({np.mean(zms):+.2f},{np.mean(zps):+.2f},{np.mean(zts):+.2f})")

# 1) Independent basin-year shuffle (destroys cross-basin same-year alignment, preserves climatological DOY per basin)
def gen_indep_basin_yr():
    out = []
    for b in basins:
        perm_yrs = rng.permutation(years)
        for y_new, y_old in zip(years, perm_yrs):
            y0 = (datetime(y_new, 1, 1, tzinfo=timezone.utc) - t0).total_seconds() / 86400.0
            for doy in by_basin_yr[b][y_old]:
                out.append(y0 + doy)
    return out

# 2) Global whole-year shuffle (preserves within-year cross-basin alignment, destroys multi-year ENSO)
def gen_global_yr():
    out = []
    perm_yrs = rng.permutation(years)
    for y_new, y_old in zip(years, perm_yrs):
        y0 = (datetime(y_new, 1, 1, tzinfo=timezone.utc) - t0).total_seconds() / 86400.0
        for doy in by_yr[y_old]:
            out.append(y0 + doy)
    return out

# 3) Synoptic jitter (±7d, ±15d, ±30d)
def gen_jitter(w):
    base = np.array([s["u34_t"] for s in u34_all])
    return base + rng.uniform(-w, w, size=len(base))

run_null("1. Indep basin-year shuffle", gen_indep_basin_yr)
run_null("2. Global whole-year shuffle", gen_global_yr)
run_null("3a. Uniform jitter +-3d", lambda: gen_jitter(3.0))
run_null("3b. Uniform jitter +-7d", lambda: gen_jitter(7.0))
run_null("3c. Uniform jitter +-15d", lambda: gen_jitter(15.0))
run_null("3d. Uniform jitter +-30d", lambda: gen_jitter(30.0))

# -------------------------------------------------------------------------
# F1c: Gap-Scale Decomposition & Directional Cross-Basin Transitions
# -------------------------------------------------------------------------
print("\n=== F1c: Gap-Scale Decomposition of Burst-Relaxation Excess (USA>=34kt) ===")
evs = sorted([(s["u34_t"], s["basin"]) for s in u34_all], key=lambda x: x[0])
# Single jittered realization averaged over 100 draws for bin decomposition
bins = [(0, 1), (1, 3), (3, 7), (7, 15), (15, 1e9)]
bin_inc = np.zeros(len(bins)); bin_dec = np.zeros(len(bins))
same_inc = same_dec = cross_inc = cross_dec = 0.0
M_dec = 100
for _ in range(M_dec):
    jt = [(t + rng.uniform(-0.125, 0.125), b) for t, b in evs]
    jt.sort(key=lambda x: x[0])
    ts = np.array([x[0] for x in jt])
    bs = [x[1] for x in jt]
    g = np.diff(ts)
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    gbar = (s1 + s2 + s3) / 3.0
    is_inc = ((s1 < s2) & (s2 < s3)) | ((s1 < s3) & (s3 < s2)) | ((s2 < s3) & (s3 < s1))
    # wait: cyclic increasing motifs are: 012 (s1<s2<s3), 120 (s3<s1<s2 -> c231), 201 (s2<s3<s1 -> c312)
    # Check exact sign from Cycle 132: zm=+2.60 (c123>c321), zp=-2.25 (c231>c132), zt=-2.43 (c312>c213)
    # YES! c123, c231, c312 are the three cyclic-increasing (012, 120, 201) motifs!
    cyc_inc = ((s1 < s2) & (s2 < s3)) | ((s3 < s1) & (s1 < s2)) | ((s2 < s3) & (s3 < s1))
    cyc_dec = ((s1 > s2) & (s2 > s3)) | ((s1 < s3) & (s3 < s2)) | ((s2 < s1) & (s1 < s3))
    for bi, (lo, hi) in enumerate(bins):
        m = (gbar >= lo) & (gbar < hi)
        bin_inc[bi] += np.sum(cyc_inc & m)
        bin_dec[bi] += np.sum(cyc_dec & m)
    for i in range(len(s1)):
        if not (cyc_inc[i] or cyc_dec[i]): continue
        nb = len({bs[i], bs[i+1], bs[i+2], bs[i+3]})
        if nb == 1:
            if cyc_inc[i]: same_inc += 1
            else: same_dec += 1
        else:
            if cyc_inc[i]: cross_inc += 1
            else: cross_dec += 1

bin_inc /= M_dec; bin_dec /= M_dec
for bi, (lo, hi) in enumerate(bins):
    n = bin_inc[bi] + bin_dec[bi]
    z = (bin_inc[bi] - bin_dec[bi]) / math.sqrt(n) if n > 0 else 0.0
    lbl = f"{lo}-{hi}d" if hi < 1e8 else f">{lo}d"
    print(f"  mean gap {lbl:<8} | inc={bin_inc[bi]:6.1f} dec={bin_dec[bi]:6.1f} | diff={bin_inc[bi]-bin_dec[bi]:+6.1f} | z={z:+.2f}")

same_inc /= M_dec; same_dec /= M_dec; cross_inc /= M_dec; cross_dec /= M_dec
print(f"  Same-basin 4-tuples  | inc={same_inc:6.1f} dec={same_dec:6.1f} | z={(same_inc-same_dec)/math.sqrt(same_inc+same_dec):+.2f}")
print(f"  Cross-basin 4-tuples | inc={cross_inc:6.1f} dec={cross_dec:6.1f} | z={(cross_inc-cross_dec)/math.sqrt(cross_inc+cross_dec):+.2f}")

print("\n=== F1d: Directional Cross-Basin Consecutive Pairs (gap 0.5-10d, USA>=34kt) ===")
pair_cnt = Counter()
for i in range(len(evs) - 1):
    dt_d = evs[i+1][0] - evs[i][0]
    if 0.5 <= dt_d <= 10.0 and evs[i][1] != evs[i+1][1]:
        pair_cnt[(evs[i][1], evs[i+1][1])] += 1
for b1, b2 in [("WP","EP"), ("EP","NA"), ("WP","NA"), ("SI","SP"), ("NI","WP")]:
    a, b = pair_cnt[(b1,b2)], pair_cnt[(b2,b1)]
    z = (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    print(f"  {b1}->{b2}: {a:3d} vs {b2}->{b1}: {b:3d} | z={z:+.2f}")

# -------------------------------------------------------------------------
# F1e: C(6, K) Basin Subset Scaling Curve (K = 1..6)
# -------------------------------------------------------------------------
print("\n=== F1e: C(6, K) Basin Subset Anti-L-SUPER Curve (USA>=34kt) ===")
b6 = ["NA", "EP", "WP", "NI", "SI", "SP"]
by_b = {b: [s["u34_t"] for s in u34_all if s["basin"] == b] for b in b6}
for K in range(1, 7):
    c2s, a3s, sincs = [], [], []
    for comb in itertools.combinations(b6, K):
        ts = []
        for b in comb: ts.extend(by_b[b])
        st = jitter_stats(ts, rng, M=60)
        if st:
            c2s.append(st["chi2_mc"]); a3s.append(st["a3_mc"]); sincs.append(st["s_inc"])
    print(f"  K={K} ({len(c2s):2d} subsets) | mean chi2_mc={np.mean(c2s):5.2f} (med={np.median(c2s):5.2f}, max={np.max(c2s):5.2f}) | mean A3={np.mean(a3s):.4f} | mean S_inc={np.mean(sincs):+.4f}")
