#!/usr/bin/env python3
"""FU-1 Diagnostic: What drives the beyond-3-1-dinucleotide codon-pair current in
M. jannaschii (zS_31=-8.16, zJ_31=+8.53), H. volcanii (zJ_31=+9.76, zT_31=-15.20),
E. coli (zJ_31=-4.94), and H. sapiens (zS_31=-7.52)?
Test: (1) 3-1-2 trinucleotide-preserving null, (2) 2-3-1 trinucleotide-preserving null,
(3) same-AA vs different-AA pairs, (4) top asymmetric codon pairs."""
import math, random
from collections import Counter, defaultdict
import numpy as np

GENETIC_CODE = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G'
}

def load_int(path, max_g=None):
    raw, chunks = [], []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if chunks: raw.append("".join(chunks).upper())
                chunks = []
            else: chunks.append(line)
        if chunks: raw.append("".join(chunks).upper())
    out = []
    for g in raw:
        if len(g) % 3 != 0 or len(g) < 150: continue
        cods = [g[i:i+3] for i in range(0, len(g), 3)][1:-1]
        if any(c not in GENETIC_CODE or GENETIC_CODE[c] == '*' for c in cods): continue
        if len(cods) >= 60: out.append(cods[30:-10])
    if max_g and len(out) > max_g:
        rng = np.random.default_rng(42)
        idx = rng.choice(len(out), size=max_g, replace=False)
        out = [out[i] for i in sorted(idx)]
    return out

def diag_org(name, path, max_g=None):
    genes = load_int(path, max_g)
    cnt = Counter(c for g in genes for c in g)
    cods_sorted = [c for c, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))]
    c2i = {c: i for i, c in enumerate(cods_sorted)}
    K = len(cods_sorted)
    rk = np.arange(1, K + 1, dtype=np.int64)
    lr = np.log(rk.astype(np.float64))
    tr = np.where(rk <= 5, 0, np.where(rk <= 25, 1, 2)).astype(np.int64)
    aa_of = [GENETIC_CODE[c] for c in cods_sorted]
    b1_of = [c[0] for c in cods_sorted]
    b2_of = [c[1] for c in cods_sorted]
    b12_of = [c[:2] for c in cods_sorted]

    # Flatten
    tot = sum(len(g) for g in genes)
    flat = np.empty(tot, dtype=np.int32)
    v1 = np.ones(tot - 1, dtype=bool)
    v2 = np.ones(tot - 2, dtype=bool)
    offs = []
    p = 0
    for g in genes:
        L = len(g)
        offs.append((p, p + L))
        flat[p:p+L] = [c2i[c] for c in g]
        if p + L < tot:
            v1[p + L - 1] = False
            if p + L - 2 >= 0: v2[p + L - 2] = False
            if p + L - 1 < tot - 2: v2[p + L - 1] = False
        p += L

    def metrics(arr):
        dx = lr[arr[1:]] - lr[arr[:-1]]
        dx1 = dx[v1]
        pos = int((dx1 > 0).sum()); neg = int((dx1 < 0).sum())
        S = (pos - neg) / (2.0 * (pos + neg))
        d0 = dx[:-1][v2]; d1 = dx[1:][v2]
        tau = float((np.sign(d0) * d1 - d0 * np.sign(d1)).mean())
        t = tr[arr]
        bc = np.bincount(t[:-1][v1] * 3 + t[1:][v1], minlength=9)
        J10 = int(bc[3] - bc[1])
        return S, J10, tau

    S_o, J_o, T_o = metrics(flat)

    # Same-AA vs Different-AA contribution to S
    aa_arr = np.array([ord(aa_of[x]) for x in flat], dtype=np.int32)
    same_aa = (aa_arr[:-1] == aa_arr[1:]) & v1
    diff_aa = (aa_arr[:-1] != aa_arr[1:]) & v1
    dx_all = lr[flat[1:]] - lr[flat[:-1]]
    def s_sub(mask):
        d = dx_all[mask]
        pos = int((d > 0).sum()); neg = int((d < 0).sum()); nz = pos + neg
        return (pos - neg) / (2.0 * nz) if nz else 0.0, nz
    S_same, n_same = s_sub(same_aa)
    S_diff, n_diff = s_sub(diff_aa)

    # 3-1-2 trinucleotide-preserving null: bucket by (AA_i, b1_i, b1_{i+1}, b2_{i+1})!
    # Also 3-1 null with b1_{i+1} AND b2_i? Note: AA_i already almost fixes b2_i!
    # So (AA_i, b1_i, b2_i, b1_{i+1}, b2_{i+1}) preserves BOTH 2-3-1 AND 3-1-2 trinucleotides!
    tri_bkts = []
    mov = 0
    for a, b in offs:
        g = flat[a:b]
        L = b - a
        b_tri = defaultdict(list)
        for k in range(L - 1):
            ci = int(g[k]); nxt = int(g[k + 1])
            b_tri[(aa_of[ci], b12_of[ci], b12_of[nxt])].append(a + k)
        for v in b_tri.values():
            if len(v) > 1 and len(set(flat[v].tolist())) > 1:
                tri_bkts.append(v); mov += len(v)

    py_rng = random.Random(127)
    fl = flat.tolist()
    Ss, Js, Ts = [], [], []
    for _ in range(25):
        arr = fl[:]
        for idxs in tri_bkts:
            vals = [arr[i] for i in idxs]
            py_rng.shuffle(vals)
            for i, val in zip(idxs, vals):
                arr[i] = val
        s, j, t = metrics(np.array(arr, dtype=np.int32))
        Ss.append(s); Js.append(j); Ts.append(t)
    zS_tri = (S_o - np.mean(Ss)) / max(1e-12, np.std(Ss, ddof=1))
    zJ_tri = (J_o - np.mean(Js)) / max(1e-12, np.std(Js, ddof=1))
    zT_tri = (T_o - np.mean(Ts)) / max(1e-12, np.std(Ts, ddof=1))

    print(f"=== {name} ===")
    print(f"  Same-AA pairs (n={n_same:,}): S={S_same:+.5f} | Diff-AA pairs (n={n_diff:,}): S={S_diff:+.5f}")
    print(f"  2-3-1 & 3-1-2 TRINUC NULL (movable={mov/tot*100:.1f}%): S_null={np.mean(Ss):+.6f} -> zS_tri={zS_tri:+.2f} | J10_null={np.mean(Js):+.1f} -> zJ_tri={zJ_tri:+.2f} | zT_tri={zT_tri:+.2f}")

for nm, pt, mg in [
    ("E. coli K-12", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna", None),
    ("M. jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna", None),
    ("H. volcanii", "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna", None),
    ("H. sapiens CCDS (5k)", "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna", 5000),
]:
    diag_org(nm, pt, mg)
