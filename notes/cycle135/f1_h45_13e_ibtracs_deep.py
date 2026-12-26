import csv, math
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

# F1 (Cycle 135): H45.13e — IBTrACS SH-Peak MJO Wind Lock Deep Dive
#   F1a: Same-basin vs Cross-basin (Eastward vs Westward) & OMI Phase 1-8
#   F1b: Dynamic deepening onset dP/dt <= -5, -8 mb/24h vs static WMO_PRES <= 1004 mb
#   F1c: NH Peak (Aug-Oct) OMI-Quiet inversion replication in WMO>=34kt & basin breakdown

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

# Load OMI (PC1, PC2, amp) and compute standard RMM/OMI phase 1..8
# Standard OMI phase convention (Kiladis et al. 2014): angle = atan2(PC2, PC1)
# Wait: in Kiladis OMI, phase 1..8 corresponds to 45-deg sectors of (PC2, -PC1) or (PC1, PC2).
# We'll report raw octant of atan2(PC2, PC1) in degrees [-180, 180) AND standard RMM-aligned OMI phase
# (where RMM1 ~ PC2, RMM2 ~ -PC1, so phase 1 is [-180,-135) of atan2(-PC1, PC2) -> wait: standard WH04 is
# phase 1: RMM1<0, RMM2<0 & |RMM1|>|RMM2|, i.e. angle of (RMM1, RMM2) in [-180, -135) deg).
def omi_phase_wh04(pc1, pc2):
    # Kiladis 2014: OMI PC2 correlates with RMM1 (~+0.8), -PC1 correlates with RMM2 (~+0.8)
    rmm1, rmm2 = pc2, -pc1
    ang = math.degrees(math.atan2(rmm2, rmm1)) # [-180, 180]
    if ang < 0: ang += 360.0
    # WH04: [-180,-135)=P1 => [180,225)=P1, [225,270)=P2, [270,315)=P3, [315,360)=P4, [0,45)=P5, [45,90)=P6, [90,135)=P7, [135,180)=P8
    return int(((ang - 180.0) % 360.0) // 45.0) + 1

omi = {}
with open("/workspace/axiom-zero/notes/cycle134/omi_7921.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 7:
            omi[(int(p[0]), int(p[1]), int(p[2]))] = (float(p[4]), float(p[5]), float(p[6]))
with open("/workspace/axiom-zero/notes/cycle134/omi_9126.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 6:
            k = (int(p[0]), int(p[1]), int(p[2]))
            if k not in omi:
                omi[k] = (float(p[3]), float(p[4]), float(p[5]))

# Load IBTrACS tracks (keep full pressure time series per storm for 24h dP/dt!)
t0 = datetime(1980, 1, 1, tzinfo=timezone.utc)
storms = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    reader = csv.DictReader(f)
    next(reader)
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
        uw, ww = pf("USA_WIND"), pf("WMO_WIND")
        up, wp = pf("USA_PRES"), pf("WMO_PRES")
        lat, lon = pf("LAT"), pf("LON")
        if sid not in storms:
            storms[sid] = {
                "basin": basin, "year": dt.year,
                "u34": None, "u34_dt": None, "u34_lon": math.nan,
                "w34": None, "w34_dt": None,
                "wp1004": None, "wp1004_dt": None,
                "up_pts": [], "wp_pts": [],
            }
        s = storms[sid]
        if s["u34"] is None and not math.isnan(uw) and uw >= 34.0:
            s["u34"] = td; s["u34_dt"] = dt; s["u34_lon"] = lon
        if s["w34"] is None and not math.isnan(ww) and ww >= 34.0:
            s["w34"] = td; s["w34_dt"] = dt
        if s["wp1004"] is None and not math.isnan(wp) and wp <= 1004.0:
            s["wp1004"] = td; s["wp1004_dt"] = dt
        if not math.isnan(up): s["up_pts"].append((td, dt, up))
        if not math.isnan(wp): s["wp_pts"].append((td, dt, wp))

# Compute first 24h deepening onset: first time t where P(t) - P(t - 1.0 day) <= -thresh
def first_deepening(pts, thresh):
    # pts sorted by td
    pts.sort(key=lambda x: x[0])
    # map round(td*4) -> (td, dt, p)
    by_q = {round(t*4): (t, dt, p) for t, dt, p in pts}
    for t, dt, p in pts:
        q0 = round(t*4) - 4
        if q0 in by_q:
            if p - by_q[q0][2] <= -thresh:
                return t, dt
    return None, None

for s in storms.values():
    for th in (5.0, 8.0, 10.0):
        s[f"udp{int(th)}"], s[f"udp{int(th)}_dt"] = first_deepening(s["up_pts"], th)
        s[f"wdp{int(th)}"], s[f"wdp{int(th)}_dt"] = first_deepening(s["wp_pts"], th)

rng = np.random.default_rng(13501)

def get_omi(dt):
    return omi.get((dt.year, dt.month, dt.day), None)

# === F1a: Same-basin vs Cross-basin & Directional Transitions ===
print("=== F1a: Same-Basin vs Cross-Basin & Directional Transitions (USA>=34kt) ===")
# Collect events (t, dt, basin, lon, omi_amp, omi_phase)
ev_u34 = []
for s in storms.values():
    if s["u34"] is not None:
        om = get_omi(s["u34_dt"])
        if om is not None:
            ev_u34.append((s["u34"], s["u34_dt"], s["basin"], s["u34_lon"], om[2], omi_phase_wh04(om[0], om[1])))
ev_u34.sort(key=lambda x: x[0])

# Test 1: Same-basin-only vs Cross-basin-removed vs Individual basins in SH Peak (Dec-Mar) & NH Peak (Aug-Oct)
for season_name, months in [("SH Peak (Dec-Mar)", {12,1,2,3}), ("NH Peak (Aug-Oct)", {8,9,10})]:
    print(f"\n--- {season_name} ---")
    for mjo_name, cond in [("ALL", lambda a: True), ("MJO Active (OMI>=1)", lambda a: a >= 1.0), ("MJO Quiet (OMI<1)", lambda a: a < 1.0)]:
        sub = [e for e in ev_u34 if e[1].month in months and cond(e[4])]
        times = [e[0] for e in sub]
        st = jitter_stats(times, rng)
        print(f"  POOLED {mjo_name:20s} | N={st['N']:4d} | chi2={st['chi2']:6.2f} | zm={st['zm']:+5.2f} zp={st['zp']:+5.2f} zt={st['zt']:+5.2f} | s_inc={st['sinc']:+.4f}")

        # Directional 3-7d cross-basin transition counts (Eastward vs Westward)
        # SH basins: SI (~75E), AU (~135E), SP (~180E) -> Eastward: SI->AU, AU->SP; Westward: SP->AU, AU->SI
        # NH basins: WP (~140E), EP (~245E), NA (~300E) -> Eastward: WP->EP, EP->NA; Westward: NA->EP, EP->WP
        east_pairs = {("SI","AU"), ("AU","SP"), ("SI","SP"), ("WP","EP"), ("EP","NA"), ("WP","NA")}
        west_pairs = {("AU","SI"), ("SP","AU"), ("SP","SI"), ("EP","WP"), ("NA","EP"), ("NA","WP")}
        n_same_37 = 0; n_east_37 = 0; n_west_37 = 0
        # Also check ALL pairs within [3, 7] days (not just adjacent!)
        for i in range(len(sub)):
            for j in range(i+1, len(sub)):
                dt_d = sub[j][0] - sub[i][0]
                if dt_d > 7.0: break
                if dt_d >= 3.0:
                    b1, b2 = sub[i][2], sub[j][2]
                    if b1 == b2: n_same_37 += 1
                    elif (b1, b2) in east_pairs: n_east_37 += 1
                    elif (b1, b2) in west_pairs: n_west_37 += 1
        z_ew = (n_east_37 - n_west_37) / math.sqrt(n_east_37 + n_west_37) if (n_east_37 + n_west_37) > 0 else 0.0
        print(f"    3-7d pairs: same={n_same_37}, East={n_east_37}, West={n_west_37} (z_E-W={z_ew:+.2f})")

    # Individual basins in this season
    basins = ["SI", "SP", "WP", "EP", "NA", "NI"]
    for b in basins:
        for mjo_name, cond in [("Active", lambda a: a >= 1.0), ("Quiet", lambda a: a < 1.0)]:
            sub_b = [e[0] for e in ev_u34 if e[1].month in months and e[2] == b and cond(e[4])]
            if len(sub_b) >= 40:
                st_b = jitter_stats(sub_b, rng)
                print(f"    Basin {b} ({mjo_name:6s}) | N={st_b['N']:4d} | chi2={st_b['chi2']:6.2f} | zm={st_b['zm']:+5.2f} zp={st_b['zp']:+5.2f} zt={st_b['zt']:+5.2f} | s_inc={st_b['sinc']:+.4f}")

# Check SH-only basins (SI+SP) vs NH-only basins (WP+EP+NA+NI) in SH Peak and NH Peak!
print("\n=== F1a-2: Hemisphere-Specific Basins (SH=SI+SP vs NH=WP+EP+NA+NI) ===")
for season_name, months in [("SH Peak (Dec-Mar)", {12,1,2,3}), ("NH Peak (Aug-Oct)", {8,9,10})]:
    for hemi, bset in [("SH basins (SI+SP)", {"SI","SP"}), ("NH basins (WP+EP+NA+NI)", {"WP","EP","NA","NI"})]:
        for mjo_name, cond in [("Active", lambda a: a >= 1.0), ("Quiet", lambda a: a < 1.0)]:
            sub_h = [e[0] for e in ev_u34 if e[1].month in months and e[2] in bset and cond(e[4])]
            if len(sub_h) >= 30:
                st_h = jitter_stats(sub_h, rng)
                print(f"  {season_name} | {hemi:23s} | {mjo_name:6s} | N={st_h['N']:4d} | chi2={st_h['chi2']:6.2f} | zm={st_h['zm']:+5.2f} zp={st_h['zp']:+5.2f} zt={st_h['zt']:+5.2f} | s_inc={st_h['sinc']:+.4f}")

# OMI Phase 1-8 split in SH Peak MJO Active (grouped into 4 quadrants: P1-2, P3-4, P5-6, P7-8)
print("\n=== F1a-3: SH Peak MJO-Active by OMI Phase Quadrant (WH04-aligned) ===")
for qname, pset in [("P1-2 (W.Hemi/Africa)", {1,2}), ("P3-4 (Indian Ocean/MC)", {3,4}), ("P5-6 (MC/W.Pacific)", {5,6}), ("P7-8 (W.Pac/W.Hemi)", {7,8})]:
    sub_p = [e[0] for e in ev_u34 if e[1].month in {12,1,2,3} and e[4] >= 1.0 and e[5] in pset]
    st_p = jitter_stats(sub_p, rng)
    if st_p:
        print(f"  {qname:24s} | N={st_p['N']:4d} | chi2={st_p['chi2']:6.2f} | zm={st_p['zm']:+5.2f} zp={st_p['zp']:+5.2f} zt={st_p['zt']:+5.2f} | s_inc={st_p['sinc']:+.4f}")

# === F1b: Dynamic Deepening Rate dP/dt vs Static Pressure ===
print("\n=== F1b: Dynamic Deepening Rate dP/dt vs Static WMO_PRES<=1004 & WMO>=34kt ===")
metrics = [
    ("USA>=34kt", "u34", "u34_dt"),
    ("WMO>=34kt", "w34", "w34_dt"),
    ("WMO_PRES<=1004", "wp1004", "wp1004_dt"),
    ("USA dP/24h<=-5", "udp5", "udp5_dt"),
    ("USA dP/24h<=-8", "udp8", "udp8_dt"),
    ("USA dP/24h<=-10", "udp10", "udp10_dt"),
    ("WMO dP/24h<=-5", "wdp5", "wdp5_dt"),
    ("WMO dP/24h<=-8", "wdp8", "wdp8_dt"),
    ("WMO dP/24h<=-10", "wdp10", "wdp10_dt"),
]
for mname, tk, dtk in metrics:
    evs = []
    for s in storms.values():
        if s[tk] is not None and s[dtk] is not None:
            om = get_omi(s[dtk])
            if om is not None:
                evs.append((s[tk], s[dtk], om[2]))
    evs.sort(key=lambda x: x[0])
    sh_act = jitter_stats([e[0] for e in evs if e[1].month in {12,1,2,3} and e[2] >= 1.0], rng)
    sh_qui = jitter_stats([e[0] for e in evs if e[1].month in {12,1,2,3} and e[2] < 1.0], rng)
    nh_act = jitter_stats([e[0] for e in evs if e[1].month in {8,9,10} and e[2] >= 1.0], rng)
    nh_qui = jitter_stats([e[0] for e in evs if e[1].month in {8,9,10} and e[2] < 1.0], rng)
    def fmt(st): return f"N={st['N']:4d} chi2={st['chi2']:5.2f}({st['sinc']:+.3f})" if st else "N/A"
    print(f"  {mname:16s} | SH_Act: {fmt(sh_act)} | SH_Qui: {fmt(sh_qui)} | NH_Act: {fmt(nh_act)} | NH_Qui: {fmt(nh_qui)}")
