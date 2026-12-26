import csv, math
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

# =========================================================================
# F1 (Cycle 134): H45.13c Survivor Follow-up
#   F1a: NOAA PSL OMI (1980-2025) & ROMI (1991-2025) MJO conditioning
#   F1b: L-RES random thinning of NH Peak (Aug-Oct) vs SH Peak (Dec-Mar)
#   F1c: Independent non-USA agency wind & pure pressure-threshold controls
# =========================================================================

def motif_counts_and_s(g):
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
    d = np.diff(g)
    npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    return np.array([c123, c321, c132, c231, c213, c312], dtype=np.float64), npos, nneg

def stats_from_cm(cm, npos_m, nneg_m, N_events):
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(cm[0], cm[1]), pz(cm[2], cm[3]), pz(cm[4], cm[5])
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = float(np.sum(cm))
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    sinc = (npos_m - nneg_m) / (npos_m + nneg_m) if (npos_m + nneg_m) > 0 else 0.0
    return {"N": N_events, "n3": n3, "chi2": chi2, "zm": zm, "zp": zp, "zt": zt, "a3": a3, "sinc": sinc}

def jitter_stats(times, rng, M=150, half_w=0.125):
    times = np.asarray(times, dtype=np.float64)
    if len(times) < 10:
        return None
    cnt_sum = np.zeros(6, dtype=np.float64)
    npos_sum = 0.0; nneg_sum = 0.0; used = 0
    for _ in range(M):
        tj = np.sort(times + rng.uniform(-half_w, half_w, size=len(times)))
        res = motif_counts_and_s(np.diff(tj))
        if res is None: continue
        cnt_sum += res[0]; npos_sum += res[1]; nneg_sum += res[2]; used += 1
    if used == 0: return None
    return stats_from_cm(cnt_sum / used, npos_sum / used, nneg_sum / used, len(times))

# 1. Load NOAA PSL OMI (1979-2021 + 2022-2026) and ROMI (1991-2026)
omi = {}
with open("/workspace/axiom-zero/notes/cycle134/omi_7921.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 7:
            y, m, d = int(p[0]), int(p[1]), int(p[2])
            pc1, pc2, amp = float(p[4]), float(p[5]), float(p[6])
            omi[(y, m, d)] = (pc1, pc2, amp)

overlap_diffs = []
with open("/workspace/axiom-zero/notes/cycle134/omi_9126.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 6:
            y, m, d = int(p[0]), int(p[1]), int(p[2])
            pc1, pc2, amp = float(p[3]), float(p[4]), float(p[5])
            if (y, m, d) in omi:
                overlap_diffs.append(abs(amp - omi[(y, m, d)][2]))
            else:
                omi[(y, m, d)] = (pc1, pc2, amp)

romi = {}
with open("/workspace/axiom-zero/notes/cycle134/romi.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 7:
            y, m, d = int(p[0]), int(p[1]), int(p[2])
            romi[(y, m, d)] = (float(p[4]), float(p[5]), float(p[6]))

print(f"OMI loaded: {len(omi)} days (overlap 1991-2021 mean |d_amp| = {np.mean(overlap_diffs):.4f})")
print(f"ROMI loaded: {len(romi)} days")

# 2. Load IBTrACS v04r01 (1980-2025, main tracks)
t0 = datetime(1980, 1, 1, tzinfo=timezone.utc)
storms = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    reader = csv.DictReader(f)
    next(reader) # units row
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
        basin = r["BASIN"].strip() or "NA"
        def pf(k):
            v = r.get(k, "").strip()
            try: return float(v)
            except: return math.nan
        uw = pf("USA_WIND"); ww = pf("WMO_WIND")
        up = pf("USA_PRES"); wp = pf("WMO_PRES")
        tw = pf("TOKYO_WIND"); bw = pf("BOM_WIND"); cw = pf("CMA_WIND"); rw = pf("REUNION_WIND")
        if sid not in storms:
            storms[sid] = {
                "basin": basin, "year": dt.year, "first_t": td, "first_dt": dt,
                "u34": None, "u34_dt": None, "w34": None,
                "up1006": None, "up1004": None, "up1002": None, "up1000": None, "up998": None, "up995": None,
                "wp1006": None, "wp1004": None, "wp1002": None, "wp1000": None, "wp998": None, "wp995": None,
                "nonusa34": None, "tokyo34": None, "bom34": None, "cma34": None, "reunion34": None,
                "wmo_agency": r.get("WMO_AGENCY", "").strip()
            }
        s = storms[sid]
        if s["u34"] is None and not math.isnan(uw) and uw >= 34.0:
            s["u34"] = td; s["u34_dt"] = dt
        if s["w34"] is None and not math.isnan(ww) and ww >= 34.0:
            s["w34"] = td
        for thresh, k in [(1006,"up1006"),(1004,"up1004"),(1002,"up1002"),(1000,"up1000"),(998,"up998"),(995,"up995")]:
            if s[k] is None and not math.isnan(up) and up <= thresh:
                s[k] = td
        for thresh, k in [(1006,"wp1006"),(1004,"wp1004"),(1002,"wp1002"),(1000,"wp1000"),(998,"wp998"),(995,"wp995")]:
            if s[k] is None and not math.isnan(wp) and wp <= thresh:
                s[k] = td
        if s["tokyo34"] is None and not math.isnan(tw) and tw >= 34.0: s["tokyo34"] = td
        if s["bom34"] is None and not math.isnan(bw) and bw >= 34.0: s["bom34"] = td
        if s["cma34"] is None and not math.isnan(cw) and cw >= 34.0: s["cma34"] = td
        if s["reunion34"] is None and not math.isnan(rw) and rw >= 34.0: s["reunion34"] = td
        # Non-USA pooled: first time ANY non-USA agency (tokyo, bom, cma, reunion) >= 34 kt
        nonusa_vals = [x for x in (tw, bw, cw, rw) if not math.isnan(x)]
        if s["nonusa34"] is None and nonusa_vals and max(nonusa_vals) >= 34.0:
            s["nonusa34"] = td

rng = np.random.default_rng(13401)

# --- F1a: OMI & ROMI MJO Conditioning on USA>=34kt ---
print("\n=== F1a: MJO (OMI 1980-2025 & ROMI 1991-2025) Conditioning on USA>=34kt ===")
u34_events = []
for s in storms.values():
    if s["u34"] is not None:
        dt = s["u34_dt"]
        key = (dt.year, dt.month, dt.day)
        o = omi.get(key)
        rm = romi.get(key)
        if o is not None:
            # OMI phase (1..8) from (PC1, PC2): standard Kiladis convention
            ang = math.atan2(o[1], o[0]) # -pi to pi
            phase = int(((ang + math.pi) / (2*math.pi)) * 8) % 8 + 1
            u34_events.append((s["u34"], s["basin"], dt.month, o[2], phase, o[0], o[1], rm[2] if rm else math.nan))
u34_events.sort(key=lambda x: x[0])
print(f"Matched USA>=34kt events with OMI: {len(u34_events)}")

def conditioned_triplet_stats(events, cond_fn, rng, M=150, half_w=0.125):
    times = np.array([e[0] for e in events], dtype=np.float64)
    cnt_sum = np.zeros(6, dtype=np.float64)
    npos_sum = 0.0; nneg_sum = 0.0
    for _ in range(M):
        tj = times + rng.uniform(-half_w, half_w, size=len(times))
        order = np.argsort(tj)
        ts = tj[order]
        g = np.diff(ts)
        # 3-gap triplet i uses events order[i], order[i+1], order[i+2], order[i+3]
        c = np.zeros(6, dtype=np.float64)
        npos = 0; nneg = 0
        for i in range(len(g) - 2):
            ev4 = (events[order[i]], events[order[i+1]], events[order[i+2]], events[order[i+3]])
            if not cond_fn(ev4, g[i], g[i+1], g[i+2]):
                continue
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

for label, fn in [
    ("ALL (1980-2025)", lambda ev4, s1, s2, s3: True),
    ("OMI mean_amp >= 1.0 (Active)", lambda ev4, s1, s2, s3: np.mean([e[3] for e in ev4]) >= 1.0),
    ("OMI mean_amp <  1.0 (Quiet)",  lambda ev4, s1, s2, s3: np.mean([e[3] for e in ev4]) < 1.0),
    ("OMI mean_amp >= 1.3 (Strong)", lambda ev4, s1, s2, s3: np.mean([e[3] for e in ev4]) >= 1.3),
    ("OMI onset_amp >= 1.0",         lambda ev4, s1, s2, s3: ev4[0][3] >= 1.0),
    ("OMI onset_amp <  1.0",         lambda ev4, s1, s2, s3: ev4[0][3] < 1.0),
    ("OMI rising d_amp > 0",         lambda ev4, s1, s2, s3: ev4[3][3] > ev4[0][3]),
    ("OMI falling d_amp < 0",        lambda ev4, s1, s2, s3: ev4[3][3] < ev4[0][3]),
    ("ROMI (1991-2025) mean >= 1.0", lambda ev4, s1, s2, s3: (not any(math.isnan(e[7]) for e in ev4)) and np.mean([e[7] for e in ev4]) >= 1.0),
    ("ROMI (1991-2025) mean <  1.0", lambda ev4, s1, s2, s3: (not any(math.isnan(e[7]) for e in ev4)) and np.mean([e[7] for e in ev4]) < 1.0),
    ("SH Peak Dec-Mar & OMI >= 1.0", lambda ev4, s1, s2, s3: ev4[0][2] in (12,1,2,3) and np.mean([e[3] for e in ev4]) >= 1.0),
    ("SH Peak Dec-Mar & OMI <  1.0", lambda ev4, s1, s2, s3: ev4[0][2] in (12,1,2,3) and np.mean([e[3] for e in ev4]) < 1.0),
    ("NH Peak Aug-Oct & OMI >= 1.0", lambda ev4, s1, s2, s3: ev4[0][2] in (8,9,10) and np.mean([e[3] for e in ev4]) >= 1.0),
    ("NH Peak Aug-Oct & OMI <  1.0", lambda ev4, s1, s2, s3: ev4[0][2] in (8,9,10) and np.mean([e[3] for e in ev4]) < 1.0),
]:
    st = conditioned_triplet_stats(u34_events, fn, rng, M=100)
    print(f"{label:32s} | n3={st['n3']:6.1f} | chi2={st['chi2']:6.2f} | z=({st['zm']:+.2f},{st['zp']:+.2f},{st['zt']:+.2f}) | A3={st['a3']:.4f} | S_inc={st['sinc']:+.4f}")

# --- F1b: L-RES Random Thinning of NH Peak (Aug-Oct) vs SH Peak (Dec-Mar) ---
print("\n=== F1b: L-RES Random Thinning of NH Peak (Aug-Oct) vs SH Peak (Dec-Mar) ===")
nh_times = np.array([e[0] for e in u34_events if e[2] in (8, 9, 10)], dtype=np.float64)
sh_times = np.array([e[0] for e in u34_events if e[2] in (12, 1, 2, 3)], dtype=np.float64)
all_times = np.array([e[0] for e in u34_events], dtype=np.float64)

def thin_pooled_stats(times, p, rng, reps=60, half_w=0.125):
    cnt_sum = np.zeros(6, dtype=np.float64)
    npos_sum = 0.0; nneg_sum = 0.0; used = 0; n_tot = 0
    for _ in range(reps):
        if p < 1.0:
            mask = rng.random(len(times)) < p
            sub = times[mask]
        else:
            sub = times
        if len(sub) < 10: continue
        tj = np.sort(sub + rng.uniform(-half_w, half_w, size=len(sub)))
        res = motif_counts_and_s(np.diff(tj))
        if res is None: continue
        cnt_sum += res[0]; npos_sum += res[1]; nneg_sum += res[2]; used += 1; n_tot += len(sub)
    if used == 0: return None
    return stats_from_cm(cnt_sum / used, npos_sum / used, nneg_sum / used, n_tot / used)

for name, arr in [("NH Peak (Aug-Oct)", nh_times), ("SH Peak (Dec-Mar)", sh_times), ("Global All-Year", all_times)]:
    print(f"-- {name} (N={len(arr)}) --")
    for p in [1.0, 0.7, 0.5, 0.35, 0.25, 0.15]:
        st = thin_pooled_stats(arr, p, rng, reps=80 if p < 1.0 else 150)
        print(f"  p={p:4.2f} | N~{st['N']:6.1f} | n3~{st['n3']:6.1f} | chi2_mc={st['chi2']:5.2f} | A3_mc={st['a3']:.4f} | S_inc={st['sinc']:+.4f}")

# --- F1c: Independent Non-USA Agency Wind & Pure Pressure-Threshold Controls ---
print("\n=== F1c: Pressure-Only & Non-USA Agency Genesis Controls (1980-2025) ===")
for label, key in [
    ("USA_WIND >= 34kt (baseline)", "u34"),
    ("WMO_WIND >= 34kt",            "w34"),
    ("Non-USA (TKY/BOM/CMA/REU)>=34","nonusa34"),
    ("TOKYO_WIND >= 34kt (WP)",     "tokyo34"),
    ("BOM_WIND >= 34kt (SI/SP)",    "bom34"),
    ("CMA_WIND >= 34kt (WP)",       "cma34"),
    ("REUNION_WIND >= 34kt (SI)",   "reunion34"),
    ("USA_PRES <= 1006 mb",         "up1006"),
    ("USA_PRES <= 1004 mb",         "up1004"),
    ("USA_PRES <= 1002 mb",         "up1002"),
    ("USA_PRES <= 1000 mb",         "up1000"),
    ("USA_PRES <= 998 mb",          "up998"),
    ("USA_PRES <= 995 mb",          "up995"),
    ("WMO_PRES <= 1006 mb",         "wp1006"),
    ("WMO_PRES <= 1004 mb",         "wp1004"),
    ("WMO_PRES <= 1002 mb",         "wp1002"),
    ("WMO_PRES <= 1000 mb",         "wp1000"),
    ("WMO_PRES <= 998 mb",          "wp998"),
    ("WMO_PRES <= 995 mb",          "wp995"),
]:
    arr = sorted(s[key] for s in storms.values() if s[key] is not None)
    st = jitter_stats(arr, rng, M=150)
    if st:
        print(f"{label:32s} | N={st['N']:4d} | chi2_mc={st['chi2']:6.2f} | z=({st['zm']:+.2f},{st['zp']:+.2f},{st['zt']:+.2f}) | A3={st['a3']:.4f} | S_inc={st['sinc']:+.4f}")
