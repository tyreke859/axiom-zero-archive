#!/usr/bin/env python3
"""Full 26-year (2000-2025, N=46,523) Earthquake Multivariate Irreversibility (LS-2 Part B) + CNEOS .9 vel split."""
import csv, json, math, glob
import numpy as np
from datetime import datetime

eq_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_20*.csv"))
print(f"Loading {len(eq_files)} files: {eq_files[0]} .. {eq_files[-1]}")
times, lats, lons, mags = [], [], [], []
for fn in eq_files:
    with open(fn) as f:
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
print(f"Total M>=5.0 (2000-2025): N={len(times)}")

# 30d / 200km larger-preceding declustering (same as E161)
keep = np.ones(len(times), dtype=bool)
for i in range(len(times)):
    if not keep[i]: continue
    j = i + 1
    ti = times[i]; lai = lats[i]; loi = lons[i]; mi = mags[i]
    cos_la = math.cos(math.radians(lai))
    while j < len(times) and times[j] - ti <= 30.0:
        if keep[j] and mags[j] <= mi:
            dlat = (lats[j] - lai) * 111.0
            dlon = (lons[j] - loi) * 111.0 * cos_la
            if dlat*dlat + dlon*dlon <= 40000.0:
                keep[j] = False
        j += 1
print(f"Declustered (30d/200km): N={keep.sum()}")

def eq_multivar(label, t, la, lo, mg):
    print(f"\n=== {label} (N={len(t)}) ===")
    for scl in [0.25, 0.5, 1.0, 2.0, 5.0, 10.0, 30.0, 90.0, 360.0]:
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
        Sm = (m_pos - m_neg) / (2.0 * nz_m)
        zSm = Sm / (0.5 / math.sqrt(nz_m))
        tr_all = np.concatenate(tr_m_list)
        tau_m = tr_all.mean(); se_tm = tr_all.std() / math.sqrt(len(tr_all))
        nz_d = d_pos + d_neg
        Ad = (d_pos - d_neg) / (2.0 * nz_d)
        zAd = Ad / (0.5 / math.sqrt(nz_d))
        print(f"  R={scl:6.2f}°: S_inc(M)={Sm:+.5f} (z={zSm:+6.2f}) | tau_rev(M)={tau_m:+.5f} (z={tau_m/se_tm:+6.2f}) | A_dist={Ad:+.5f} (z={zAd:+6.2f}) [nz_d={nz_d:5d}]")

eq_multivar("RAW M>=5.0 (2000-2025)", times, lats, lons, mags)
eq_multivar("DECLUSTERED M>=5.0 (2000-2025)", times[keep], lats[keep], lons[keep], mags[keep])

# Quick CNEOS .9 check by velocity solution
print("\n=== CNEOS Post-2012.56 Tenth-Digit Split by Velocity Solution ===")
with open("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json") as f:
    raw = json.load(f)
idx = {k: i for i, k in enumerate(raw["fields"])}
for has_v in [True, False]:
    alts = []
    for r in raw["data"]:
        if r[idx["alt"]] is None: continue
        yr = int(r[idx["date"]][:4]) + (int(r[idx["date"]][5:7]) - 1)/12.0 + (int(r[idx["date"]][8:10]) - 1)/365.25
        if yr < 2012.56: continue
        v_ok = (r[idx["vel"]] is not None)
        if v_ok == has_v: alts.append(float(r[idx["alt"]]))
    cnts = np.bincount(np.round(np.array(alts) * 10).astype(int) % 10, minlength=10)
    print(f"  vel={str(has_v):5s} (N={len(alts):3d}): tenths 0..9 = {cnts.tolist()}")
