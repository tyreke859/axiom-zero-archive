import csv, glob, math, re
from datetime import datetime, timezone
import numpy as np

def motif_stats(g):
    g = np.asarray(g, dtype=np.float64); g = g[g > 0]
    if len(g) < 4: return None
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    c123 = int(np.sum((s1 < s2) & (s2 < s3))); c321 = int(np.sum((s1 > s2) & (s2 > s3)))
    c132 = int(np.sum((s1 < s3) & (s3 < s2))); c231 = int(np.sum((s3 < s1) & (s1 < s2)))
    c213 = int(np.sum((s2 < s1) & (s1 < s3))); c312 = int(np.sum((s2 < s3) & (s3 < s1)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    d = np.diff(g); npos = int(np.sum(d > 0)); nneg = int(np.sum(d < 0))
    return zm*zm + zp*zp + zt*zt, zm, zp, zt, (npos - nneg)/max(1, npos + nneg)

rng = np.random.default_rng(13299)

# -------------------------------------------------------------------------
# VERIFY 1: IBTrACS USA>=34kt — Inter-basin vs Intra-basin triplets & Era split
# -------------------------------------------------------------------------
print("=== VERIFY 1: IBTrACS USA>=34kt Cross-Basin vs Intra-Basin Triplets & Era Split ===")
t0 = datetime(1980, 1, 1, tzinfo=timezone.utc)
storms = {}
with open("/workspace/axiom-zero/notes/cycle89/ib80.csv") as f:
    for i, row in enumerate(csv.DictReader(f)):
        if i == 0 and row["SID"].strip() == "": continue
        if row["TRACK_TYPE"].strip() != "main": continue
        iso = row["ISO_TIME"].strip()
        if len(iso) < 19 or iso[11:13] not in ("00","06","12","18"): continue
        try: season = int(float(row["SEASON"]))
        except Exception: continue
        if not (1980 <= season <= 2025): continue
        t_days = (datetime.strptime(iso[:19], "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc) - t0).total_seconds() / 86400.0
        sid = row["SID"].strip(); basin = row["BASIN"].strip()
        try: u_w = float(row["USA_WIND"])
        except Exception: u_w = math.nan
        if sid not in storms:
            storms[sid] = {"season": season, "basin": basin, "first_t": t_days, "usa34_t": math.nan}
        if t_days < storms[sid]["first_t"]: storms[sid]["first_t"] = t_days
        if not math.isnan(u_w) and u_w >= 34 and math.isnan(storms[sid]["usa34_t"]):
            storms[sid]["usa34_t"] = t_days

ev = [(s["usa34_t"], s["basin"], s["season"], s["usa34_t"] - s["first_t"]) for s in storms.values() if not math.isnan(s["usa34_t"])]
lags = np.array([e[3] for e in ev])
print(f"  Lag t(USA>=34kt) - t(first_fix): mean={np.mean(lags):.2f}d, med={np.median(lags):.2f}d, frac(==0)={np.mean(lags==0):.3f}")

# Decompose global triplets by number of distinct basins among the 4 events (1 basin vs >=2 basins)
same_cnt = np.zeros(6); cross_cnt = np.zeros(6)
for _ in range(100):
    jit = [(e[0] + float(rng.uniform(-0.125, 0.125)), e[1]) for e in ev]
    jit.sort(key=lambda x: x[0])
    ts = np.array([x[0] for x in jit]); bs = [x[1] for x in jit]
    g = np.diff(ts)
    for k in range(len(g) - 2):
        s1, s2, s3 = g[k], g[k+1], g[k+2]
        if s1 < s2 < s3: m = 0
        elif s1 > s2 > s3: m = 1
        elif s1 < s3 < s2: m = 2
        elif s3 < s1 < s2: m = 3
        elif s2 < s1 < s3: m = 4
        elif s2 < s3 < s1: m = 5
        else: continue
        nb = len({bs[k], bs[k+1], bs[k+2], bs[k+3]})
        if nb == 1: same_cnt[m] += 1
        else: cross_cnt[m] += 1
same_cnt /= 100.0; cross_cnt /= 100.0
def show_c(lbl, c):
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c[0], c[1]), pz(c[2], c[3]), pz(c[4], c[5])
    print(f"  {lbl:<24} N3={np.sum(c):6.1f} | chi2={zm*zm+zp*zp+zt*zt:5.2f} (zm={zm:+.2f}, zp={zp:+.2f}, zt={zt:+.2f})")
show_c("All-same-basin (nb=1)", same_cnt)
show_c("Cross-basin (nb>=2)", cross_cnt)

# Era split (3 x 15-year blocks)
for y1, y2 in [(1980, 1994), (1995, 2009), (2010, 2025), (1980, 2002), (2003, 2025)]:
    sub = np.array([e[0] for e in ev if y1 <= e[2] <= y2])
    c2s, zms, zps, zts = [], [], [], []
    for _ in range(100):
        st = motif_stats(np.diff(np.sort(sub + rng.uniform(-0.125, 0.125, size=len(sub)))))
        c2s.append(st[0]); zms.append(st[1]); zps.append(st[2]); zts.append(st[3])
    print(f"  Era {y1}-{y2} (N={len(sub):4d}) | chi2_avg={np.mean(c2s):5.2f} (zm={np.mean(zms):+.2f}, zp={np.mean(zps):+.2f}, zt={np.mean(zts):+.2f})")

# -------------------------------------------------------------------------
# VERIFY 2: Bach 370 Tonic/Dominant Arrow — Full vs Trimmed Interior (15%..85%)
# -------------------------------------------------------------------------
print("\n=== VERIFY 2: Bach 370 Tonic/Dominant Arrow — Full vs Interior (trim first/last 15%) ===")
NOTE_BASE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def parse_kern_pitch(tok):
    if 'r' in tok or tok.startswith('.') or tok.startswith('*') or tok.startswith('!') or tok.startswith('='): return None
    if ']' in tok or '_' in tok: return None
    m = re.search(r'([a-gA-G])\1*', tok)
    if not m: return None
    letters = m.group(0); ch = letters[0]; n = len(letters)
    octave = (4 + (n - 1)) if ch.islower() else (3 - (n - 1))
    midi = 12 * (octave + 1) + NOTE_BASE[ch.lower()]
    for c in tok[m.end():]:
        if c == '#': midi += 1
        elif c == '-': midi -= 1
        else: break
    return midi

pieces = []
for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn")):
    with open(fp, errors="replace") as f:
        cols = None; events = []; t_step = 0; last_bass = None
        for line in f:
            line = line.strip()
            if not line or line.startswith('!'): continue
            parts = line.split('\t')
            if line.startswith('**'):
                cols = [i for i, p in enumerate(parts) if p == '**kern']; continue
            if cols is None or line.startswith('*') or line.startswith('='): continue
            t_step += 1
            for ci, col in enumerate(cols):
                if col < len(parts):
                    p = parse_kern_pitch(parts[col].split()[0])
                    if p is not None:
                        events.append((t_step, p))
                        if ci == 0: last_bass = p
        if len(events) >= 60 and last_bass is not None:
            pieces.append((events, last_bass % 12))

for mode in ("full", "trim_start15", "trim_end15", "interior_15_85"):
    for pc, name in [(0, "0:Tonic"), (7, "7:Dom"), (11, "11:Lead")]:
        c2s, sis = [], []
        for _ in range(10):
            c123=c321=c132=c231=c213=c312=npos=nneg=0
            for events, tonic in pieces:
                keys = rng.random(len(events))
                order = sorted(range(len(events)), key=lambda i: (events[i][0], keys[i]))
                seq = np.array([(events[i][1] - tonic) % 12 for i in order], dtype=np.int8)
                L = len(seq); k15 = int(0.15 * L)
                if mode == "trim_start15": seq = seq[k15:]
                elif mode == "trim_end15": seq = seq[:-k15]
                elif mode == "interior_15_85": seq = seq[k15:-k15]
                pos = np.flatnonzero(seq == pc)
                if len(pos) < 5: continue
                g = np.diff(pos)
                d = np.diff(g); npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
                s1, s2, s3 = g[:-2], g[1:-1], g[2:]
                c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
                c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
                c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
            def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
            c2s.append(pz(c123,c321)**2 + pz(c132,c231)**2 + pz(c213,c312)**2)
            sis.append((npos - nneg) / max(1, npos + nneg))
        print(f"  Bach {mode:<15} {name:<8} | chi2_3={np.mean(c2s):6.2f} | S_inc={np.mean(sis):+.4f}")

# -------------------------------------------------------------------------
# VERIFY 3: Primes 11 mod 12 outlier check on independent window [3e7, 6e7]
# -------------------------------------------------------------------------
print("\n=== VERIFY 3: Primes mod 12 on Independent Disjoint Window [3e7, 6e7] ===")
N_LIM = 60_000_000
sv = np.ones(N_LIM + 1, dtype=bool); sv[:2] = False
for i in range(2, int(N_LIM**0.5) + 1):
    if sv[i]: sv[i*i::i] = False
primes = np.flatnonzero(sv)
p2 = primes[primes >= 30_000_000]
print(f"  Loaded {len(p2):,} primes in [3e7, 6e7]")
for a in [1, 5, 7, 11]:
    pos = np.flatnonzero((p2 % 12) == a)
    c2, zm, zp, zt, si = motif_stats(np.diff(pos))
    print(f"  a={a:2d} mod 12 | N={len(pos):6d} | chi2_3={c2:5.2f} (zm={zm:+.2f}, zp={zp:+.2f}, zt={zt:+.2f}) | S_inc={si:+.5f}")
