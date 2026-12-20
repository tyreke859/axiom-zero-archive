#!/usr/bin/env python3
"""Follow-up 2 (H39.9): Deep diagnostic & disconfirmation of CNEOS integer-heaped altitude PM excess."""
import json, math, datetime as dt
import numpy as np
from scipy import stats
from scipy.optimize import minimize

def load_cneos(path):
    with open(path) as f:
        raw = json.load(f)
    fields = raw["fields"]
    idx = {k: i for i, k in enumerate(fields)}
    rows = []
    for r in raw["data"]:
        d_s = r[idx["date"]]
        t = dt.datetime.strptime(d_s, "%Y-%m-%d %H:%M:%S")
        yr = t.year + (t.timetuple().tm_yday - 1 + t.hour/24.0) / 365.25
        alt_s = r[idx["alt"]]
        lat_s, lat_d = r[idx["lat"]], r[idx["lat-dir"]]
        lon_s, lon_d = r[idx["lon"]], r[idx["lon-dir"]]
        e_s, ie_s = r[idx["energy"]], r[idx["impact-e"]]
        vel_s = r[idx["vel"]]
        vx_s = r[idx["vx"]] if "vx" in idx else None
        if alt_s is None or lon_s is None or lat_s is None:
            continue
        alt = float(alt_s)
        lat = float(lat_s) * (-1.0 if lat_d == 'S' else 1.0)
        lon = float(lon_s) * (-1.0 if lon_d == 'W' else 1.0)
        en = float(e_s) if e_s is not None else np.nan
        ie = float(ie_s) if ie_s is not None else np.nan
        ut = t.hour + t.minute/60.0 + t.second/3600.0
        lt = (ut + lon / 15.0) % 24.0
        pm = 1 if lt >= 12.0 else 0
        wknd = 1 if t.weekday() >= 5 else 0
        has_vel = 1 if vel_s is not None else 0
        heaped = 1 if abs(alt - round(alt)) < 1e-6 else 0
        frac_digit = int(round(alt * 10)) % 10
        alt_mult5 = 1 if (heaped and int(round(alt)) % 5 == 0) else 0
        lat_int = 1 if abs(lat - round(lat)) < 1e-6 else 0
        lon_int = 1 if abs(lon - round(lon)) < 1e-6 else 0
        # String precision checks
        alt_has_dot = 1 if '.' in str(alt_s) else 0
        rows.append({
            "date": d_s, "yr": yr, "alt": alt, "lat": lat, "lon": lon,
            "en": en, "ie": ie, "ut": ut, "lt": lt, "pm": pm, "wknd": wknd,
            "has_vel": has_vel, "heaped": heaped, "frac_digit": frac_digit,
            "alt_mult5": alt_mult5, "lat_int": lat_int, "lon_int": lon_int,
            "alt_has_dot": alt_has_dot, "alt_s": str(alt_s), "vel_s": vel_s,
            "vel": float(vel_s) if vel_s is not None else np.nan,
            "vx_s": vx_s
        })
    return rows

old_rows = load_cneos("/workspace/axiom-zero/notes/cycle102/fireball_all.json")
live_rows = load_cneos("/workspace/axiom-zero/notes/cycle123/fireball_live_20261219.json")
old_dates = set(r["date"] for r in old_rows)
new_rows = [r for r in live_rows if r["date"] not in old_dates]
print(f"Old snapshot: N={len(old_rows)} located+alt | Live 2026-12-19: N={len(live_rows)} | Newly added: N={len(new_rows)}")

# Use live_rows for full analysis, and also check new_rows separately for P2c!
post = [r for r in live_rows if r["yr"] >= 2012.56]
print(f"\n=== P2a: PRECISION & HEAPING FINGERPRINT (live 2012.56+, N={len(post)}) ===")
fd = np.array([r["frac_digit"] for r in post])
counts = np.bincount(fd, minlength=10)
print("  alt fractional digit (.0 to .9):", dict(zip(range(10), counts.tolist())))
chi2_19, p_19 = stats.chisquare(counts[1:])
print(f"  .0 fraction = {counts[0]/len(fd):.4f} (expected 0.1000) | chi2 on .1..9 = {chi2_19:.2f} (p={p_19:.4f})")
# Check alt_has_dot vs heaped!
heaped_rows = [r for r in post if r["heaped"]]
nonh_rows = [r for r in post if not r["heaped"]]
print(f"  Among heaped (N={len(heaped_rows)}): has_dot={sum(r['alt_has_dot'] for r in heaped_rows)} ({np.mean([r['alt_has_dot'] for r in heaped_rows]):.3f}), mult5={np.mean([r['alt_mult5'] for r in heaped_rows]):.3f} (exp 0.200)")
print(f"  Co-heaping check (heaped vs non-heaped):")
for field in ["lat_int", "lon_int", "wknd"]:
    mh = np.mean([r[field] for r in heaped_rows])
    mn = np.mean([r[field] for r in nonh_rows])
    tab = [[sum(r[field] for r in heaped_rows), len(heaped_rows)-sum(r[field] for r in heaped_rows)],
           [sum(r[field] for r in nonh_rows), len(nonh_rows)-sum(r[field] for r in nonh_rows)]]
    _, pf = stats.fisher_exact(tab)
    print(f"    {field:10s}: heaped={mh:.3f} vs non-heaped={mn:.3f} (Fisher p={pf:.4f})")
for field in ["alt", "en", "ie", "lat", "lon", "ut", "lt"]:
    vh = np.array([r[field] for r in heaped_rows], dtype=float)
    vn = np.array([r[field] for r in nonh_rows], dtype=float)
    vh, vn = vh[~np.isnan(vh)], vn[~np.isnan(vn)]
    u_stat, p_mw = stats.mannwhitneyu(vh, vn)
    print(f"    {field:10s}: med heaped={np.median(vh):7.2f} vs non-heaped={np.median(vn):7.2f} (MW p={p_mw:.4f})")

# Check if has_dot distinguishes true ".0" from integer-string!
hd_yes = [r for r in heaped_rows if r["alt_has_dot"] == 1]
hd_no  = [r for r in heaped_rows if r["alt_has_dot"] == 0]
print(f"  STRING FORMAT CHECK: heaped without dot (e.g. '37'): N={len(hd_no)}, vel_frac={np.mean([r['has_vel'] for r in hd_no]) if hd_no else np.nan:.3f}")
print(f"                       heaped WITH .0  (e.g. '37.0'): N={len(hd_yes)}, vel_frac={np.mean([r['has_vel'] for r in hd_yes]) if hd_yes else np.nan:.3f}")
print("  Sample heaped alt_s:", [r["alt_s"] for r in heaped_rows[:15]])

def fit_logit(X, y, names, label):
    if y.mean() in (0.0, 1.0) or len(y) < 20:
        print(f"  {label}: degenerate N={len(y)}")
        return None
    def nll(b):
        z = X @ b
        return np.sum(np.logaddexp(0.0, z) - y * z)
    def grad(b):
        p = 1.0 / (1.0 + np.exp(-np.clip(X @ b, -30, 30)))
        return X.T @ (p - y)
    res = minimize(nll, np.zeros(X.shape[1]), jac=grad, method="BFGS")
    b = res.x
    p = 1.0 / (1.0 + np.exp(-np.clip(X @ b, -30, 30)))
    H = X.T @ (X * (p * (1.0 - p))[:, None])
    se = np.sqrt(np.diag(np.linalg.inv(H)))
    print(f"  {label} (N={len(y)}, vel_frac={y.mean():.3f}):")
    for nm, bi, si in zip(names, b, se):
        zi = bi / si
        pi = 2.0 * stats.norm.sf(abs(zi))
        print(f"    {nm:14s}: beta={bi:+.4f} +/- {si:.4f} (z={zi:+.2f}, p={pi:.4f})")
    return dict(zip(names, zip(b, se)))

print("\n=== P2b: MULTIVARIABLE LOGISTIC REGRESSION (UT, energy, lat, weekend, alt controls) ===")
def build_X(sub):
    names = ["const", "alt", "log10_ie", "abs_lat", "PM", "cos_UT", "sin_UT", "wknd"]
    rows_ok = [r for r in sub if not np.isnan(r["ie"]) and r["ie"] > 0]
    y = np.array([r["has_vel"] for r in rows_ok], dtype=float)
    X = np.column_stack([
        np.ones(len(rows_ok)),
        [r["alt"] for r in rows_ok],
        [math.log10(r["ie"]) for r in rows_ok],
        [abs(r["lat"]) for r in rows_ok],
        [r["pm"] for r in rows_ok],
        [math.cos(2*math.pi*r["ut"]/24.0) for r in rows_ok],
        [math.sin(2*math.pi*r["ut"]/24.0) for r in rows_ok],
        [r["wknd"] for r in rows_ok],
    ])
    return X, y, names

for lbl, sub in [
    ("2012.56+ HEAPED", heaped_rows),
    ("2012.56+ NON-HEAPED", nonh_rows),
    ("2012.56-2017.99 HEAPED", [r for r in heaped_rows if r["yr"] < 2018.0]),
    ("2018.00+ HEAPED", [r for r in heaped_rows if r["yr"] >= 2018.0]),
]:
    X, y, nms = build_X(sub)
    fit_logit(X, y, nms, lbl)

# Interaction model on ALL 2012.56+
rows_ok = [r for r in post if not np.isnan(r["ie"]) and r["ie"] > 0]
y_all = np.array([r["has_vel"] for r in rows_ok], dtype=float)
nms_int = ["const", "alt", "log10_ie", "abs_lat", "PM", "heaped", "heaped_x_PM", "cos_UT", "sin_UT", "wknd"]
X_int = np.column_stack([
    np.ones(len(rows_ok)),
    [r["alt"] for r in rows_ok],
    [math.log10(r["ie"]) for r in rows_ok],
    [abs(r["lat"]) for r in rows_ok],
    [r["pm"] for r in rows_ok],
    [r["heaped"] for r in rows_ok],
    [r["heaped"] * r["pm"] for r in rows_ok],
    [math.cos(2*math.pi*r["ut"]/24.0) for r in rows_ok],
    [math.sin(2*math.pi*r["ut"]/24.0) for r in rows_ok],
    [r["wknd"] for r in rows_ok],
])
fit_logit(X_int, y_all, nms_int, "2012.56+ INTERACTION MODEL")

# Also check: does heaped x PM vary by altitude bin (low <35 km vs high >=35 km) or by local solar hour?
print("\n=== EXTRA DIAGNOSTIC: Heaped vs Non-heaped vel_frac by AM/PM and Altitude ===")
for alt_lbl, fn in [("alt < 35 km", lambda a: a < 35), ("alt >= 35 km", lambda a: a >= 35)]:
    for h_lbl, hval in [("non-heaped", 0), ("heaped", 1)]:
        am = [r["has_vel"] for r in post if fn(r["alt"]) and r["heaped"] == hval and r["pm"] == 0]
        pm = [r["has_vel"] for r in post if fn(r["alt"]) and r["heaped"] == hval and r["pm"] == 1]
        print(f"  {alt_lbl:12s} {h_lbl:10s}: AM={np.mean(am):.3f} (N={len(am):2d}) | PM={np.mean(pm):.3f} (N={len(pm):2d}) | diff={np.mean(pm)-np.mean(am):+.3f}")

# Check continuous local solar time harmonic cos(LT), sin(LT) in heaped vs non-heaped!
for lbl, sub in [("HEAPED LT harmonic", heaped_rows), ("NON-HEAPED LT harmonic", nonh_rows)]:
    rows_s = [r for r in sub if not np.isnan(r["ie"]) and r["ie"] > 0]
    ys = np.array([r["has_vel"] for r in rows_s], dtype=float)
    Xs = np.column_stack([
        np.ones(len(rows_s)),
        [r["alt"] for r in rows_s],
        [math.log10(r["ie"]) for r in rows_s],
        [math.cos(2*math.pi*r["lt"]/24.0) for r in rows_s],
        [math.sin(2*math.pi*r["lt"]/24.0) for r in rows_s],
    ])
    fit_logit(Xs, ys, ["const", "alt", "log10_ie", "cos_LT", "sin_LT"], lbl)

print("\n=== P2c: NEWLY ADDED 2025-2026 EVENTS OUT-OF-SAMPLE CHECK ===")
if new_rows:
    nh_new = [r for r in new_rows if not r["heaped"]]
    h_new = [r for r in new_rows if r["heaped"]]
    print(f"  New events: N={len(new_rows)} (dates {min(r['date'] for r in new_rows)} .. {max(r['date'] for r in new_rows)})")
    for lbl, sub in [("New non-heaped", nh_new), ("New heaped", h_new)]:
        am = [r["has_vel"] for r in sub if r["pm"] == 0]
        pm = [r["has_vel"] for r in sub if r["pm"] == 1]
        print(f"    {lbl:15s}: N={len(sub):2d} | AM vel={np.mean(am) if am else np.nan:.3f} (n={len(am)}) | PM vel={np.mean(pm) if pm else np.nan:.3f} (n={len(pm)})")
