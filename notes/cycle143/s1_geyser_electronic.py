import json, datetime
import numpy as np

SYNODIC_S = 29.530588853 * 86400.0
M2_S = 12.4206012 * 3600.0
SOLAR_D = 86400.0
LUNAR_D = 24.8412024 * 3600.0

def rayleigh_Z(times_s, period_s):
    if len(times_s) < 20:
        return np.nan, np.nan
    ph = 2.0 * np.pi * (times_s % period_s) / period_s
    c = np.mean(np.cos(ph))
    s = np.mean(np.sin(ph))
    R = np.hypot(c, s)
    Z = len(times_s) * R * R
    return float(Z), float(R)

def nonsense_rank(times_s, target_P, band_lo, band_hi, n_grid=200):
    z_obs, _ = rayleigh_Z(times_s, target_P)
    if np.isnan(z_obs):
        return np.nan, np.nan
    periods = np.linspace(band_lo, band_hi, n_grid)
    # exclude 1% around target and solar/lunar harmonics
    zs = []
    for p in periods:
        if abs(p - target_P) / target_P < 0.01:
            continue
        if abs(p - 43200.0) / 43200.0 < 0.015 or abs(p - 86400.0) / 86400.0 < 0.015:
            continue
        z, _ = rayleigh_Z(times_s, p)
        zs.append(z)
    zs = np.array(zs)
    rank = float(np.mean(zs >= z_obs))
    return z_obs, rank

for name, fname in [("Daisy", "gt_4_Daisy.json"), ("Old_Faithful", "gt_2_Old_Faithful.json"), ("Grand", "gt_13_Grand.json")]:
    path = f"/workspace/axiom-zero/notes/cycle140/data/{fname}"
    with open(path) as f:
        d = json.load(f)
    rows = d["eruptions"] if isinstance(d, dict) and "eruptions" in d else d
    print(f"\n=== {name} (total rows={len(rows)}) ===")
    # Extract timestamps and flags
    ts_all, is_E, is_wc, is_exact = [], [], [], []
    for r in rows:
        try:
            t = int(r["time"])
        except Exception:
            continue
        ts_all.append(t)
        is_E.append(str(r.get("E", "0")) == "1")
        is_wc.append(str(r.get("wc", "0")) == "1")
        is_exact.append(str(r.get("exact", "0")) == "1")
    ts_all = np.array(ts_all, dtype=np.float64)
    is_E = np.array(is_E)
    is_wc = np.array(is_wc)
    is_exact = np.array(is_exact)
    print(f"Counts: exact={is_exact.sum()}, E(electronic)={is_E.sum()}, wc(webcam)={is_wc.sum()}, visual(not E,not wc)={(~is_E & ~is_wc).sum()}")
    # Local hour in Mountain Time (UTC-6 summer / UTC-7 winter; use UTC-6.5 fixed proxy or exact MST=-7/MDT=-6)
    # Better: compute exact America/Denver local hour using zoneinfo
    from zoneinfo import ZoneInfo
    tz = ZoneInfo("America/Denver")
    hours = np.array([datetime.datetime.fromtimestamp(t, tz=tz).hour for t in ts_all])
    is_day = (hours >= 8) & (hours < 16)
    is_night = (hours >= 22) | (hours < 4)

    subsets = [
        ("ALL exact", is_exact),
        ("Electronic (E==1)", is_E),
        ("Electronic exact", is_E & is_exact),
        ("Webcam (wc==1, E==0)", is_wc & ~is_E),
        ("Visual (E==0, wc==0)", ~is_E & ~is_wc),
        ("Day (08-16 local, exact)", is_day & is_exact),
        ("Night (22-04 local, exact)", is_night & is_exact),
        ("Electronic Day", is_E & is_day),
        ("Electronic Night", is_E & is_night),
        ("Non-E Day", ~is_E & is_day & is_exact),
        ("Non-E Night", ~is_E & is_night & is_exact),
    ]
    print(f"{'Subset':<28} {'N':>7} {'Z_syn':>8} {'rk_syn':>7} {'Z_M2':>8} {'rk_M2':>7} {'Z_lunD':>8}")
    for label, mask in subsets:
        t_sub = ts_all[mask]
        if len(t_sub) < 50:
            print(f"{label:<28} {len(t_sub):>7}   (too few)")
            continue
        z_syn, rk_syn = nonsense_rank(t_sub, SYNODIC_S, 20*86400, 45*86400, 150)
        z_m2, rk_m2 = nonsense_rank(t_sub, M2_S, 11.0*3600, 14.0*3600, 150)
        z_ld, _ = rayleigh_Z(t_sub, LUNAR_D)
        print(f"{label:<28} {len(t_sub):>7} {z_syn:>8.2f} {rk_syn:>7.3f} {z_m2:>8.2f} {rk_m2:>7.3f} {z_ld:>8.2f}")
