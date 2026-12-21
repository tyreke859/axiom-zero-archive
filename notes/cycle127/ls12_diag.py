#!/usr/bin/env python3
"""Quick follow-up diagnostics for LS-1 (key-transposed Bach scale degrees) and LS-2 (Kepler outer giants)."""
import csv, glob, math, re
from collections import Counter, defaultdict
import numpy as np
from scipy import stats

# --- LS-1 Key-transposed pitch-class (scale degree mod 12 relative to piece tonic) ---
BASE_SEMI = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
def kern_to_midi(tok):
    if 'r' in tok or tok.startswith('.') or tok.startswith('*') or tok.startswith('!') or tok.startswith('='): return None
    if '_' in tok or ']' in tok: return None
    tok = tok.split()[0]
    m = re.search(r'([a-gA-G]+)', tok)
    if not m: return None
    letters = m.group(1); ch = letters[0]
    if ch.lower() not in BASE_SEMI or len(set(letters)) != 1: return None
    n = len(letters)
    octv = 4 + (n - 1) if ch.islower() else 3 - (n - 1)
    semi = BASE_SEMI[ch.lower()]
    for c in tok[m.end():]:
        if c == '#': semi += 1
        elif c == '-': semi -= 1
        elif c == 'n': pass
        else: break
    return 12 * (octv + 1) + semi

def key_tonic_pc(tok):
    # e.g. *G: -> 7, *f#: -> 6, *B-: -> 10
    m = re.match(r'^\*([A-Ga-g])([#-]*):$', tok)
    if not m: return None, None
    ch, acc = m.group(1), m.group(2)
    pc = BASE_SEMI[ch.lower()]
    for c in acc:
        if c == '#': pc = (pc + 1) % 12
        elif c == '-': pc = (pc - 1) % 12
    return pc, ("major" if ch.isupper() else "minor")

voices_sd = {v: [] for v in ["soprano", "alto", "tenor", "bass"]}
for fn in sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn")):
    with open(fn, encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    vmap = {}; tracks = {}; tonic = None
    for line in lines:
        line = line.rstrip("\n")
        if not line or line.startswith("!"): continue
        cols = line.split("\t")
        if line.startswith("**"):
            kcols = [i for i, c in enumerate(cols) if c == "**kern"]
            for k, ci in enumerate(kcols[:4]):
                nm = ["bass", "tenor", "alto", "soprano"][k]
                vmap[ci] = nm; tracks[nm] = []
            continue
        if line.startswith("*"):
            for ci, c in enumerate(cols):
                if ci in vmap and tonic is None:
                    tpc, _ = key_tonic_pc(c)
                    if tpc is not None: tonic = tpc
            continue
        if line.startswith("="): continue
        for ci, nm in vmap.items():
            if ci < len(cols):
                md = kern_to_midi(cols[ci])
                if md is not None: tracks[nm].append(md)
    if tonic is not None and all(len(tracks.get(v, [])) >= 15 for v in voices_sd):
        for v in voices_sd:
            voices_sd[v].append([(m - tonic) % 12 for m in tracks[v]])

print("=== LS-1 KEY-TRANSPOSED SCALE-DEGREE (mod 12 relative to tonic) ===")
for v in ["soprano", "alto", "tenor", "bass"]:
    seqs = voices_sd[v]
    cnt = Counter(x for s in seqs for x in s)
    rk = {x: i+1 for i, (x, _) in enumerate(sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])))}
    pos = neg = 0; tr_s = 0.0; tr_sq = 0.0; tr_n = 0; T = np.zeros((3,3), dtype=np.int64)
    for s in seqs:
        sc = [s[0]] + [s[i] for i in range(1, len(s)) if s[i] != s[i-1]]
        r = np.array([rk[x] for x in sc], dtype=np.int64)
        lr = np.log(r.astype(np.float64)); dx = np.diff(lr)
        pos += int((dx > 0).sum()); neg += int((dx < 0).sum())
        tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
        tr_s += float(tr.sum()); tr_sq += float((tr**2).sum()); tr_n += len(tr)
        tier = np.where(r <= 2, 0, np.where(r <= 6, 1, 2))
        np.add.at(T, (tier[:-1], tier[1:]), 1)
    nz = pos + neg; S = (pos - neg) / (2.0 * nz); zS = S / (0.5 / math.sqrt(nz))
    tau = tr_s / tr_n; zT = tau / math.sqrt(max(1e-18, tr_sq/tr_n - tau**2)/tr_n)
    J10 = int(T[1,0] - T[0,1]); zJ = J10 / math.sqrt(max(1, int(T[1,0] + T[0,1])))
    print(f"  {v:8s} SD(12): S={S:+.5f} (z={zS:+.2f}), tau={tau:+.5f} (z={zT:+.2f}), J10={J10:+d} (zJ={zJ:+.2f})")

# --- LS-2 Kepler outer pairs breakdown: R1,R2 <= 4 vs Giant-containing (R1>4 or R2>4) ---
systems = defaultdict(list)
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    for r in csv.DictReader(row for row in f if not row.startswith("#")):
        if r["koi_disposition"] == "FALSE POSITIVE": continue
        try:
            p, rad, snr = float(r["koi_period"]), float(r["koi_prad"]), float(r["koi_model_snr"])
        except: continue
        if p > 0 and rad > 0 and snr > 0:
            systems[r["kepid"]].append((p, rad, snr))
pairs = []
for k, pls in systems.items():
    if len(pls) < 2: continue
    pls.sort()
    for i in range(len(pls) - 1):
        p1, r1, s1 = pls[i]; p2, r2, s2 = pls[i+1]
        s1_at2 = s1 * ((p1/p2)**(1/3))
        pairs.append((p1, p2, r1, r2, s1_at2, s2))

print("\n=== LS-2 KEPLER OUTER PAIRS (P1 > 20 d, SNR1@P2 >= 15 & SNR2 >= 15) BREAKDOWN ===")
outer_safe = [x for x in pairs if x[0] > 20 and x[4] >= 15 and x[5] >= 15]
for lbl, sub in [
    ("Both <= 4 Re (sub-Neptunes/SE)", [x for x in outer_safe if x[2] <= 4 and x[3] <= 4]),
    ("At least one > 4 Re (giants)", [x for x in outer_safe if x[2] > 4 or x[3] > 4]),
    ("Inner <= 4 Re, Outer > 4 Re", [x for x in outer_safe if x[2] <= 4 and x[3] > 4]),
    ("Inner > 4 Re, Outer <= 4 Re", [x for x in outer_safe if x[2] > 4 and x[3] <= 4]),
    ("Both > 4 Re", [x for x in outer_safe if x[2] > 4 and x[3] > 4]),
]:
    if not sub: continue
    dlnP = np.array([math.log(x[1]/x[0]) for x in sub])
    dlnR = np.array([math.log(x[3]/x[2]) for x in sub])
    b = float(np.sum(dlnP*dlnR)/np.sum(dlnP**2))
    med = float(np.median([x[3]/x[2] for x in sub]))
    print(f"  {lbl:36s}: n={len(sub):3d} | b_within={b:+.4f} | med(R2/R1)={med:.3f}")
