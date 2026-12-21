#!/usr/bin/env python3
"""LS-3: Geophysical arrow of time — CNEOS fireballs vs ComCat earthquakes (raw vs declustered)."""
import csv, glob, json, math
from datetime import datetime, timezone
import numpy as np

def seq_tr_stats(arr, label):
    a = np.asarray(arr, dtype=np.float64)
    d = np.diff(a)
    n_pos = int(np.sum(d > 0))
    n_neg = int(np.sum(d < 0))
    n = len(d)
    S = (n_pos - n_neg) / (2.0 * n) if n > 0 else 0.0
    z_S = (n_pos - n_neg) / math.sqrt(n_pos + n_neg) if (n_pos + n_neg) > 0 else 0.0
    q1, q2 = np.percentile(a, [33.333, 66.667])
    t = np.where(a <= q1, 0, np.where(a <= q2, 1, 2))
    c = np.zeros((3, 3), dtype=np.int64)
    np.add.at(c, (t[:-1], t[1:]), 1)
    cf = int(c[0, 1] + c[1, 2] + c[2, 0])
    cb = int(c[1, 0] + c[2, 1] + c[0, 2])
    J10 = cf - cb
    z_J = J10 / math.sqrt(cf + cb) if (cf + cb) > 0 else 0.0
    m_up = int(np.sum((a[:-2] < a[1:-1]) & (a[1:-1] < a[2:])))
    m_dn = int(np.sum((a[:-2] > a[1:-1]) & (a[1:-1] > a[2:])))
    tau = (m_up - m_dn) / len(a[:-2]) if len(a) > 2 else 0.0
    z_tau = (m_up - m_dn) / math.sqrt(m_up + m_dn) if (m_up + m_dn) > 0 else 0.0
    print(f"  {label:38s} (N={len(a):6,}): S={S:+.5f} (z={z_S:+6.2f}) | tau={tau:+.5f} (z={z_tau:+6.2f}) | J10={J10:+6d} (z={z_J:+6.2f})")

# 1. CNEOS Fireballs
with open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json") as f:
    fb = json.load(f)
rows = []
for r in fb["data"]:
    dt = datetime.strptime(r[0], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp()
    en = float(r[1])
    rows.append((dt, en))
rows.sort(key=lambda x: x[0])
fb_t = np.array([x[0] for x in rows])
fb_e = np.array([x[1] for x in rows])
fb_dt = np.diff(fb_t)
print("=== CNEOS FIREBALLS (NASA/JPL) ===")
seq_tr_stats(fb_dt, "CNEOS inter-arrival dt")
seq_tr_stats(fb_e, "CNEOS radiated energy E")

# 2. ComCat Global Earthquakes (glob_2023..2025 + old_1975..1999)
def load_comcat(patterns, min_mag=5.0):
    evs = []
    seen = set()
    for pat in patterns:
        for p in sorted(glob.glob(pat)):
            with open(p, newline='') as f:
                rd = csv.DictReader(f)
                for row in rd:
                    if row.get('type', 'earthquake') != 'earthquake':
                        continue
                    try:
                        m = float(row['mag'])
                        if m < min_mag: continue
                        t_str = row['time'].replace('Z', '+00:00')
                        ts = datetime.fromisoformat(t_str).timestamp()
                        lat = float(row['latitude'])
                        lon = float(row['longitude'])
                        eid = row['id']
                    except Exception:
                        continue
                    if eid in seen: continue
                    seen.add(eid)
                    evs.append((ts, m, lat, lon))
    evs.sort(key=lambda x: x[0])
    return evs

def gk_window(m):
    # Gardner & Knopoff (1974) space (km) and time (days) windows
    dist_km = 10.0 ** (0.1238 * m + 0.983)
    if m >= 6.5:
        days = 10.0 ** (0.032 * m + 2.7389)
    else:
        days = 10.0 ** (0.5409 * m - 0.547)
    return dist_km, days * 86400.0

def haversine_km(lat1, lon1, lat2, lon2):
    r = 6371.0
    p1, p2 = math.radians(lat1), math.radians(lat2)
    dp = math.radians(lat2 - lat1)
    dl = math.radians(lon2 - lon1)
    a = math.sin(dp/2)**2 + math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2 * r * math.asin(min(1.0, math.sqrt(a)))

def decluster_gk(evs):
    """Standard Gardner-Knopoff declustering: process from largest mag down, mark smaller events within (R, T) AFTER (and foreshocks? test both after-only and symmetric!)."""
    # Actually standard GK: for each mainshock i, remove smaller events j with t_i < t_j <= t_i + T(M_i) and dist <= R(M_i)
    n = len(evs)
    order = sorted(range(n), key=lambda i: -evs[i][1])
    is_after = np.zeros(n, dtype=bool)
    ts_arr = np.array([e[0] for e in evs])
    for i in order:
        if is_after[i]: continue
        ti, mi, lati, loni = evs[i]
        R, T = gk_window(mi)
        # binary search for time window (ti, ti + T]
        lo = int(np.searchsorted(ts_arr, ti, side='right'))
        hi = int(np.searchsorted(ts_arr, ti + T, side='right'))
        for j in range(lo, hi):
            if not is_after[j] and evs[j][1] <= mi:
                if haversine_km(lati, loni, evs[j][2], evs[j][3]) <= R:
                    is_after[j] = True
    return [evs[i] for i in range(n) if not is_after[i]]

print("\n=== COMCAT GLOBAL EARTHQUAKES (1975-1999 contiguous 25-yr block) ===")
eq_old = load_comcat(["/workspace/axiom-zero/notes/cycle100/old_*.csv"], min_mag=5.0)
if eq_old:
    t_old = np.array([e[0] for e in eq_old])
    m_old = np.array([e[1] for e in eq_old])
    seq_tr_stats(np.diff(t_old), "Raw M>=5.0 inter-arrival dt")
    seq_tr_stats(m_old, "Raw M>=5.0 magnitude M")
    eq_gk = decluster_gk(eq_old)
    t_gk = np.array([e[0] for e in eq_gk])
    m_gk = np.array([e[1] for e in eq_gk])
    seq_tr_stats(np.diff(t_gk), "GK-declustered M>=5.0 dt")
    seq_tr_stats(m_gk, "GK-declustered M>=5.0 mag M")
    eq_65 = [e for e in eq_old if e[1] >= 6.5]
    seq_tr_stats(np.diff([e[0] for e in eq_65]), "Raw M>=6.5 inter-arrival dt")
    seq_tr_stats([e[1] for e in eq_65], "Raw M>=6.5 magnitude M")

print("\n=== COMCAT GLOBAL EARTHQUAKES (2023-2025 modern block) ===")
eq_mod = load_comcat(["/workspace/axiom-zero/notes/cycle100/glob_*.csv"], min_mag=5.0)
if eq_mod:
    t_mod = np.array([e[0] for e in eq_mod])
    m_mod = np.array([e[1] for e in eq_mod])
    seq_tr_stats(np.diff(t_mod), "Modern Raw M>=5.0 dt")
    seq_tr_stats(m_mod, "Modern Raw M>=5.0 mag M")
    eq_mgk = decluster_gk(eq_mod)
    seq_tr_stats(np.diff([e[0] for e in eq_mgk]), "Modern GK-declustered M>=5.0 dt")
    seq_tr_stats([e[1] for e in eq_mgk], "Modern GK-declustered M>=5.0 mag M")
