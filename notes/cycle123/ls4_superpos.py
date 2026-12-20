#!/usr/bin/env python3
"""LS-4 (H46.3): Spatial superposition erasing of point-process time-irreversibility (Earthquakes vs Tropical Cyclones)."""
import glob, csv, math, datetime as dt
import numpy as np
from collections import defaultdict

rng = np.random.default_rng(123)

def agap_stats(ts_list, B=1000):
    """Given list of sorted timestamp arrays (one per cell/season), compute pooled A_gap and cell-cluster bootstrap SE."""
    # Collect per-group (n_gt, n_nz) for cluster bootstrap over groups!
    grp_gt, grp_nz = [], []
    for ts in ts_list:
        if len(ts) < 3: continue
        gaps = np.diff(ts)
        g1, g2 = gaps[:-1], gaps[1:]
        m = (g1 != g2)
        if m.sum() == 0: continue
        grp_gt.append(int((g2[m] > g1[m]).sum()))
        grp_nz.append(int(m.sum()))
    if not grp_nz:
        return np.nan, np.nan, np.nan, 0, 0
    grp_gt = np.array(grp_gt, dtype=float)
    grp_nz = np.array(grp_nz, dtype=float)
    tot_nz = grp_nz.sum()
    A_obs = grp_gt.sum() / tot_nz - 0.5
    # Exact binomial SE if 1 group, else cluster bootstrap over groups (and also binomial SE for comparison)
    se_bin = 0.5 / math.sqrt(tot_nz)
    if len(grp_nz) >= 5:
        idx = rng.integers(0, len(grp_nz), size=(B, len(grp_nz)))
        A_b = grp_gt[idx].sum(axis=1) / grp_nz[idx].sum(axis=1) - 0.5
        se = max(se_bin, A_b.std())
    else:
        se = se_bin
    return A_obs, se, A_obs / se, int(tot_nz), len(grp_nz)

print("=== P4a: GLOBAL EARTHQUAKES M>=5.0 (2000-2025) SPATIAL-SCALE A_gap(R) ===")
q_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv"))
events = []
for fn in q_files:
    with open(fn) as f:
        for r in csv.DictReader(f):
            try:
                mag = float(r["mag"])
                if mag < 5.0: continue
                t = dt.datetime.fromisoformat(r["time"].replace("Z", "+00:00")).timestamp() / 86400.0
                lat = float(r["latitude"]); lon = float(r["longitude"])
                events.append((t, lat, lon, mag))
            except: pass
events.sort(key=lambda x: x[0])
t_arr = np.array([e[0] for e in events])
lat_arr = np.array([e[1] for e in events])
lon_arr = np.array([e[2] for e in events])
mag_arr = np.array([e[3] for e in events])
print(f"  Loaded N={len(events)} global M>=5.0 earthquakes")

# Simple 30-day / 200-km greedy declustering (same as E159 LS-2)
keep = np.ones(len(events), dtype=bool)
# Sort by magnitude descending? Or chronological forward window: E159 used chronological or mainshock-first; let's do mainshock-first (largest mag first)
order = np.argsort(-mag_arr)
cos_lat = np.cos(np.radians(lat_arr))
# Fast greedy: for each event in descending mag order, if kept, suppress events within +30d and 200km
# Even faster: sort chronologically, keep event i if no prior kept event within 30d and 200km (or larger mag within 30d/200km)
# Let's do standard forward-30d / 200km suppression from any kept event (chronological)
kept_t, kept_lat, kept_lon = [], [], []
keep_chron = np.zeros(len(events), dtype=bool)
# Actually let's use exact chronological window with sliding pointer
j0 = 0
for i in range(len(events)):
    ti, lati, loni = t_arr[i], lat_arr[i], lon_arr[i]
    while j0 < len(kept_t) and ti - kept_t[j0] > 30.0:
        j0 += 1
    is_as = False
    for j in range(j0, len(kept_t)):
        dlat = (lati - kept_lat[j]) * 111.19
        if abs(dlat) > 200.0: continue
        dlon = ((loni - kept_lon[j] + 180.0) % 360.0 - 180.0) * 111.19 * cos_lat[i]
        if dlat*dlat + dlon*dlon <= 200.0*200.0:
            is_as = True
            break
    if not is_as:
        keep_chron[i] = True
        kept_t.append(ti); kept_lat.append(lati); kept_lon.append(loni)
print(f"  After 30d/200km declustering: N={keep_chron.sum()} ({keep_chron.mean()*100:.1f}%)")

for label, mask in [("RAW M>=5.0", np.ones(len(events), dtype=bool)), ("DECLUSTERED (30d/200km)", keep_chron)]:
    print(f"\n  --- {label} ---")
    ts_m, lats_m, lons_m = t_arr[mask], lat_arr[mask], lon_arr[mask]
    for R in [0.25, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0, 90.0, 360.0]:
        if R >= 360.0:
            groups = [ts_m]
            rlbl = "global"
        else:
            cells = defaultdict(list)
            for t, la, lo in zip(ts_m, lats_m, lons_m):
                cells[(int(math.floor((la + 90.0) / R)), int(math.floor((lo + 180.0) / R)))].append(t)
            groups = [np.array(v) for v in cells.values()]
            rlbl = f"{R:5.2f} deg"
        A, se, z, npairs, ngrp = agap_stats(groups)
        print(f"    R={rlbl:10s}: A_gap={A:+.5f} +/- {se:.5f} (z={z:+.2f}) | pairs={npairs:6d}, cells={ngrp:5d}")

print("\n=== P4b: TROPICAL CYCLONE GENESIS (HURDAT2 Atlantic 1966-2025 & NE Pacific 1971-2025) ===")
def parse_hurdat_genesis(path, yr_min):
    """Extract first TS (>=34 kt) genesis (t_days, yr, lat, lon) per storm."""
    gen = []
    with open(path) as f:
        lines = f.read().splitlines()
    i = 0
    while i < len(lines):
        hdr = lines[i].split(',')
        if len(hdr) >= 3 and hdr[0].strip()[:2] in ("AL", "EP", "CP"):
            nrec = int(hdr[2].strip())
            found = False
            for j in range(i + 1, min(i + 1 + nrec, len(lines))):
                p = [x.strip() for x in lines[j].split(',')]
                if len(p) < 7: continue
                yr = int(p[0][:4])
                if yr < yr_min: break
                wind = int(p[6])
                if wind >= 34 and not found:
                    t = dt.datetime.strptime(p[0] + p[1], "%Y%m%d%H%M").timestamp() / 86400.0
                    lat = float(p[4][:-1]) * (-1.0 if p[4][-1] == 'S' else 1.0)
                    lon = float(p[5][:-1]) * (-1.0 if p[5][-1] == 'W' else 1.0)
                    gen.append((t, yr, lat, lon))
                    found = True
                    break
            i += 1 + nrec
        else:
            i += 1
    gen.sort(key=lambda x: x[0])
    return gen

for bname, path, ymin in [
    ("Atlantic HURDAT2 (1966+)", "/workspace/axiom-zero/notes/cycle77/hurdat2.txt", 1966),
    ("NE Pacific (1971+)", "/workspace/axiom-zero/notes/cycle88/nepac.txt", 1971),
]:
    gen = parse_hurdat_genesis(path, ymin)
    print(f"\n  --- {bname}: N={len(gen)} TS geneses ---")
    for R in [5.0, 10.0, 20.0, 360.0]:
        cells = defaultdict(list)
        for t, yr, la, lo in gen:
            if R >= 360.0:
                cells[(yr, 0, 0)].append(t)
            else:
                cells[(yr, int(math.floor((la + 90.0) / R)), int(math.floor((lo + 180.0) / R)))].append(t)
        groups = [np.array(sorted(v)) for v in cells.values()]
        rlbl = "basin/yr" if R >= 360.0 else f"{R:4.1f} deg/yr"
        A, se, z, npairs, ngrp = agap_stats(groups)
        print(f"    R={rlbl:12s}: A_gap={A:+.5f} +/- {se:.5f} (z={z:+.2f}) | pairs={npairs:4d}, groups={ngrp:3d}")
