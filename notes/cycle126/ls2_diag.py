#!/usr/bin/env python3
"""LS-2 Diagnostics: Lag-L decay, 3-1 junction dinucleotide mechanism, and CAI/expression stratification in E. coli."""
import math
from collections import Counter, defaultdict
import numpy as np
from scipy import stats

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

genes, chunks = [], []
with open("/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna") as f:
    for line in f:
        line = line.strip()
        if line.startswith(">"):
            if chunks: genes.append("".join(chunks).upper())
            chunks = []
        else: chunks.append(line)
    if chunks: genes.append("".join(chunks).upper())

int_codons = []
for g in genes:
    if len(g) % 3 != 0 or len(g) < 150: continue
    body = [g[i:i+3] for i in range(0, len(g), 3)][1:-1]
    if any(c not in GENETIC_CODE or GENETIC_CODE[c] == '*' for c in body): continue
    if len(body) >= 80:
        int_codons.append(body[30:-10])

cod_cnt = Counter(c for g in int_codons for c in g)
cod_rank = {c: i+1 for i, (c, _) in enumerate(sorted(cod_cnt.items(), key=lambda kv: (-kv[1], kv[0])))}
rng = np.random.default_rng(123)

def lag_S(seq_list, L):
    pos = neg = 0
    for g in seq_list:
        r = np.array([cod_rank[c] for c in g], dtype=np.int64)
        dx = r[L:] - r[:-L]
        pos += int((dx > 0).sum()); neg += int((dx < 0).sum())
    nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    z = S / (0.5 / math.sqrt(nz))
    return S, z, nz

# 1. Lag-L profile (real vs 10 synonymous shuffles)
print("=== LS-2 DIAG 1: Lag-L Profile (Interior CDS, n=3951 genes) ===")
# Precompute 10 syn-shuffled copies
syn_copies = []
for _ in range(10):
    cp = []
    for g in int_codons:
        by_aa = defaultdict(list)
        for i, c in enumerate(g): by_aa[GENETIC_CODE[c]].append(i)
        arr = list(g)
        for idxs in by_aa.values():
            if len(idxs) > 1:
                vals = [arr[i] for i in idxs]
                rng.shuffle(vals)
                for i, v in zip(idxs, vals): arr[i] = v
        cp.append(arr)
    syn_copies.append(cp)

for L in [1, 2, 3, 5, 10]:
    S_obs, z_obs, nz = lag_S(int_codons, L)
    S_syns = [lag_S(cp, L)[0] for cp in syn_copies]
    m_syn, s_syn = float(np.mean(S_syns)), float(np.std(S_syns, ddof=1))
    z_syn = (S_obs - m_syn) / max(1e-12, s_syn)
    print(f"  L={L:2d}: obs S={S_obs:+.6f} (z={z_obs:+6.2f}) | syn_null={m_syn:+.6f} +- {s_syn:.6f} -> z_syn={z_syn:+6.2f}")

# 2. Junction dinucleotide (pos3(t), pos1(t+1)) decomposition of net (pos - neg) excess over syn_null!
print("\n=== LS-2 DIAG 2: Top (pos3(t) -> pos1(t+1)) Junction Dinucleotides Driving S_inc Excess ===")
def junc_contrib(seq_list):
    net = Counter(); tot = Counter()
    for g in seq_list:
        for c1, c2 in zip(g[:-1], g[1:]):
            r1, r2 = cod_rank[c1], cod_rank[c2]
            if r1 == r2: continue
            j = c1[2] + c2[0]
            tot[j] += 1
            net[j] += (1 if r2 > r1 else -1)
    return net, tot

net_obs, tot_obs = junc_contrib(int_codons)
net_syn = Counter(); tot_syn = Counter()
for cp in syn_copies:
    ns, ts = junc_contrib(cp)
    for k in ns: net_syn[k] += ns[k] / len(syn_copies)
    for k in ts: tot_syn[k] += ts[k] / len(syn_copies)

tot_excess_net = sum(net_obs[k] - net_syn[k] for k in net_obs)
print(f"  Total excess (pos - neg) over syn_null: {tot_excess_net:+.1f} (out of {sum(tot_obs.values())} pairs)")
rows = []
for j in sorted(net_obs.keys()):
    ex = net_obs[j] - net_syn[j]
    cnt_ex = tot_obs[j] - tot_syn[j]
    rows.append((abs(ex), j, ex, cnt_ex, tot_obs[j], tot_syn[j]))
rows.sort(reverse=True)
for _, j, ex, cnt_ex, to, ts in rows[:10]:
    print(f"  junction {j[0]}|{j[1]}: excess_net={ex:+8.1f} ({100*ex/tot_excess_net:+5.1f}%) | pair_count_excess={cnt_ex:+8.1f} (obs/syn={to/ts:.4f})")

# 3. Expression / Optimal-codon-fraction stratification (top 20% vs middle 60% vs bottom 20%)
print("\n=== LS-2 DIAG 3: Optimal-Codon-Fraction (Proxy for Expression) Stratification ===")
# Top-10 codons fraction per gene
top10 = set(c for c, _ in sorted(cod_cnt.items(), key=lambda kv: -kv[1])[:10])
scores = np.array([sum(1 for c in g if c in top10) / len(g) for g in int_codons])
q20, q80 = np.quantile(scores, [0.20, 0.80])
for lbl, idxs in [("Bottom 20% (low opt)", np.where(scores <= q20)[0]),
                  ("Middle 60%", np.where((scores > q20) & (scores < q80))[0]),
                  ("Top 20% (high opt)", np.where(scores >= q80)[0])]:
    sub = [int_codons[i] for i in idxs]
    S_o, z_o, nz = lag_S(sub, 1)
    S_s = [lag_S([cp[i] for i in idxs], 1)[0] for cp in syn_copies]
    print(f"  {lbl:22s} (n={len(sub):4d}): obs S={S_o:+.6f} (z={z_o:+6.2f}) | syn={np.mean(S_s):+.6f} | excess={S_o-np.mean(S_s):+.6f}")

# 4. Reading-frame check: Frame +1 and Frame +2 shifted triplets (non-coding codon frame!)
print("\n=== LS-2 DIAG 4: Shifted Reading-Frame (+1 and +2) Control ===")
for shift in [1, 2]:
    sh_seqs = []
    for g in int_codons:
        dna = "".join(g)[shift:]
        cods = [dna[i:i+3] for i in range(0, len(dna)-2, 3)]
        sh_seqs.append(cods)
    scnt = Counter(c for g in sh_seqs for c in g)
    srank = {c: i+1 for i, (c, _) in enumerate(sorted(scnt.items(), key=lambda kv: (-kv[1], kv[0])))}
    pos = neg = 0
    for g in sh_seqs:
        r = np.array([srank[c] for c in g], dtype=np.int64)
        dx = np.diff(r)
        pos += int((dx > 0).sum()); neg += int((dx < 0).sum())
    nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    z = S / (0.5 / math.sqrt(nz))
    print(f"  Frame +{shift}: S={S:+.6f} (z={z:+6.2f}, nz={nz})")
