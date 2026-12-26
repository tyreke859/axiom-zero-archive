import csv, glob, math, re
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

rng = np.random.default_rng(13309)

# -------------------------------------------------------------------------
# D1: Bach 370 Proper Segment-Split at Fermatas (NO bridged gaps!) vs Random Splits
# -------------------------------------------------------------------------
NOTE_BASE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def parse_kern_pitch(tok):
    if 'r' in tok or tok == '.' or '_' in tok or (']' in tok and '[' not in tok): return None
    m = re.search(r'([a-g]+|[A-G]+)', tok)
    if not m: return None
    letters = m.group(0); ch = letters[0]; n = len(letters)
    octave = (4 + (n - 1)) if ch.islower() else (3 - (n - 1))
    midi = 12 * (octave + 1) + NOTE_BASE[ch.lower()]
    for c in tok[m.end():]:
        if c == '#': midi += 1
        elif c == '-': midi -= 1
        else: break
    return midi

def chi2_from_gaps(gaps_list):
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    npos = nneg = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64); g = g[g > 0]
        if len(g) < 3: continue
        d = np.diff(g); npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    c2 = zm*zm + zp*zp + zt*zt
    si = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return n3, c2, zm, zp, zt, math.sqrt(c2 / n3) if n3 > 0 else 0.0, si

bach = []
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn")):
    with open(fp, errors="replace") as f:
        cols = None; steps = []; last_bass = None
        for line in f:
            line = line.strip()
            if not line or line.startswith('!'): continue
            parts = line.split('\t')
            if line.startswith('**'):
                cols = [i for i, p in enumerate(parts) if p == '**kern']; continue
            if cols is None or line.startswith('*') or line.startswith('='): continue
            hf = any(';' in parts[col] for col in cols if col < len(parts))
            vp = []
            for ci, col in enumerate(cols):
                if col < len(parts):
                    p = parse_kern_pitch(parts[col].split()[0])
                    if p is not None:
                        vp.append(p)
                        if ci == 0: last_bass = p
            if vp or hf: steps.append((vp, hf))
        if len(steps) >= 40 and last_bass is not None:
            bach.append((steps, last_bass % 12))

print("=== D1: Bach 370 Intra-Phrase Segment Split (NO bridged gaps!) vs Matched Random Splits ===")
for pc, name in [(0, "0:Tonic"), (4, "4:Maj3"), (7, "7:Dom")]:
    # Fermata-split (each phrase ends AT a fermata, including fermata; next phrase starts after)
    gl_f_inc, gl_f_exc = [], []
    for steps, tonic in bach:
        L = len(steps); lo, hi = int(0.15*L), int(0.85*L)
        seg_inc, seg_exc = [], []
        for t in range(lo, hi):
            pcs = {(p - tonic) % 12 for p in steps[t][0]}
            if steps[t][1]: # fermata step
                if pc in pcs: seg_inc.append(t)
                if len(seg_inc) >= 4: gl_f_inc.append(np.diff(seg_inc))
                if len(seg_exc) >= 4: gl_f_exc.append(np.diff(seg_exc))
                seg_inc, seg_exc = [], []
            else:
                if pc in pcs:
                    seg_inc.append(t); seg_exc.append(t)
        if len(seg_inc) >= 4: gl_f_inc.append(np.diff(seg_inc))
        if len(seg_exc) >= 4: gl_f_exc.append(np.diff(seg_exc))
    n3i, c2i, zmi, zpi, zti, a3i, sii = chi2_from_gaps(gl_f_inc)
    n3e, c2e, zme, zpe, zte, a3e, sie = chi2_from_gaps(gl_f_exc)
    # Random split matched to exact fermata count per piece (20 reps)
    rc2s, ra3s, rn3s = [], [], []
    for _ in range(20):
        gl_r = []
        for steps, tonic in bach:
            L = len(steps); lo, hi = int(0.15*L), int(0.85*L)
            nf = sum(1 for t in range(lo, hi) if steps[t][1])
            cuts = set(rng.choice(np.arange(lo, hi), size=min(nf, hi-lo), replace=False)) if nf > 0 else set()
            seg = []
            for t in range(lo, hi):
                pcs = {(p - tonic) % 12 for p in steps[t][0]}
                if t in cuts:
                    if pc in pcs: seg.append(t)
                    if len(seg) >= 4: gl_r.append(np.diff(seg))
                    seg = []
                else:
                    if pc in pcs: seg.append(t)
            if len(seg) >= 4: gl_r.append(np.diff(seg))
        rn3, rc2, _, _, _, ra3, _ = chi2_from_gaps(gl_r)
        rc2s.append(rc2); ra3s.append(ra3); rn3s.append(rn3)
    print(f"  {name:<8} | Fermata-split (incl): N3={n3i:4d} chi2={c2i:6.2f} (z={zmi:+.1f},{zpi:+.1f},{zti:+.1f}) A3={a3i:.4f} S={sii:+.4f}")
    print(f"           | Fermata-split (excl): N3={n3e:4d} chi2={c2e:6.2f} (z={zme:+.1f},{zpe:+.1f},{zte:+.1f}) A3={a3e:.4f} S={sie:+.4f}")
    print(f"           | Random-split (20rep): N3={int(np.mean(rn3s)):4d} chi2={np.mean(rc2s):6.2f} (sd={np.std(rc2s):4.2f}) A3={np.mean(ra3s):.4f}")

# -------------------------------------------------------------------------
# D2: IBTrACS Fine Wind-Threshold Sweep (25, 30, 34, 40, 45, 50, 64 kt)
# -------------------------------------------------------------------------
print("\n=== D2: IBTrACS USA_WIND Fine Threshold Sweep (M=150 jitter) ===")
t0 = datetime(1980, 1, 1, tzinfo=timezone.utc)
thr_list = [25, 30, 34, 40, 45, 50, 64]
first_by_thr = {th: {} for th in thr_list}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    reader = csv.DictReader(f); next(reader)
    for r in reader:
        if r.get("TRACK_TYPE", "").strip() != "main": continue
        sid = r["SID"].strip()
        try: uw = float(r.get("USA_WIND", "").strip())
        except: continue
        dt = datetime.strptime(r["ISO_TIME"].strip(), "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc)
        td = (dt - t0).total_seconds() / 86400.0
        for th in thr_list:
            if sid not in first_by_thr[th] and uw >= th:
                first_by_thr[th][sid] = td

for th in thr_list:
    ts = np.array(list(first_by_thr[th].values()))
    cnt = np.zeros(6); sincs = []
    for _ in range(150):
        tj = np.sort(ts + rng.uniform(-0.125, 0.125, size=len(ts)))
        g = np.diff(tj); g = g[g > 0]
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        cnt[0] += np.sum((s1 < s2) & (s2 < s3))
        cnt[1] += np.sum((s1 > s2) & (s2 > s3))
        cnt[2] += np.sum((s1 < s3) & (s3 < s2))
        cnt[3] += np.sum((s3 < s1) & (s1 < s2))
        cnt[4] += np.sum((s2 < s1) & (s1 < s3))
        cnt[5] += np.sum((s2 < s3) & (s3 < s1))
        d = np.diff(g); sincs.append((np.sum(d>0)-np.sum(d<0))/(np.sum(d>0)+np.sum(d<0)))
    cm = cnt / 150.0
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(cm[0], cm[1]), pz(cm[2], cm[3]), pz(cm[4], cm[5])
    c2 = zm*zm + zp*zp + zt*zt; n3 = np.sum(cm)
    print(f"  USA>={th:2d}kt | N={len(ts):4d} | chi2_mc={c2:6.2f} (z={zm:+.2f},{zp:+.2f},{zt:+.2f}) | A3={math.sqrt(c2/n3):.4f} | S_inc={np.mean(sincs):+.4f}")

# -------------------------------------------------------------------------
# D3: ComCat L=1 deg Deep Thinning (p = 1.0 down to 0.005) — Does A3(p) Turn Over?
# -------------------------------------------------------------------------
print("\n=== D3: ComCat L=1 deg Deep Thinning (p = 1.0 -> 0.005, 30 reps for small p) ===")
t0_c = datetime(2000, 1, 1, tzinfo=timezone.utc)
cells = defaultdict(list)
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv")):
    with open(fp) as f:
        for r in csv.DictReader(f):
            try:
                dt = datetime.fromisoformat(r["time"].replace("Z", "+00:00"))
                t = (dt - t0_c).total_seconds()/86400.0
                lat, lon = float(r["latitude"]), float(r["longitude"])
                cells[(math.floor(lat+90), math.floor(lon+180))].append(t)
            except: continue
cell_arrs = [np.sort(np.array(ts)) for ts in cells.values() if len(ts) >= 20]

for p in [1.0, 0.5, 0.25, 0.10, 0.05, 0.02, 0.01, 0.005]:
    nrep = 1 if p == 1.0 else (30 if p <= 0.05 else 10)
    # Pool motif counts across reps to avoid small-N upward bias on chi2/A3!
    cnt_tot = np.zeros(6); npos_tot = nneg_tot = 0; n3_list = []
    for _ in range(nrep):
        c_rep = np.zeros(6)
        for arr in cell_arrs:
            sub = arr if p == 1.0 else arr[rng.random(len(arr)) < p]
            if len(sub) < 5: continue
            g = np.diff(sub); g = g[g > 0]
            if len(g) < 3: continue
            d = np.diff(g); npos_tot += int(np.sum(d>0)); nneg_tot += int(np.sum(d<0))
            s1, s2, s3 = g[:-2], g[1:-1], g[2:]
            c_rep[0] += np.sum((s1 < s2) & (s2 < s3))
            c_rep[1] += np.sum((s1 > s2) & (s2 > s3))
            c_rep[2] += np.sum((s1 < s3) & (s3 < s2))
            c_rep[3] += np.sum((s3 < s1) & (s1 < s2))
            c_rep[4] += np.sum((s2 < s1) & (s1 < s3))
            c_rep[5] += np.sum((s2 < s3) & (s3 < s1))
        cnt_tot += c_rep; n3_list.append(np.sum(c_rep))
    cm = cnt_tot / nrep
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(cm[0], cm[1]), pz(cm[2], cm[3]), pz(cm[4], cm[5])
    c2_mc = zm*zm + zp*zp + zt*zt; n3_m = np.sum(cm)
    a3_mc = math.sqrt(c2_mc / n3_m) if n3_m > 0 else 0.0
    si = (npos_tot - nneg_tot) / (npos_tot + nneg_tot) if (npos_tot + nneg_tot) > 0 else 0.0
    print(f"  p={p:5.3f} | mean N3={n3_m:8.1f} | chi2_mc={c2_mc:7.2f} (z={zm:+.1f},{zp:+.1f},{zt:+.1f}) | A3_mc={a3_mc:.4f} | S_inc={si:+.4f}")
