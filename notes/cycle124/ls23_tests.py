#!/usr/bin/env python3
"""
(A) P2a supplement: Riemann zeta zeros (notes/cycle70/zeros1).
(B) LS-2 (H45.3): Sunspot-group emergence A_gap across heliographic scales + Earthquake multivariate irreversibility (magnitude & spatial step lengths).
(C) LS-3 (H39.10): CNEOS .9-km altitude deficit unit-conversion & rounding test.
"""
import csv, json, math, os, glob
import numpy as np
from scipy import stats
from datetime import datetime

# === (A) Riemann Zeta Zeros (P2a) ===
print("=== (A) Riemann Zeta Zeros (P2a Null Control) ===")
zpath = "/workspace/axiom-zero/notes/cycle70/zeros1"
zvals = np.loadtxt(zpath)
sp = np.diff(zvals)
sp_u = sp * np.log(zvals[:-1] / (2 * math.pi)) / (2 * math.pi)
dx = np.diff(sp_u)
nz = dx[dx != 0]
S = (nz > 0).mean() - 0.5
tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
nb = len(dx) // 200
seS = ((dx[:nb*200] > 0).reshape(nb, 200).mean(axis=1) - 0.5).std(ddof=1) / math.sqrt(nb)
nbt = len(tr) // 200
seT = tr[:nbt*200].reshape(nbt, 200).mean(axis=1).std(ddof=1) / math.sqrt(nbt)
print(f"  Odlyzko zeros1 (N={len(zvals)}): A_gap={S:+.6f}+/-{seS:.6f} (z={S/seS:+.2f}) | tau_rev={tr.mean():+.6f}+/-{seT:.6f} (z={tr.mean()/seT:+.2f})")

# === (B1) LS-2 Part A: Sunspot Group Emergence (notes/cycle97/groups.npz) ===
print("\n=== (B1) LS-2 Part A: Sunspot Group Emergence Time-Reversal Asymmetry (T36 x T45) ===")
npz = np.load("/workspace/axiom-zero/notes/cycle97/groups.npz")
R = npz["R"]   # [jd, area, carrington_lon, lat, cmd]
ep = npz["ep"]
# First observation of each episode (emergence / first appearance)
_, first_idx = np.unique(ep, return_index=True)
E = R[first_idx]
# Also compute max area per episode
print(f"  Total episodes: {len(E)}")

def sunspot_agap(label, arr):
    print(f"  -- {label} (N={len(arr)}) --")
    t_sg, area_sg, lon_sg, lat_sg, cmd_sg = arr[:,0], arr[:,1], arr[:,2], arr[:,3], arr[:,4]
    for scl in [3, 5, 10, 15, 30, 60, 360]:
        if scl == 360:
            cells = np.zeros(len(t_sg), dtype=int)
        else:
            ilat = np.floor((lat_sg + 90.0) / scl).astype(int)
            ilon = np.floor((lon_sg % 360.0) / scl).astype(int)
            cells = ilat * 1000 + ilon
        idx = np.lexsort((t_sg, cells))
        c_s, t_s = cells[idx], t_sg[idx]
        cuts = np.flatnonzero(np.diff(c_s) != 0) + 1
        starts = np.concatenate([[0], cuts]); ends = np.concatenate([cuts, [len(c_s)]])
        pos_cnt = neg_cnt = tie_cnt = n_pairs = 0
        for s, e in zip(starts, ends):
            if e - s < 3: continue
            g = np.diff(t_s[s:e])
            dg = np.diff(g)
            pos_cnt += int((dg > 0).sum())
            neg_cnt += int((dg < 0).sum())
            tie_cnt += int((dg == 0).sum())
            n_pairs += len(dg)
        nz = pos_cnt + neg_cnt
        A = (pos_cnt - neg_cnt) / (2.0 * nz) if nz else 0.0
        se = 0.5 / math.sqrt(nz) if nz else 1.0
        print(f"    R={scl:3d} deg: N_pairs={n_pairs:5d} (nz={nz:5d}, tie={tie_cnt/max(1,n_pairs):.3f}) | A_gap={A:+.5f}+/-{se:.5f} (z={A/se:+5.2f})")

sunspot_agap("All first appearances (1874-2016)", E)
# Disk-interior emergences only (|cmd| < 60 deg, excluding east-limb rotation appearances)
sunspot_agap("Disk-interior emergences (|CMD|<60 deg)", E[np.abs(E[:,4]) < 60.0])

# === (B2) LS-2 Part B: Earthquake Multivariate Irreversibility (M>=5.0, 2000-2025) ===
print("\n=== (B2) LS-2 Part B: Earthquake Multivariate Irreversibility (Magnitude & Spatial Step) ===")
eq_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_2000*.csv"))
times, lats, lons, mags = [], [], [], []
with open(eq_files[0]) as f:
    r = csv.DictReader(f)
    for row in r:
        try:
            m = float(row["mag"])
            if m < 5.0: continue
            ts = row["time"].replace("Z", "+00:00")
            dt = datetime.fromisoformat(ts).timestamp() / 86400.0
            times.append(dt); lats.append(float(row["latitude"])); lons.append(float(row["longitude"])); mags.append(m)
        except: pass
times = np.array(times); lats = np.array(lats); lons = np.array(lons); mags = np.array(mags)
ord_e = np.argsort(times)
times, lats, lons, mags = times[ord_e], lats[ord_e], lons[ord_e], mags[ord_e]
print(f"  Loaded M>=5.0 earthquakes: N={len(times)}")

keep = np.ones(len(times), dtype=bool)
for i in range(len(times)):
    if not keep[i]: continue
    j = i + 1
    while j < len(times) and times[j] - times[i] <= 30.0:
        if keep[j]:
            dlat = (lats[j] - lats[i]) * 111.0
            dlon = (lons[j] - lons[i]) * 111.0 * math.cos(math.radians(lats[i]))
            if dlat*dlat + dlon*dlon <= 200.0*200.0:
                if mags[j] <= mags[i]:
                    keep[j] = False
        j += 1
print(f"  Declustered (30d/200km): N={keep.sum()}")

def eq_multivar(label, t, la, lo, mg):
    print(f"  -- {label} --")
    for scl in [0.25, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0, 360.0]:
        if scl == 360.0:
            cells = np.zeros(len(t), dtype=int)
        else:
            cells = np.floor((la + 90.0) / scl).astype(int) * 10000 + np.floor((lo + 180.0) / scl).astype(int)
        idx = np.lexsort((t, cells))
        cs, ts, las, los, mgs = cells[idx], t[idx], la[idx], lo[idx], mg[idx]
        cuts = np.flatnonzero(np.diff(cs) != 0) + 1
        starts = np.concatenate([[0], cuts]); ends = np.concatenate([cuts, [len(cs)]])
        m_pos = m_neg = 0
        tr_m_list = []
        d_pos = d_neg = 0
        for s, e in zip(starts, ends):
            if e - s < 3: continue
            dm = np.diff(mgs[s:e])
            m_pos += int((dm > 0).sum()); m_neg += int((dm < 0).sum())
            tr_m = np.sign(dm[:-1]) * dm[1:] - dm[:-1] * np.sign(dm[1:])
            tr_m_list.append(tr_m)
            dla = np.diff(las[s:e]) * 111.0
            dlo = np.diff(los[s:e]) * 111.0 * np.cos(np.radians(las[s:e-1]))
            dist = np.hypot(dla, dlo)
            dd = np.diff(dist)
            d_pos += int((dd > 0).sum()); d_neg += int((dd < 0).sum())
        nz_m = m_pos + m_neg
        Sm = (m_pos - m_neg) / (2.0 * nz_m) if nz_m else 0.0
        zSm = Sm / (0.5 / math.sqrt(nz_m)) if nz_m else 0.0
        tr_all = np.concatenate(tr_m_list) if tr_m_list else np.array([0.0])
        tau_m = tr_all.mean(); se_tm = tr_all.std() / math.sqrt(len(tr_all))
        nz_d = d_pos + d_neg
        Ad = (d_pos - d_neg) / (2.0 * nz_d) if nz_d else 0.0
        zAd = Ad / (0.5 / math.sqrt(nz_d)) if nz_d else 0.0
        print(f"    R={scl:6.2f}°: S_inc(M)={Sm:+.5f} (z={zSm:+5.2f}) | tau_rev(M)={tau_m:+.5f} (z={tau_m/se_tm:+5.2f}) | A_dist={Ad:+.5f} (z={zAd:+5.2f}) [nz_d={nz_d}]")

eq_multivar("RAW M>=5.0", times, lats, lons, mags)
eq_multivar("DECLUSTERED M>=5.0", times[keep], lats[keep], lons[keep], mags[keep])

# === (C) LS-3 (H39.10): CNEOS .9-km Altitude Deficit ===
print("\n=== (C) LS-3 (H39.10): CNEOS Altitude Tenth-Digit Distribution & Unit-Conversion Test ===")
with open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json") as f:
    raw = json.load(f)
idx = {k: i for i, k in enumerate(raw["fields"])}
alts_post, alts_pre = [], []
for r in raw["data"]:
    if r[idx["alt"]] is None: continue
    yr = int(r[idx["date"]][:4]) + (int(r[idx["date"]][5:7]) - 1)/12.0 + (int(r[idx["date"]][8:10]) - 1)/365.25
    a = float(r[idx["alt"]])
    if yr >= 2012.56: alts_post.append(a)
    else: alts_pre.append(a)

for lbl, arr in [("Post-2012.56", alts_post), ("Pre-2012.56", alts_pre)]:
    arr = np.array(arr)
    tenths = np.round(arr * 10).astype(int) % 10
    cnts = np.bincount(tenths, minlength=10)
    print(f"  {lbl} (N={len(arr)}): tenths 0..9 = {cnts.tolist()}")
    sub = cnts[[1,2,3,4,6,7,8,9]]
    chi2, p = stats.chisquare(sub)
    print(f"    Non-.0/.5 tenths [1,2,3,4,6,7,8,9] = {sub.tolist()} | chi2={chi2:.2f}, p={p:.2e}")

print("  Unit-conversion tenth-digit signatures (15..70 km):")
units = [
    ("1 kft (0.3048 km)", 0.3048),
    ("0.5 kft (0.1524 km)", 0.1524),
    ("2 kft (0.6096 km)", 0.6096),
    ("5 kft (1.524 km)", 1.524),
    ("1 statute mile (1.60934 km)", 1.609344),
    ("0.5 mile (0.80467 km)", 0.804672),
    ("1 nmi (1.852 km)", 1.852),
    ("0.5 nmi (0.926 km)", 0.926),
    ("1/3 km (0.3333 km)", 1.0/3.0),
    ("0.2 km", 0.2),
    ("0.25 km", 0.25),
    ("0.5 km", 0.5),
]
for uname, u in units:
    ks = np.arange(int(15/u), int(70/u) + 1)
    vals_u = np.round(ks * u, 1)
    t_u = np.round(vals_u * 10).astype(int) % 10
    c_u = np.bincount(t_u, minlength=10)
    print(f"    {uname:28s}: tenths={c_u.tolist()} (d9={c_u[9]})")
