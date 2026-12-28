#!/usr/bin/env python3
import math, re, struct, subprocess
from collections import Counter
import numpy as np

CODON_TABLE = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G',
}
AAS = list("ACDEFGHIKLMNPQRSTVWY")
AA_TO_IDX = {a: i for i, a in enumerate(AAS)}

SPECIES = [
    ("E.coli",       "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis",   "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("B.theta",      "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna"),
    ("M.jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.volcanii",   "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna"),
    ("S.cerevisiae", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna"),
    ("H.sapiens",    "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
]

def pearsonr(x, y):
    x = np.asarray(x, dtype=float); y = np.asarray(y, dtype=float)
    x = x - np.mean(x); y = y - np.mean(y)
    den = math.sqrt(float(np.sum(x*x) * np.sum(y*y)))
    if den == 0: return 0.0, 1.0
    r = float(np.sum(x*y) / den)
    t = r * math.sqrt((len(x) - 2) / max(1e-15, 1 - r*r))
    return r, math.erfc(abs(t) / math.sqrt(2.0))

def run_c_zlag(seqs, K, n_perms=0):
    in_path = "/tmp/zlag_in.bin"
    out_path = "/tmp/zlag_out.bin"
    with open(in_path, "wb") as f:
        f.write(struct.pack("<ii", len(seqs), K))
        for arr in seqs:
            a16 = np.asarray(arr, dtype=np.int16)
            f.write(struct.pack("<i", len(a16)))
            f.write(a16.tobytes())
    subprocess.run(["/workspace/axiom-zero/notes/cycle141/zlag_fast", in_path, str(n_perms), out_path], check=True)
    with open(out_path, "rb") as f:
        raw = f.read()
    KK = K * K
    off = 4 * KK * 8
    kf = np.frombuffer(raw[:off], dtype=np.int64).reshape(4, K, K)
    nt = np.frombuffer(raw[off:2*off], dtype=np.int64).reshape(4, K, K)
    with np.errstate(divide='ignore', invalid='ignore'):
        Z = np.where(nt > 0, (2.0 * kf - nt) / np.sqrt(nt.astype(float)), 0.0)
    perm_info = None
    if n_perms > 0:
        vals = struct.unpack("<16d", raw[2*off:2*off+128])
        perm_info = (vals[0:4], vals[4:8], vals[8:12], vals[12:16])
    return Z, kf, nt, perm_info

def load_prots(path, trim=30, min_len=120, max_n=5000):
    prots = []
    seq = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            if line.startswith(">"):
                if seq:
                    s = "".join(seq).upper()
                    aa = []
                    for i in range(0, len(s) - 2, 3):
                        c = CODON_TABLE.get(s[i:i+3], 'X')
                        if c == '*': break
                        if c in AA_TO_IDX: aa.append(AA_TO_IDX[c])
                    if len(aa) >= min_len:
                        prots.append(np.array(aa[trim:len(aa)-trim], dtype=np.int16))
                        if len(prots) >= max_n: break
                seq = []
            else:
                seq.append(line)
    if seq and len(prots) < max_n:
        s = "".join(seq).upper()
        aa = []
        for i in range(0, len(s) - 2, 3):
            c = CODON_TABLE.get(s[i:i+3], 'X')
            if c == '*': break
            if c in AA_TO_IDX: aa.append(AA_TO_IDX[c])
        if len(aa) >= min_len:
            prots.append(np.array(aa[trim:len(aa)-trim], dtype=np.int16))
    return prots

print("=== P2a: MOBY-DICK CALIBRATION ===")
with open("/workspace/axiom-zero/notes/cycle139/moby_dick.txt", encoding="utf-8", errors="ignore") as f:
    text = f.read().lower()
letters = np.array([ord(c) - ord('a') for c in text if 'a' <= c <= 'z'], dtype=np.int16)
Z_let, _, _, _ = run_c_zlag([letters], 26, 0)
tri_l = [(a, b) for a in range(26) for b in range(a+1, 26)]
for bi, bname in enumerate(["ALL", "d=1", "d=2..5", "d>=6"]):
    zs = np.array([Z_let[bi, a, b] for a, b in tri_l])
    print(f"  Letters [{bname:6s}]: frac(|Z|>4)={np.mean(np.abs(zs)>4):.3f} ({int(np.sum(np.abs(zs)>4))}/325), max|Z|={np.max(np.abs(zs)):6.2f}, rmsZ={np.sqrt(np.mean(zs**2)):5.2f}")

words = re.findall(r"[a-z]+", text)
top30 = [w for w, _ in Counter(words).most_common(30)]
w2i = {w: i for i, w in enumerate(top30)}
wseq = np.array([w2i.get(w, -1) for w in words], dtype=np.int16)
Z_w, _, _, _ = run_c_zlag([wseq], 30, 0)
tri_w = [(a, b) for a in range(30) for b in range(a+1, 30)]
for bi, bname in enumerate(["ALL", "d=1", "d=2..5", "d>=6"]):
    zs = np.array([Z_w[bi, a, b] for a, b in tri_w])
    print(f"  Words30 [{bname:6s}]: frac(|Z|>4)={np.mean(np.abs(zs)>4):.3f} ({int(np.sum(np.abs(zs)>4))}/435), max|Z|={np.max(np.abs(zs)):6.2f}, rmsZ={np.sqrt(np.mean(zs**2)):5.2f}")
wpairs = sorted([(abs(Z_w[0, a, b]), Z_w[0, a, b], top30[a], top30[b]) for a, b in tri_w], reverse=True)
print("  Top 6 word pairs:", [(f"{a}->{b}" if z>0 else f"{b}->{a}", round(z, 2)) for _, z, a, b in wpairs[:6]])

print("\n=== P2b: 7 THREE-DOMAIN PROTEOME INTERIORS [30, L-30) ===")
tri_aa = [(a, b) for a in range(20) for b in range(a+1, 20)]
sp_Z = {}
for name, path in SPECIES:
    prots = load_prots(path, trim=30, min_len=120, max_n=5000)
    tot_aa = sum(len(p) for p in prots)
    n_p = 500 if name in ("E.coli", "M.jannaschii", "H.sapiens") else 0
    Z, kf, nt, pinfo = run_c_zlag(prots, 20, n_p)
    sp_Z[name] = Z
    z_ab = np.array([Z[0, a, b] for a, b in tri_aa])
    z_ba = np.array([Z[0, b, a] for a, b in tri_aa])
    r_anti, _ = pearsonr(z_ab, -z_ba)
    n4 = [int(np.sum(np.abs([Z[bi, a, b] for a, b in tri_aa]) > 4.0)) for bi in range(4)]
    rms = [math.sqrt(float(np.mean([Z[bi, a, b]**2 for a, b in tri_aa]))) for bi in range(4)]
    print(f"  {name:12s} ({len(prots):4d} prots, {tot_aa:7d} aa): |Z|>4: ALL={n4[0]:3d} d1={n4[1]:3d} d2-5={n4[2]:2d} d>=6={n4[3]:2d} | rmsZ: ALL={rms[0]:.2f} d1={rms[1]:.2f} d2-5={rms[2]:.2f} d>=6={rms[3]:.2f} | r(Z,-Z^T)={r_anti:.3f}")
    if pinfo:
        obs, nm, nmax, npv = pinfo
        print(f"    -> 500 protein-reversal null: ALL obs={obs[0]:.2f} vs null={nm[0]:.2f}(max {nmax[0]:.2f}, p={npv[0]:.3f}) | d1 obs={obs[1]:.2f} vs {nm[1]:.2f}(p={npv[1]:.3f}) | d2-5 obs={obs[2]:.2f} vs {nm[2]:.2f}(p={npv[2]:.3f}) | d>=6 obs={obs[3]:.2f} vs {nm[3]:.2f}(p={npv[3]:.3f})")

ec_Z = sp_Z["E.coli"]
ec_pairs = sorted([(abs(ec_Z[0, a, b]), ec_Z[0, a, b], ec_Z[1, a, b], ec_Z[2, a, b], ec_Z[3, a, b], AAS[a], AAS[b]) for a, b in tri_aa], reverse=True)
print("\nTop 12 E. coli interior AA pairs (ALL | d=1 | d=2..5 | d>=6):")
for _, z0, z1, z2, z3, a, b in ec_pairs[:12]:
    print(f"  {a}->{b} (if +): ALL={z0:+6.2f} | d=1:{z1:+6.2f} | d=2..5:{z2:+6.2f} | d>=6:{z3:+6.2f}")

print("\n=== CROSS-SPECIES 190-PAIR Z_lag CORRELATIONS (vs E. coli) ===")
ec_vecs = [np.array([ec_Z[bi, a, b] for a, b in tri_aa]) for bi in range(4)]
for name, _ in SPECIES[1:]:
    Z = sp_Z[name]
    out = []
    for bi, bname in enumerate(["ALL", "d=1", "d=2..5", "d>=6"]):
        v = np.array([Z[bi, a, b] for a, b in tri_aa])
        r, p = pearsonr(ec_vecs[bi], v)
        out.append(f"{bname}: r={r:+.3f} (p={p:.1e})")
    print(f"  E.coli vs {name:12s} | " + " | ".join(out))
