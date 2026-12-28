#!/usr/bin/env python3
import csv, math
import numpy as np

def z_pair(a, b):
    return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0

def analyze_series(name, vals, pct=95.0, decluster_sep=14):
    # vals: 1D float array with np.nan for missing
    ok = ~np.isnan(vals)
    # Continuous dX/dt on consecutive valid days
    d = vals[1:] - vals[:-1]
    d_ok = d[~np.isnan(d)]
    n_up = int(np.sum(d_ok > 0))
    n_dn = int(np.sum(d_ok < 0))
    z_down = z_pair(n_dn, n_up) # >0 fast-rise/slow-decay; <0 slow-rise/fast-drop (inverted!)
    q95_abs = float(np.quantile(np.abs(d_ok), 0.95))
    big_up = int(np.sum(d_ok >= q95_abs))
    big_dn = int(np.sum(d_ok <= -q95_abs))
    z_big_up = z_pair(big_up, big_dn) # >0 big jumps up; <0 big jumps down (cold fronts / crashes!)

    # Raw exceedances above top-(100-pct)% threshold
    v_valid = vals[ok]
    thr = float(np.quantile(v_valid, pct / 100.0))
    idx = np.where(ok & (vals >= thr))[0]
    ev_v = vals[idx]
    gaps = np.diff(idx)
    tie1 = float(np.mean(gaps == 1)) if len(gaps) > 0 else 0.0

    # Unmarked 3-gap motifs
    c123=c321=c132=c231=c213=c312=0
    if len(gaps) >= 3:
        s1, s2, s3 = gaps[:-2], gaps[1:-1], gaps[2:]
        c123 = int(np.sum((s1<s2)&(s2<s3))); c321 = int(np.sum((s1>s2)&(s2>s3)))
        c132 = int(np.sum((s1<s3)&(s3<s2))); c231 = int(np.sum((s3<s1)&(s1<s2)))
        c213 = int(np.sum((s2<s1)&(s1<s3))); c312 = int(np.sum((s2<s3)&(s3<s1)))
    z1, z2, z3 = z_pair(c123, c321), z_pair(c132, c231), z_pair(c213, c312)
    chi2 = z1*z1 + z2*z2 + z3*z3

    # M1 on raw exceedances (top-20% of exceedances): dt_after < dt_before (+) vs > (-)
    q80_e = float(np.quantile(ev_v, 0.80))
    na = nb = 0
    for i in range(1, len(idx) - 1):
        if ev_v[i] >= q80_e:
            db = idx[i] - idx[i-1]
            da = idx[i+1] - idx[i]
            if da < db: na += 1
            elif da > db: nb += 1
    M1_raw = z_pair(na, nb)

    # M2_1d on adjacent exceedance pairs (gap == 1): v[i+1] < v[i] (+) vs v[i+1] > v[i] (-)
    adj = np.where(gaps == 1)[0]
    m2_dn = int(np.sum(ev_v[adj+1] < ev_v[adj]))
    m2_up = int(np.sum(ev_v[adj+1] > ev_v[adj]))
    M2_1d = z_pair(m2_dn, m2_up)

    # Declustered peaks (minimum separation decluster_sep days, greedy highest peak)
    # Standard run-clustering: group exceedances separated by < decluster_sep, take max in each cluster
    peaks_t, peaks_v = [], []
    if len(idx) > 0:
        cur_t, cur_v = idx[0], ev_v[0]
        last_t = idx[0]
        for k in range(1, len(idx)):
            if idx[k] - last_t < decluster_sep:
                if ev_v[k] > cur_v:
                    cur_t, cur_v = idx[k], ev_v[k]
                last_t = idx[k]
            else:
                peaks_t.append(cur_t); peaks_v.append(cur_v)
                cur_t, cur_v = idx[k], ev_v[k]
                last_t = idx[k]
        peaks_t.append(cur_t); peaks_v.append(cur_v)
    peaks_t = np.array(peaks_t); peaks_v = np.array(peaks_v)
    dna = dnb = 0
    if len(peaks_t) >= 5:
        dq80 = float(np.quantile(peaks_v, 0.80))
        for i in range(1, len(peaks_t) - 1):
            if peaks_v[i] >= dq80:
                db = peaks_t[i] - peaks_t[i-1]
                da = peaks_t[i+1] - peaks_t[i]
                if da < db: dna += 1
                elif da > db: dnb += 1
    M1_dec = z_pair(dna, dnb)
    # Unmarked chi2 on declustered peaks
    dg = np.diff(peaks_t)
    dc123=dc321=dc132=dc231=dc213=dc312=0
    if len(dg) >= 3:
        s1, s2, s3 = dg[:-2], dg[1:-1], dg[2:]
        dc123 = int(np.sum((s1<s2)&(s2<s3))); dc321 = int(np.sum((s1>s2)&(s2>s3)))
        dc132 = int(np.sum((s1<s3)&(s3<s2))); dc231 = int(np.sum((s3<s1)&(s1<s2)))
        dc213 = int(np.sum((s2<s1)&(s1<s3))); dc312 = int(np.sum((s2<s3)&(s3<s1)))
    dchi2 = z_pair(dc123,dc321)**2 + z_pair(dc132,dc231)**2 + z_pair(dc213,dc312)**2

    print(f"{name:22s} N={len(v_valid):6d} z_dn={z_down:+6.2f} z_bigUp={z_big_up:+6.2f} | raw N={len(idx):4d} tie1={tie1:.2f} chi2={chi2:6.2f} zm={z1:+5.2f} M1={M1_raw:+6.2f} ({na}/{nb}) M2_1d={M2_1d:+6.2f} | dec({decluster_sep}d) N={len(peaks_t):3d} chi2={dchi2:5.2f} M1={M1_dec:+5.2f} ({dna}/{dnb})")

def load_ghcn_tmax_anom(path):
    # Read DATE, TMAX (tenths of deg C), deseasonalize by MM-DD climatology
    rows = []
    with open(path, newline="") as f:
        r = csv.DictReader(f)
        for row in r:
            dt = row.get("DATE", "")
            tm = row.get("TMAX", "").strip()
            if not dt or len(dt) < 10: continue
            val = float(tm) / 10.0 if tm != "" else np.nan
            rows.append((dt, val))
    # Build contiguous daily array from min date to max date
    from datetime import date, timedelta
    d0 = date.fromisoformat(rows[0][0])
    d1 = date.fromisoformat(rows[-1][0])
    n_days = (d1 - d0).days + 1
    arr = np.full(n_days, np.nan)
    mmdd = [""] * n_days
    for k in range(n_days):
        dk = d0 + timedelta(days=k)
        mmdd[k] = f"{dk.month:02d}-{dk.day:02d}"
    for dt, val in rows:
        k = (date.fromisoformat(dt) - d0).days
        if 0 <= k < n_days:
            arr[k] = val
    # Compute calendar-day mean (use 1950+ if very long, or all valid)
    by_day = {}
    for k, v in enumerate(arr):
        if not np.isnan(v):
            by_day.setdefault(mmdd[k], []).append(v)
    clim = {m: float(np.mean(vs)) for m, vs in by_day.items()}
    anom = np.array([arr[k] - clim[mmdd[k]] if not np.isnan(arr[k]) else np.nan for k in range(n_days)])
    return anom

print("=== LS-1A (H45.37): NOAA GHCN-Daily Deseasonalized TMAX (Warm-Anomaly Top-5% & Cold-Anomaly Top-5%) ===")
stations = [
    ("Chicago_OHare", "ghcn_chicago.csv"),
    ("Minneapolis", "ghcn_minneapolis.csv"),
    ("Denver", "ghcn_denver.csv"),
    ("NYC_CentralPark", "ghcn_nyc.csv"),
    ("Miami", "ghcn_miami.csv"),
    ("SanFrancisco", "ghcn_sfo.csv"),
]
for label, fn in stations:
    anom = load_ghcn_tmax_anom(f"/workspace/axiom-zero/notes/cycle140/data/{fn}")
    analyze_series(label + " [WARM+]", anom, pct=95.0, decluster_sep=14)
    analyze_series(label + " [COLD-]", -anom, pct=95.0, decluster_sep=14)

print("\n=== LS-1B (H45.37): Equity Indices (NASDAQ 1971-2025, SP500 2016-2025) vs VIX ===")
def load_fred(path):
    vals = []
    with open(path) as f:
        r = csv.reader(f)
        hdr = next(r)
        for row in r:
            if len(row) >= 2 and row[1] not in ("", "."):
                try: vals.append(float(row[1]))
                except ValueError: pass
    return np.array(vals, dtype=np.float64)

for label, path in [("NASDAQ_logP_detr", "/workspace/axiom-zero/notes/cycle138/fred_nasdaqcom.csv"),
                    ("SP500_logP_detr", "/workspace/axiom-zero/notes/cycle140/data/fred_sp500.csv"),
                    ("VIX_raw_control", "/workspace/axiom-zero/notes/cycle138/fred_vixcls.csv")]:
    v = load_fred(path)
    if "logP" in label:
        lp = np.log(v)
        # Detrend with 252-day trailing moving average (deviation from 1-yr trend)
        w = 252
        ma = np.convolve(lp, np.ones(w)/w, mode="valid")
        dev = lp[w-1:] - ma
        analyze_series(label + " [HIGH]", dev, pct=95.0, decluster_sep=14)
        analyze_series(label + " [CRASH]", -dev, pct=95.0, decluster_sep=14)
    else:
        analyze_series(label + " [HIGH]", v, pct=95.0, decluster_sep=14)
