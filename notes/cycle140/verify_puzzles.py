#!/usr/bin/env python3
import json, math, re
import numpy as np
from html.parser import HTMLParser

def z_pair(a, b):
    return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0

def rankdata_avg(x):
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    order = np.argsort(x, kind="mergesort")
    ranks = np.empty(n, dtype=np.float64)
    i = 0
    while i < n:
        j = i
        while j + 1 < n and x[order[j + 1]] == x[order[i]]: j += 1
        ranks[order[i:j + 1]] = 0.5 * (i + j) + 1.0
        i = j + 1
    return ranks

def sr(x, y):
    rx, ry = rankdata_avg(x), rankdata_avg(y)
    rx -= rx.mean(); ry -= ry.mean()
    d = math.sqrt(float(np.dot(rx, rx) * np.dot(ry, ry)))
    return float(np.dot(rx, ry) / d) if d > 0 else 0.0

# 1. Inspect Castle Geyser Paradox & Old Faithful exact/daytime controls
print("=== CHECK 1: CASTLE GEYSER PARADOX ===")
with open("/workspace/axiom-zero/notes/cycle140/data/gt_5_Castle.json") as f:
    castle_raw = json.load(f)

# Dedup like f1
def dedup(entries):
    by_pid = {}
    for e in entries:
        if str(e.get("q", "0")) == "1": continue
        pid = e.get("primaryID") or e.get("eruptionID")
        try: t = int(e["time"])
        except: continue
        ds = e.get("durationSec")
        dur = float(ds) if (ds is not None and str(ds).strip() != "" and float(ds) > 0) else None
        maj = str(e.get("maj", "0")) == "1"
        mn = str(e.get("min", "0")) == "1"
        exact = str(e.get("exact", "0")) == "1"
        rec = by_pid.get(pid)
        if rec is None:
            by_pid[pid] = {"t": t, "durs": [dur] if dur else [], "maj": maj, "min": mn, "exact": exact}
        else:
            if dur: rec["durs"].append(dur)
            rec["maj"] |= maj; rec["min"] |= mn; rec["exact"] |= exact
    out = sorted([(r["t"], float(np.median(r["durs"])) if r["durs"] else None, r["maj"], r["min"], r["exact"]) for r in by_pid.values()])
    merged = []
    for item in out:
        if merged and (item[0] - merged[-1][0]) < 300:
            if merged[-1][1] is None and item[1] is not None: merged[-1] = item
        else: merged.append(item)
    return merged

ce = dedup(castle_raw)
ts = np.array([x[0] for x in ce]) / 60.0
durs = np.array([x[1] if x[1] is not None else np.nan for x in ce])
gaps = np.diff(ts)
med_g = float(np.median(gaps[gaps > 10]))
# Inspect quantiles of Castle gaps and Castle (dur, db, da)
print(f"Castle N={len(ce)}, med_gap={med_g:.1f} min, gap quantiles [10,25,50,75,90]:", np.round(np.quantile(gaps[gaps>10], [0.1,0.25,0.5,0.75,0.9]), 1))
# Check if Castle gap distribution is drifting over 2016-2025!
for yr_idx, (a, b) in enumerate([(0, len(gaps)//2), (len(gaps)//2, len(gaps))]):
    sub = gaps[a:b]
    sub = sub[(sub >= 214) & (sub <= 1537)]
    print(f"  Half {yr_idx+1}: n={len(sub)}, median_gap={np.median(sub):.1f} min, mean={np.mean(sub):.1f} min")

triples = []
for i in range(1, len(ce) - 1):
    if not np.isnan(durs[i]):
        db = ts[i] - ts[i-1]; da = ts[i+1] - ts[i]
        if 214 <= db <= 1537 and 214 <= da <= 1537:
            triples.append((durs[i], db, da, ce[i][2], ce[i][3]))
arr = np.array([(x[0], x[1], x[2]) for x in triples])
q50 = np.median(arr[:, 0])
hi = arr[arr[:, 0] >= q50]
lo = arr[arr[:, 0] < q50]
print(f"Castle triples n={len(arr)}, median dur={q50:.0f}s ({q50/60:.1f}m):")
print(f"  dur >= med (n={len(hi)}): med_db={np.median(hi[:,1]):.1f}m, med_da={np.median(hi[:,2]):.1f}m, mean(da-db)={np.mean(hi[:,2]-hi[:,1]):+.1f}m, da<db={int(np.sum(hi[:,2]<hi[:,1]))}, da>db={int(np.sum(hi[:,2]>hi[:,1]))}")
print(f"  dur <  med (n={len(lo)}): med_db={np.median(lo[:,1]):.1f}m, med_da={np.median(lo[:,2]):.1f}m, mean(da-db)={np.mean(lo[:,2]-lo[:,1]):+.1f}m, da<db={int(np.sum(lo[:,2]<lo[:,1]))}, da>db={int(np.sum(lo[:,2]>lo[:,1]))}")
# Check ALL consecutive Castle triples (even without duration) for mean(da - db)!!
g_ok_a = gaps[1:]; g_ok_b = gaps[:-1]
m_ok = (g_ok_a >= 214) & (g_ok_a <= 1537) & (g_ok_b >= 214) & (g_ok_b <= 1537)
print(f"  ALL Castle consecutive pairs (n={int(np.sum(m_ok))}): da<db={int(np.sum(g_ok_a[m_ok] < g_ok_b[m_ok]))}, da>db={int(np.sum(g_ok_a[m_ok] > g_ok_b[m_ok]))}, z={z_pair(int(np.sum(g_ok_a[m_ok]<g_ok_b[m_ok])), int(np.sum(g_ok_a[m_ok]>g_ok_b[m_ok]))):+.2f}")
# Check what Castle's minor-vs-major cycle looks like: print 15 consecutive gaps from middle of dataset!
mid = len(gaps) // 2
print("  Sample 20 consecutive Castle gaps (min):", [round(float(x), 0) for x in gaps[mid:mid+20]])

# 2. Old Faithful exact==1 control
print("\n=== CHECK 2: OLD FAITHFUL EXACT==1 CONTROL ===")
with open("/workspace/axiom-zero/notes/cycle140/data/gt_2_Old_Faithful.json") as f:
    of_raw = json.load(f)
ofe = dedup(of_raw)
ots = np.array([x[0] for x in ofe]) / 60.0
odurs = np.array([x[1] if x[1] is not None else np.nan for x in ofe])
oex = np.array([x[4] for x in ofe])
ex_tr = []
for i in range(1, len(ofe) - 1):
    if not np.isnan(odurs[i]) and oex[i] and oex[i-1] and oex[i+1]:
        db = ots[i] - ots[i-1]; da = ots[i+1] - ots[i]
        if 24 <= db <= 175 and 24 <= da <= 175:
            ex_tr.append((odurs[i], db, da))
ex_arr = np.array(ex_tr)
q80 = np.quantile(ex_arr[:,0], 0.80); q50 = np.median(ex_arr[:,0])
m80 = ex_arr[:,0] >= q80; m50 = ex_arr[:,0] >= q50
na80, nb80 = int(np.sum(ex_arr[m80,2] < ex_arr[m80,1])), int(np.sum(ex_arr[m80,2] > ex_arr[m80,1]))
na50, nb50 = int(np.sum(ex_arr[m50,2] < ex_arr[m50,1])), int(np.sum(ex_arr[m50,2] > ex_arr[m50,1]))
print(f"Old Faithful exact-triple control: n={len(ex_arr)}, M1_q80={z_pair(na80,nb80):+.2f} ({na80}/{nb80}), M1_q50={z_pair(na50,nb50):+.2f} ({na50}/{nb50}), rho_aft={sr(ex_arr[:,0],ex_arr[:,2]):+.3f}, rho_bef={sr(ex_arr[:,0],ex_arr[:,1]):+.3f}")

# 3. Pulsar Narrow-CV excluding J0537-6910
print("\n=== CHECK 3: PULSAR NARROW-CV EXCLUDING J0537-6910 ===")
class TP(HTMLParser):
    def __init__(self): super().__init__(); self.rows=[]; self.r=None; self.c=None
    def handle_starttag(self, t, a):
        t=t.lower()
        if t=="tr":
            if self.r is not None: self.rows.append(self.r)
            self.r=[]
        elif t in ("td","th") and self.r is not None: self.c=[]
    def handle_endtag(self, t):
        t=t.lower()
        if t in ("td","th") and self.c is not None: self.r.append(" ".join("".join(self.c).split())); self.c=None
        elif t=="tr" and self.r is not None: self.rows.append(self.r); self.r=None
    def handle_data(self, d):
        if self.c is not None: self.c.append(d)
with open("/workspace/axiom-zero/notes/cycle139/glitches_jb.html", errors="ignore") as f:
    tp = TP(); tp.feed(f.read())
gl = {}
for row in tp.rows:
    if len(row) >= 7 and re.match(r"^\d+$", row[0]):
        j = row[2] or row[1]
        try: mjd, dff = float(row[4]), float(row[6])
        except: continue
        if 35000 <= mjd <= 70000 and dff > 0: gl.setdefault(j, []).append((mjd, dff))
for k in gl: gl[k].sort()
na80=nb80=na50=nb50=0; s_a=[]; db_a=[]; da_a=[]; np_c=0
for j, ev in gl.items():
    if len(ev) < 5 or j == "0537-6910": continue
    ts = np.array([x[0] for x in ev]); vs = np.array([x[1] for x in ev])
    if float(np.std(vs)/np.mean(vs)) >= 0.7: continue
    np_c += 1
    g = np.diff(ts); sm, db, da = vs[1:-1], g[:-1], g[1:]
    q80, q50 = np.quantile(vs, 0.80), np.median(vs)
    m80 = sm >= q80; na80 += int(np.sum(da[m80]<db[m80])); nb80 += int(np.sum(da[m80]>db[m80]))
    m50 = sm >= q50; na50 += int(np.sum(da[m50]<db[m50])); nb50 += int(np.sum(da[m50]>db[m50]))
    s_a.extend(sm/np.median(vs)); db_a.extend(db/np.median(g)); da_a.extend(da/np.median(g))
s_a, db_a, da_a = np.array(s_a), np.array(db_a), np.array(da_a)
rr = sr(s_a, np.log(da_a/db_a))
zr = rr * math.sqrt(len(s_a)-2) / math.sqrt(max(1e-12, 1-rr*rr))
print(f"Narrow CV (<0.7) EXCL J0537: {np_c} psrs, n={len(s_a)}, M1_q80={z_pair(na80,nb80):+.2f} ({na80}/{nb80}), M1_q50={z_pair(na50,nb50):+.2f} ({na50}/{nb50}), rho_aft={sr(s_a,da_a):+.3f}, rho_bef={sr(s_a,db_a):+.3f}, z_rat={zr:+.2f}")

# 4. Pooled 6-station GHCN M1 and M2_1d
print("\n=== CHECK 4: POOLED 6-STATION GHCN M1 ===")
warm_na = 67+79+94+181+74+64; warm_nb = 86+99+110+213+130+104
cold_na = 92+111+102+228+112+119; cold_nb = 74+72+79+182+70+95
dec_w_na = 40+47+41+83+39+58; dec_w_nb = 36+46+39+89+34+45
dec_c_na = 41+45+52+89+46+44; dec_c_nb = 44+57+54+114+43+50
print(f"Pooled GHCN [WARM+] raw M1 = {z_pair(warm_na, warm_nb):+.2f} ({warm_na}/{warm_nb}) | dec(14d) M1 = {z_pair(dec_w_na, dec_w_nb):+.2f} ({dec_w_na}/{dec_w_nb})")
print(f"Pooled GHCN [COLD-] raw M1 = {z_pair(cold_na, cold_nb):+.2f} ({cold_na}/{cold_nb}) | dec(14d) M1 = {z_pair(dec_c_na, dec_c_nb):+.2f} ({dec_c_na}/{dec_c_nb})")
