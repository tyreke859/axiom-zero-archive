import csv, glob, math, re
from collections import defaultdict, Counter
from datetime import datetime, timezone
import numpy as np

# =========================================================================
# LS-1 (Cycle 134): H45.19 — L-RES Quantitative p*(M) Scaling & Blind Thinning
#   LS-1a: ComCat L=1 deg M>=4.5, 5.0, 5.5, 6.0 thinning curve A3_mc(p)
#   LS-1b: Synthetic c* = p* mu_B universality (Exponential vs Omori bursts)
#   LS-1c: Blind thinning search in Sunspot births (T36) & Wuthering Heights (T13)
# =========================================================================

def motif_counts_s(g):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    if len(g) < 4: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3)))
    c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2)))
    c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3)))
    c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    d = np.diff(g)
    return np.array([c123, c321, c132, c231, c213, c312], dtype=np.float64), int(np.sum(d > 0)), int(np.sum(d < 0))

def stats_from_cm(cm, npos, nneg):
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(cm[0], cm[1]), pz(cm[2], cm[3]), pz(cm[4], cm[5])
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = float(np.sum(cm))
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    sinc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return n3, chi2, a3, sinc

rng = np.random.default_rng(13402)

# --- LS-1a: ComCat 2000-2025 L=1 deg across M_min = 4.5, 5.0, 5.5, 6.0 ---
print("=== LS-1a: ComCat 2000-2025 L=1 deg Quantitative p*(M) Scaling ===")
t0 = datetime(2000, 1, 1, tzinfo=timezone.utc)
cells_all = defaultdict(list) # (ilat, ilon) -> list of (t_sec, mag)
files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_20*.csv"))
for fp in files:
    with open(fp) as f:
        r = csv.DictReader(f)
        for row in r:
            try:
                mag = float(row["mag"])
                lat = float(row["latitude"]); lon = float(row["longitude"])
                ts = row["time"].replace("Z", "+00:00")
                dt = datetime.fromisoformat(ts)
                tsec = (dt - t0).total_seconds()
            except Exception:
                continue
            cells_all[(int(math.floor(lat)), int(math.floor(lon)))].append((tsec, mag))

for k in cells_all:
    cells_all[k].sort(key=lambda x: x[0])

p_grid = [1.0, 0.5, 0.25, 0.1, 0.05, 0.02, 0.01, 0.005]
for mmin in [4.5, 5.0, 5.5, 6.0]:
    # Extract per-cell sorted times for mag >= mmin
    sub_cells = []
    tot_ev = 0
    for arr in cells_all.values():
        ts = np.array([x[0] for x in arr if x[1] >= mmin], dtype=np.float64)
        if len(ts) >= 5:
            sub_cells.append(ts)
            tot_ev += len(ts)
    print(f"\n-- M >= {mmin:.1f} (N_ev in cells>=5: {tot_ev}, n_cells={len(sub_cells)}) --")
    best_p, best_a3 = None, -1.0
    for p in p_grid:
        reps = 1 if p == 1.0 else (15 if p >= 0.1 else (30 if p >= 0.02 else 50))
        cm_sum = np.zeros(6); npos_s = 0.0; nneg_s = 0.0
        for _ in range(reps):
            for ts in sub_cells:
                if p < 1.0:
                    s = ts[rng.random(len(ts)) < p]
                else:
                    s = ts
                if len(s) < 5: continue
                res = motif_counts_s(np.diff(s))
                if res is not None:
                    cm_sum += res[0]; npos_s += res[1]; nneg_s += res[2]
        n3, chi2, a3, sinc = stats_from_cm(cm_sum / reps, npos_s / reps, nneg_s / reps)
        if n3 >= 50 and a3 > best_a3:
            best_a3 = a3; best_p = p
        print(f"  p={p:5.3f} | n3={n3:8.1f} | chi2_mc={chi2:7.2f} | A3_mc={a3:.4f} | S_inc={sinc:+.4f}")
    print(f"  => Peak p* = {best_p} (A3_mc={best_a3:.4f}), p* * N = {best_p * tot_ev if best_p else 0:.1f}")

# --- LS-1b: Synthetic c* = p* mu_B Universality (Exponential vs Omori bursts) ---
print("\n=== LS-1b: Synthetic c* = p* mu_B (Exponential vs Omori Power-Law Bursts) ===")
def sim_bursts(kind, mu_B, n_bursts=1200, T_per=100.0, rng=None):
    # Generate n_bursts bursts separated by T_per (periodic or Poisson mainshocks)
    t_main = np.cumsum(rng.exponential(T_per, size=n_bursts))
    events = []
    for tm in t_main:
        k = rng.poisson(mu_B)
        if k == 0: continue
        if kind == "exp":
            # Fast rise (0), exponential decay tau=5.0
            dt = rng.exponential(5.0, size=k)
        elif kind == "omori":
            # Omori-Utsu: pdf ~ (t + c)^(-p_om), p_om=1.15, c=0.05, truncated at 500
            # Inverse CDF for (t+c)^(-1.15) on [0, 500]
            c0, pom, tmax = 0.05, 1.15, 500.0
            u = rng.random(k)
            a = c0**(1 - pom)
            b = (tmax + c0)**(1 - pom)
            dt = (a + u * (b - a))**(1.0 / (1.0 - pom)) - c0
        events.append(tm + dt)
    if not events: return np.array([])
    return np.sort(np.concatenate(events))

for kind in ["exp", "omori"]:
    print(f"-- Synthetic {kind} bursts (T_per=100, n_bursts=1200) --")
    best_mu, best_a3 = None, -1.0
    for mu_B in [0.5, 1.0, 2.0, 3.0, 4.0, 6.0, 10.0, 20.0, 40.0]:
        cm_sum = np.zeros(6); npos_s = 0.0; nneg_s = 0.0
        reps = 10
        for _ in range(reps):
            ev = sim_bursts(kind, mu_B, n_bursts=1200, T_per=100.0, rng=rng)
            res = motif_counts_s(np.diff(ev))
            if res is not None:
                cm_sum += res[0]; npos_s += res[1]; nneg_s += res[2]
        n3, chi2, a3, sinc = stats_from_cm(cm_sum / reps, npos_s / reps, nneg_s / reps)
        if a3 > best_a3:
            best_a3 = a3; best_mu = mu_B
        print(f"  mu_B={mu_B:5.1f} | n3={n3:7.1f} | chi2_mc={chi2:6.2f} | A3_mc={a3:.4f} | S_inc={sinc:+.4f}")
    print(f"  => Peak c* = mu_B* = {best_mu} (A3_mc={best_a3:.4f})")

# --- LS-1c: Blind Thinning Search in Sunspot Group Births (T36) & Literature Words (T13) ---
print("\n=== LS-1c: Blind Thinning Search in Sunspots (T36) & Wuthering Heights (T13) ===")
# 1. Sunspot group births (notes/cycle97/groups.npz)
npz = np.load("/workspace/axiom-zero/notes/cycle97/groups.npz", allow_pickle=True)
print("groups.npz keys:", list(npz.keys()))
# Find birth dates (first appearance of each group)
for k in npz.keys():
    arr = npz[k]
    print(f"  {k}: shape={arr.shape}, dtype={arr.dtype}")

# Group by gid if present, else use first time
if "jd" in npz and "gid" in npz:
    jds = npz["jd"]; gids = npz["gid"]
    first_jd = {}
    for j, g in zip(jds, gids):
        if g not in first_jd or j < first_jd[g]:
            first_jd[g] = float(j)
    sun_births = np.sort(np.array(list(first_jd.values()), dtype=np.float64))
elif "t" in npz:
    sun_births = np.sort(np.asarray(npz["t"], dtype=np.float64))
else:
    sun_births = None

if sun_births is not None:
    print(f"-- Sunspot group births (N={len(sun_births)}, jitter +/-0.5d) --")
    for p in [1.0, 0.5, 0.25, 0.1, 0.05, 0.02]:
        reps = 40
        cm_sum = np.zeros(6); npos_s = 0.0; nneg_s = 0.0
        for _ in range(reps):
            sub = sun_births[rng.random(len(sun_births)) < p] if p < 1.0 else sun_births
            tj = np.sort(sub + rng.uniform(-0.5, 0.5, size=len(sub)))
            res = motif_counts_s(np.diff(tj))
            if res is not None:
                cm_sum += res[0]; npos_s += res[1]; nneg_s += res[2]
        n3, chi2, a3, sinc = stats_from_cm(cm_sum / reps, npos_s / reps, nneg_s / reps)
        print(f"  p={p:4.2f} | n3={n3:7.1f} | chi2_mc={chi2:6.2f} | A3_mc={a3:.4f} | S_inc={sinc:+.4f}")

# 2. Literature word occurrences (Wuthering Heights, pg768.txt)
with open("/workspace/axiom-zero/notes/cycle119/pg768.txt", errors="ignore") as f:
    txt = f.read().lower()
words = re.findall(r"[a-z]+", txt)
wc = Counter(words)
# Pick top 15 bursty content words (len>=5, count>=100)
content_words = [w for w, c in wc.most_common(300) if len(w) >= 5 and c >= 100 and w not in ("there","their","which","would","could","should","about","after","before","never","other","where","while","again","through","being","under","between","without","against")][:15]
pos_map = defaultdict(list)
for i, w in enumerate(words):
    if w in content_words:
        pos_map[w].append(i)
print(f"-- Wuthering Heights top 15 content words pooled (words: {', '.join(content_words[:8])}...) --")
for p in [1.0, 0.5, 0.25, 0.1]:
    reps = 1 if p == 1.0 else 40
    cm_sum = np.zeros(6); npos_s = 0.0; nneg_s = 0.0
    for _ in range(reps):
        for w in content_words:
            arr = np.array(pos_map[w], dtype=np.float64)
            sub = arr[rng.random(len(arr)) < p] if p < 1.0 else arr
            if len(sub) < 5: continue
            res = motif_counts_s(np.diff(sub))
            if res is not None:
                cm_sum += res[0]; npos_s += res[1]; nneg_s += res[2]
    n3, chi2, a3, sinc = stats_from_cm(cm_sum / reps, npos_s / reps, nneg_s / reps)
    print(f"  p={p:4.2f} | n3={n3:7.1f} | chi2_mc={chi2:6.2f} | A3_mc={a3:.4f} | S_inc={sinc:+.4f}")
