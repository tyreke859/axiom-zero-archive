import csv, math
from collections import defaultdict, Counter
from datetime import datetime, timezone
import numpy as np

# =========================================================================
# F1: H45.13 Survivor Follow-up — IBTrACS Tropical Cyclone 3-Gap Arrow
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
    def pz(a, b):
        return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm = pz(c123, c321)
    zp = pz(c132, c231)
    zt = pz(c213, c312)
    chi2 = zm * zm + zp * zp + zt * zt
    tv = 0.5 * (abs(c123 - c321) + abs(c132 - c231) + abs(c213 - c312)) / n3
    a3 = math.sqrt(chi2 / n3)
    # 2-gap S_inc
    d = np.diff(g)
    npos = int(np.sum(d > 0))
    nneg = int(np.sum(d < 0))
    s_inc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    # <r>
    r = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
    return {
        "n": len(g) + 1, "n3": n3, "r": float(np.mean(r)),
        "chi2": chi2, "zm": zm, "zp": zp, "zt": zt,
        "tv": tv, "a3": a3, "s_inc": s_inc,
        "counts": np.array([c123, c321, c132, c231, c213, c312], dtype=np.float64),
    }

def jitter_stats(times, rng, M=200, half_w=0.125):
    times = np.asarray(times, dtype=np.float64)
    if len(times) < 10:
        return None
    chi2s, zms, zps, zts, tvs, a3s, sincs, rs = [], [], [], [], [], [], [], []
    cnt_sum = np.zeros(6, dtype=np.float64)
    for _ in range(M):
        tj = np.sort(times + rng.uniform(-half_w, half_w, size=len(times)))
        st = motif_stats(np.diff(tj))
        if st is None:
            continue
        chi2s.append(st["chi2"]); zms.append(st["zm"]); zps.append(st["zp"]); zts.append(st["zt"])
        tvs.append(st["tv"]); a3s.append(st["a3"]); sincs.append(st["s_inc"]); rs.append(st["r"])
        cnt_sum += st["counts"]
    if not chi2s:
        return None
    cnt_mean = cnt_sum / len(chi2s)
    # Also compute chi2 of the mean motif counts (less upward noise bias from single-draw variance!)
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm_m = pz(cnt_mean[0], cnt_mean[1])
    zp_m = pz(cnt_mean[2], cnt_mean[3])
    zt_m = pz(cnt_mean[4], cnt_mean[5])
    chi2_mean_cnt = zm_m**2 + zp_m**2 + zt_m**2
    n3 = float(np.sum(cnt_mean))
    tv_mean_cnt = 0.5 * (abs(cnt_mean[0]-cnt_mean[1]) + abs(cnt_mean[2]-cnt_mean[3]) + abs(cnt_mean[4]-cnt_mean[5])) / n3
    return {
        "N": len(times), "n3": n3,
        "r": float(np.mean(rs)),
        "chi2_avg": float(np.mean(chi2s)),
        "chi2_med": float(np.median(chi2s)),
        "chi2_mc": chi2_mean_cnt,
        "zm": zm_m, "zp": zp_m, "zt": zt_m,
        "tv": tv_mean_cnt,
        "a3": math.sqrt(chi2_mean_cnt / n3),
        "a3_avg": float(np.mean(a3s)),
        "s_inc": float(np.mean(sincs)),
        "counts": cnt_mean,
    }

# Load raw ib80.csv (IBTrACS v04r01, 1980-2025, main tracks, 6-hourly synoptic times)
t0 = datetime(1980, 1, 1, 0, 0, 0, tzinfo=timezone.utc)
storms = {}  # sid -> dict with records

with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    reader = csv.DictReader(f)
    for i, row in enumerate(reader):
        if i == 0 and row["SID"].strip() == "":
            continue  # units row
        if row["TRACK_TYPE"].strip() != "main":
            continue
        iso = row["ISO_TIME"].strip()
        if len(iso) < 19:
            continue
        hh = iso[11:13]
        if hh not in ("00", "06", "12", "18"):
            continue
        try:
            season = int(float(row["SEASON"]))
        except Exception:
            continue
        if season < 1980 or season > 2025:
            continue
        dt = datetime.strptime(iso[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        t_days = (dt - t0).total_seconds() / 86400.0
        def pnum(v):
            v = v.strip()
            if not v: return math.nan
            try: return float(v)
            except Exception: return math.nan
        sid = row["SID"].strip()
        basin = row["BASIN"].strip()
        u_w = pnum(row["USA_WIND"])
        w_w = pnum(row["WMO_WIND"])
        u_ag = row["USA_AGENCY"].strip()
        w_ag = row["WMO_AGENCY"].strip()
        nat = row["NATURE"].strip()
        if sid not in storms:
            storms[sid] = {
                "season": season, "basin": basin,
                "first_t": t_days, "first_nat": nat,
                "usa25_t": math.nan, "usa34_t": math.nan, "usa35_t": math.nan, "usa64_t": math.nan,
                "wmo34_t": math.nan, "wmo35_t": math.nan, "wmo64_t": math.nan,
                "max_usa": -1.0, "max_wmo": -1.0,
                "usa_ag": "", "wmo_ag": "",
            }
        s = storms[sid]
        if t_days < s["first_t"]:
            s["first_t"] = t_days
        if not math.isnan(u_w):
            if u_w > s["max_usa"]: s["max_usa"] = u_w
            if u_w >= 25 and math.isnan(s["usa25_t"]): s["usa25_t"] = t_days
            if u_w >= 34 and math.isnan(s["usa34_t"]):
                s["usa34_t"] = t_days
                if u_ag: s["usa_ag"] = u_ag
            if u_w >= 35 and math.isnan(s["usa35_t"]): s["usa35_t"] = t_days
            if u_w >= 64 and math.isnan(s["usa64_t"]): s["usa64_t"] = t_days
        if not math.isnan(w_w):
            if w_w > s["max_wmo"]: s["max_wmo"] = w_w
            if w_w >= 34 and math.isnan(s["wmo34_t"]):
                s["wmo34_t"] = t_days
                if w_ag: s["wmo_ag"] = w_ag
            if w_w >= 35 and math.isnan(s["wmo35_t"]): s["wmo35_t"] = t_days
            if w_w >= 64 and math.isnan(s["wmo64_t"]): s["wmo64_t"] = t_days
        if not s["usa_ag"] and u_ag: s["usa_ag"] = u_ag
        if not s["wmo_ag"] and w_ag: s["wmo_ag"] = w_ag

print(f"Loaded {len(storms)} main-track storms from ib80.csv (1980-2025)")

rng = np.random.default_rng(13201)

# Cross-check with genesis.csv
gen_usa, gen_any = [], []
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    for r in csv.DictReader(f):
        if r["def"] == "usa": gen_usa.append(float(r["t"]))
        elif r["def"] == "any": gen_any.append(float(r["t"]))

print("\n=== F1a: Agency, Definition & Intensity Threshold Diagnosis (±3h jitter, M=200) ===")
defs = [
    ("genesis.csv def=usa", np.array(gen_usa)),
    ("genesis.csv def=any", np.array(gen_any)),
    ("ib80 first_fix (all)", np.array([s["first_t"] for s in storms.values()])),
    ("ib80 first_fix (max_usa>=34)", np.array([s["first_t"] for s in storms.values() if s["max_usa"] >= 34])),
    ("ib80 first_fix (max_usa>=64)", np.array([s["first_t"] for s in storms.values() if s["max_usa"] >= 64])),
    ("ib80 USA>=25kt (TD)", np.array([s["usa25_t"] for s in storms.values() if not math.isnan(s["usa25_t"])])),
    ("ib80 USA>=34kt (TS)", np.array([s["usa34_t"] for s in storms.values() if not math.isnan(s["usa34_t"])])),
    ("ib80 USA>=35kt (TS)", np.array([s["usa35_t"] for s in storms.values() if not math.isnan(s["usa35_t"])])),
    ("ib80 USA>=64kt (Cat1+)", np.array([s["usa64_t"] for s in storms.values() if not math.isnan(s["usa64_t"])])),
    ("ib80 WMO>=34kt (TS)", np.array([s["wmo34_t"] for s in storms.values() if not math.isnan(s["wmo34_t"])])),
    ("ib80 WMO>=35kt (TS)", np.array([s["wmo35_t"] for s in storms.values() if not math.isnan(s["wmo35_t"])])),
    ("ib80 WMO>=64kt (Cat1+)", np.array([s["wmo64_t"] for s in storms.values() if not math.isnan(s["wmo64_t"])])),
    ("ib80 first_fix (max_wmo>=34)", np.array([s["first_t"] for s in storms.values() if s["max_wmo"] >= 34])),
]

for label, arr in defs:
    st = jitter_stats(arr, rng, M=200)
    c = st["counts"] / st["n3"] * 100.0
    print(f"  {label:<28} N={st['N']:4d} | chi2_avg={st['chi2_avg']:5.2f} chi2_mc={st['chi2_mc']:5.2f} | zm={st['zm']:+5.2f} zp={st['zp']:+5.2f} zt={st['zt']:+5.2f} | S_inc={st['s_inc']:+.4f} TV={st['tv']:.4f} A3={st['a3']:.4f}")
    if label in ("genesis.csv def=usa", "genesis.csv def=any", "ib80 first_fix (max_usa>=34)", "ib80 USA>=34kt (TS)", "ib80 WMO>=34kt (TS)", "ib80 USA>=64kt (Cat1+)"):
        print(f"     6-motifs (%): 012={c[0]:.2f} 210={c[1]:.2f} | 021={c[2]:.2f} 120={c[3]:.2f} | 102={c[4]:.2f} 201={c[5]:.2f}")

print("\n--- F1a Agency breakdown (USA>=34kt by USA_AGENCY) ---")
by_ag = defaultdict(list)
for s in storms.values():
    if not math.isnan(s["usa34_t"]):
        by_ag[s["usa_ag"] or "EMPTY"].append(s["usa34_t"])
for ag, arr in sorted(by_ag.items(), key=lambda kv: -len(kv[1])):
    if len(arr) >= 50:
        st = jitter_stats(arr, rng, M=200)
        print(f"  USA_AGENCY={ag:<14} N={st['N']:4d} | chi2_avg={st['chi2_avg']:5.2f} chi2_mc={st['chi2_mc']:5.2f} | zm={st['zm']:+5.2f} zp={st['zp']:+5.2f} zt={st['zt']:+5.2f} | S_inc={st['s_inc']:+.4f} TV={st['tv']:.4f} A3={st['a3']:.4f}")

# =========================================================================
# F1b: Intraseasonal / MJO Envelope Null (Gaussian kernel smoothed lambda(t))
# =========================================================================
print("\n=== F1b: Intraseasonal / MJO Envelope Null (Gaussian KDE lambda(t)) ===")

def run_kde_null(times, label, sigmas=(7, 15, 30, 45, 60), n_sim=500, mode="full"):
    t_arr = np.sort(np.asarray(times, dtype=np.float64))
    obs = jitter_stats(t_arr, rng, M=200)
    print(f"\n  [{label} | mode={mode}] N={len(t_arr)} | obs chi2_avg={obs['chi2_avg']:.2f} chi2_mc={obs['chi2_mc']:.2f} (zm={obs['zm']:+.2f}, zp={obs['zp']:+.2f}, zt={obs['zt']:+.2f})")
    if mode == "full":
        t_min, t_max = float(t_arr[0]) - 60.0, float(t_arr[-1]) + 60.0
        dt = 0.5  # 12h grid
        grid = np.arange(t_min, t_max + dt, dt)
        # Histogram events onto grid
        hist, _ = np.histogram(t_arr, bins=len(grid), range=(t_min - dt/2, t_min - dt/2 + len(grid)*dt))
        for sig in sigmas:
            rad = int(math.ceil(4 * sig / dt))
            kx = np.arange(-rad, rad + 1) * dt
            kern = np.exp(-0.5 * (kx / sig) ** 2)
            kern /= np.sum(kern)
            lam = np.convolve(hist, kern, mode="same")
            lam = np.maximum(lam, 0.0)
            # Measure sawtooth asymmetry of lambda(t) itself!
            dlam = np.diff(lam)
            active = lam[:-1] > np.percentile(lam, 50)
            sawtooth_all = float((np.sum(dlam > 0) - np.sum(dlam < 0)) / np.sum(dlam != 0))
            sawtooth_act = float((np.sum(dlam[active] > 0) - np.sum(dlam[active] < 0)) / max(1, np.sum(dlam[active] != 0)))
            probs = lam / np.sum(lam)
            cdf = np.cumsum(probs)
            sim_c2, sim_zm, sim_zp, sim_zt = [], [], [], []
            for _ in range(n_sim):
                u = rng.random(len(t_arr))
                idx = np.searchsorted(cdf, u)
                idx = np.clip(idx, 0, len(grid) - 1)
                sim_t = np.sort(grid[idx] + rng.uniform(-dt/2, dt/2, size=len(t_arr)))
                st = motif_stats(np.diff(sim_t))
                sim_c2.append(st["chi2"]); sim_zm.append(st["zm"]); sim_zp.append(st["zp"]); sim_zt.append(st["zt"])
            sim_c2 = np.array(sim_c2)
            p_avg = float(np.mean(sim_c2 >= obs["chi2_avg"]))
            p_mc = float(np.mean(sim_c2 >= obs["chi2_mc"]))
            print(f"    sigma={sig:2d}d | sim chi2 mean={np.mean(sim_c2):5.2f} med={np.median(sim_c2):5.2f} 95th={np.percentile(sim_c2,95):5.2f} | p(>=obs_avg)={p_avg:.4f} p(>=obs_mc)={p_mc:.4f} | sim_z=({np.mean(sim_zm):+.2f},{np.mean(sim_zp):+.2f},{np.mean(sim_zt):+.2f}) | lam_sawtooth={sawtooth_all:+.4f} (act:{sawtooth_act:+.4f})")
    else:
        # Periodic DOY kernel smoothing
        yr_len = 365.2425
        doy = np.mod(t_arr, yr_len)
        years = np.floor(t_arr / yr_len).astype(int)
        uniq_yrs = np.unique(years)
        grid = np.arange(0.5, 365.5, 1.0)
        hist, _ = np.histogram(doy, bins=365, range=(0.0, yr_len))
        for sig in sigmas:
            rad = int(math.ceil(4 * sig))
            kx = np.arange(-rad, rad + 1, dtype=np.float64)
            kern = np.exp(-0.5 * (kx / sig) ** 2); kern /= np.sum(kern)
            padded = np.concatenate([hist[-rad:], hist, hist[:rad]])
            lam = np.convolve(padded, kern, mode="valid")
            dlam = np.diff(np.append(lam, lam[0]))
            saw = float((np.sum(dlam > 0) - np.sum(dlam < 0)) / max(1, np.sum(dlam != 0)))
            probs = lam / np.sum(lam)
            cdf = np.cumsum(probs)
            sim_c2, sim_zm, sim_zp, sim_zt = [], [], [], []
            for _ in range(n_sim):
                yrs_s = rng.choice(uniq_yrs, size=len(t_arr), replace=True)
                idx = np.clip(np.searchsorted(cdf, rng.random(len(t_arr))), 0, 364)
                sim_t = np.sort(yrs_s * yr_len + idx + rng.random(len(t_arr)))
                st = motif_stats(np.diff(sim_t))
                sim_c2.append(st["chi2"]); sim_zm.append(st["zm"]); sim_zp.append(st["zp"]); sim_zt.append(st["zt"])
            sim_c2 = np.array(sim_c2)
            p_avg = float(np.mean(sim_c2 >= obs["chi2_avg"]))
            print(f"    DOY sigma={sig:2d}d | sim chi2 mean={np.mean(sim_c2):5.2f} 95th={np.percentile(sim_c2,95):5.2f} | p(>=obs_avg)={p_avg:.4f} | sim_z=({np.mean(sim_zm):+.2f},{np.mean(sim_zp):+.2f},{np.mean(sim_zt):+.2f}) | doy_sawtooth={saw:+.4f}")

usa34_times = np.array([s["usa34_t"] for s in storms.values() if not math.isnan(s["usa34_t"])])
run_kde_null(usa34_times, "Global USA>=34kt", mode="full", n_sim=500)
run_kde_null(usa34_times, "Global USA>=34kt", mode="doy", n_sim=500)

# =========================================================================
# F1c: L-SUPER Single-Basin Test & Year-Shuffled Cross-Basin Superposition
# =========================================================================
print("\n=== F1c: L-SUPER Single-Basin vs Global & Year-Shuffled Cross-Basin Superposition (USA>=34kt) ===")
basins = ["WP", "NA", "EP", "SI", "SP", "NI"]
basin_data = {}
for b in basins:
    # Keep (season, t_in_season, t_abs)
    arr = [(s["season"], s["usa34_t"] - (s["season"] - 1980) * 365.2425, s["usa34_t"])
           for s in storms.values() if s["basin"] == b and not math.isnan(s["usa34_t"])]
    basin_data[b] = arr
    ts = np.array([x[2] for x in arr])
    st = jitter_stats(ts, rng, M=200)
    print(f"  Basin {b:<3} | N={st['N']:4d} | chi2_avg={st['chi2_avg']:5.2f} chi2_mc={st['chi2_mc']:5.2f} | zm={st['zm']:+5.2f} zp={st['zp']:+5.2f} zt={st['zt']:+5.2f} | S_inc={st['s_inc']:+.4f} TV={st['tv']:.4f} A3={st['a3']:.4f} (A3_avg={st['a3_avg']:.4f})")

# NH vs SH vs Global
nh_t = np.array([s["usa34_t"] for s in storms.values() if s["basin"] in ("WP", "NA", "EP", "NI") and not math.isnan(s["usa34_t"])])
sh_t = np.array([s["usa34_t"] for s in storms.values() if s["basin"] in ("SI", "SP") and not math.isnan(s["usa34_t"])])
for lbl, arr in [("NH (WP+NA+EP+NI)", nh_t), ("SH (SI+SP)", sh_t), ("GLOBAL (all 6)", usa34_times)]:
    st = jitter_stats(arr, rng, M=200)
    print(f"  {lbl:<18} | N={st['N']:4d} | chi2_avg={st['chi2_avg']:5.2f} chi2_mc={st['chi2_mc']:5.2f} | zm={st['zm']:+5.2f} zp={st['zp']:+5.2f} zt={st['zt']:+5.2f} | S_inc={st['s_inc']:+.4f} TV={st['tv']:.4f} A3={st['a3']:.4f} (A3_avg={st['a3_avg']:.4f})")

# Year-shuffled cross-basin superposition: independently permute seasons 1980..2025 per basin
seasons_list = list(range(1980, 2026))
by_b_yr = {b: defaultdict(list) for b in basins}
for b in basins:
    for yr, dt_yr, _ in basin_data[b]:
        by_b_yr[b][yr].append(dt_yr)

shuf_c2, shuf_tv, shuf_a3, shuf_zm, shuf_zp, shuf_zt = [], [], [], [], [], []
for _ in range(200):
    merged = []
    for b in basins:
        perm = rng.permutation(seasons_list)
        for new_yr, old_yr in zip(seasons_list, perm):
            for dt_yr in by_b_yr[b][int(old_yr)]:
                merged.append((new_yr - 1980) * 365.2425 + dt_yr)
    merged = np.sort(np.array(merged) + rng.uniform(-0.125, 0.125, size=len(merged)))
    st = motif_stats(np.diff(merged))
    shuf_c2.append(st["chi2"]); shuf_tv.append(st["tv"]); shuf_a3.append(st["a3"])
    shuf_zm.append(st["zm"]); shuf_zp.append(st["zp"]); shuf_zt.append(st["zt"])
print(f"  YEAR-SHUFFLED X-BASIN (200 reps) | chi2_avg={np.mean(shuf_c2):5.2f} med={np.median(shuf_c2):5.2f} | z=({np.mean(shuf_zm):+.2f},{np.mean(shuf_zp):+.2f},{np.mean(shuf_zt):+.2f}) | TV={np.mean(shuf_tv):.4f} A3={np.mean(shuf_a3):.4f}")

# Single-basin KDE null for any basin with chi2_mc > 6
for b in basins:
    ts = np.array([x[2] for x in basin_data[b]])
    st = jitter_stats(ts, rng, M=100)
    if st["chi2_mc"] >= 6.0:
        run_kde_null(ts, f"Basin {b} USA>=34kt", sigmas=(15, 30, 60), n_sim=300, mode="full")
