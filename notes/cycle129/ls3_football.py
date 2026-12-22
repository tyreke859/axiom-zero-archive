import os, glob, csv
import numpy as np
from scipy import stats

data_dir = "/workspace/axiom-zero/notes/cycle79/data"
files = sorted(glob.glob(os.path.join(data_dir, "*.csv")))
print(f"Found {len(files)} league-season CSVs in cycle79/data")

# Load matches with Date, HomeTeam, AwayTeam, FTHG, FTAG, HTHG, HTAG, B365H, B365D, B365A
# Era classification matching E117/E118:
#   pre: season < 1920 OR (season == 1920 and date < 2020-05-01)
#   ghost: (season == 1920 and date >= 2020-05-01) OR (season == 2021)
#   post: season >= 2122
def parse_date(s):
    parts = s.strip().split("/")
    if len(parts) != 3: return None
    d, m, y = int(parts[0]), int(parts[1]), int(parts[2])
    if y < 100: y += 2000
    return (y, m, d)

matches = []
for fp in files:
    base = os.path.basename(fp).replace(".csv", "")
    lg, seas = base.split("_")
    with open(fp, encoding="utf-8-sig", errors="replace") as f:
        rdr = csv.DictReader(f)
        for row in rdr:
            try:
                dt = parse_date(row.get("Date", ""))
                if not dt: continue
                ht = row.get("HomeTeam", "").strip()
                at = row.get("AwayTeam", "").strip()
                if not ht or not at: continue
                fthg, ftag = int(float(row["FTHG"])), int(float(row["FTAG"]))
                hthg, htag = int(float(row["HTHG"])), int(float(row["HTAG"]))
                b365h = float(row["B365H"])
                b365d = float(row["B365D"])
                b365a = float(row["B365A"])
                if b365h <= 1 or b365d <= 1 or b365a <= 1: continue
            except Exception:
                continue
            # Implied home win prob (normalized overround)
            inv = 1/b365h + 1/b365d + 1/b365a
            pH = (1/b365h) / inv
            pA = (1/b365a) / inv
            if seas in ("1516", "1617", "1718", "1819"):
                era = "crowd"
            elif seas == "1920":
                era = "ghost" if dt >= (2020, 5, 1) else "crowd"
            elif seas == "2021":
                era = "ghost"
            else:
                era = "crowd"
            matches.append({
                "lg": lg, "seas": seas, "dt": dt, "era": era,
                "ht": ht, "at": at,
                "fthg": fthg, "ftag": ftag, "hthg": hthg, "htag": htag,
                "d_ht": hthg - htag,
                "d_2h": (fthg - hthg) - (ftag - htag),
                "d_ft": fthg - ftag,
                "strength": pH - pA,  # pre-match team strength diff
            })

print(f"Loaded {len(matches):,} complete matches (crowd={sum(m['era']=='crowd' for m in matches):,}, ghost={sum(m['era']=='ghost' for m in matches):,})")

# === P-LS3a: Halftime Comeback Boost (2nd-half GD conditioned on HT state & pre-match strength) ===
# Regress d_2h = b0 + b1*strength + b2*is_crowd + b3*trail + b4*(is_crowd * trail)
print("\n=== P-LS3a: 2nd-Half Home Goal Difference by Halftime State (Crowd vs Ghost) ===")
for label, cond in [
    ("Home Trailing (d_HT <= -1)", lambda m: m["d_ht"] <= -1),
    ("Tied at HT    (d_HT == 0)",  lambda m: m["d_ht"] == 0),
    ("Home Leading  (d_HT >= +1)", lambda m: m["d_ht"] >= 1),
    ("Home Down 1   (d_HT == -1)", lambda m: m["d_ht"] == -1),
    ("Home Up 1     (d_HT == +1)", lambda m: m["d_ht"] == 1),
]:
    c = [m for m in matches if cond(m) and m["era"] == "crowd"]
    g = [m for m in matches if cond(m) and m["era"] == "ghost"]
    # Also compute strength-adjusted residual d_2h - beta*strength (fit beta on all matches)
    yc = np.array([m["d_2h"] for m in c], dtype=float)
    yg = np.array([m["d_2h"] for m in g], dtype=float)
    sc = np.array([m["strength"] for m in c], dtype=float)
    sg = np.array([m["strength"] for m in g], dtype=float)
    t_stat, p_val = stats.ttest_ind(yc, yg, equal_var=False)
    print(f"  {label:<28}: crowd={yc.mean():+.4f} (n={len(yc):>5}, str={sc.mean():+.3f}) | ghost={yg.mean():+.4f} (n={len(yg):>4}, str={sg.mean():+.3f}) | diff={yc.mean()-yg.mean():+.4f} (p={p_val:.4f})")

# OLS with interaction: d_2h ~ 1 + strength + d_ht + crowd + trail + crowd*trail
y = np.array([m["d_2h"] for m in matches], dtype=float)
st = np.array([m["strength"] for m in matches], dtype=float)
dht = np.array([m["d_ht"] for m in matches], dtype=float)
cr = np.array([1.0 if m["era"] == "crowd" else 0.0 for m in matches], dtype=float)
tr = np.array([1.0 if m["d_ht"] <= -1 else 0.0 for m in matches], dtype=float)
X = np.column_stack([np.ones(len(y)), st, dht, cr, tr, cr * tr])
beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
resid = y - X @ beta
# HC1 robust standard errors
XtX_inv = np.linalg.inv(X.T @ X)
meat = (X * (resid[:, None]**2)).T @ X
cov = (len(y) / (len(y) - X.shape[1])) * (XtX_inv @ meat @ XtX_inv)
se = np.sqrt(np.diag(cov))
names_b = ["const", "strength", "d_ht", "crowd", "trail(d_HT<=-1)", "crowd*trail"]
print("\nOLS (HC1 robust SE) for d_2h:")
for nm, b, s in zip(names_b, beta, se):
    t = b / s
    p = 2 * (1 - stats.norm.cdf(abs(t)))
    print(f"  {nm:<18}: beta={b:+.5f} +/- {s:.5f}  (t={t:+.2f}, p={p:.4g})")

# Also check continuous interaction crowd * d_ht
X2 = np.column_stack([np.ones(len(y)), st, dht, cr, cr * dht])
b2, _, _, _ = np.linalg.lstsq(X2, y, rcond=None)
r2 = y - X2 @ b2
XtX_inv2 = np.linalg.inv(X2.T @ X2)
cov2 = (len(y) / (len(y) - X2.shape[1])) * (XtX_inv2 @ ((X2 * (r2[:, None]**2)).T @ X2) @ XtX_inv2)
se2 = np.sqrt(np.diag(cov2))
t_int = b2[4] / se2[4]
p_int = 2 * (1 - stats.norm.cdf(abs(t_int)))
print(f"  Continuous interaction crowd*d_ht: beta={b2[4]:+.5f} +/- {se2[4]:.5f} (t={t_int:+.2f}, p={p_int:.4g})")

# === P-LS3b: Within-Season Team Momentum (Lag-1 Residual Goal Difference) ===
# Fit expected full-time GD from pre-match strength + era
X_ft = np.column_stack([np.ones(len(y)), st, cr, st * cr])
y_ft = np.array([m["d_ft"] for m in matches], dtype=float)
b_ft, _, _, _ = np.linalg.lstsq(X_ft, y_ft, rcond=None)
pred_ft = X_ft @ b_ft
for i, m in enumerate(matches):
    m["res_h"] = m["d_ft"] - pred_ft[i]  # home team residual GD
    m["res_a"] = -(m["d_ft"] - pred_ft[i])  # away team residual GD

# Build team-season chronological sequences (all matches AND home-only matches)
from collections import defaultdict
team_all = defaultdict(list)
team_home = defaultdict(list)
for m in sorted(matches, key=lambda x: x["dt"]):
    team_all[(m["lg"], m["seas"], m["ht"])].append((m["era"], m["res_h"], True))
    team_all[(m["lg"], m["seas"], m["at"])].append((m["era"], m["res_a"], False))
    team_home[(m["lg"], m["seas"], m["ht"])].append((m["era"], m["res_h"]))

print("\n=== P-LS3b: Lag-1 Team Residual Goal-Difference Autocorrelation (Crowd vs Ghost) ===")
for mode, d in [("All matches (team-season)", team_all), ("Home-to-home matches", team_home)]:
    for era in ["crowd", "ghost"]:
        x1, x2 = [], []
        for k, seq in d.items():
            for a, b in zip(seq[:-1], seq[1:]):
                if a[0] == era and b[0] == era:
                    x1.append(a[1])
                    x2.append(b[1])
        x1, x2 = np.array(x1), np.array(x2)
        r, p = stats.pearsonr(x1, x2)
        print(f"  {mode:<26} [{era:>5}]: n={len(x1):>6,}, r={r:+.5f}, p={p:.4g}")
