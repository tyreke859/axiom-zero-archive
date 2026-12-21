#!/usr/bin/env python3
"""LS-2: 5'->3' Codon-usage & Amino-acid log-rank probability current in E. coli K-12 MG1655."""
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

# Parse FASTA
genes = []
seq_chunks = []
with open("/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna") as f:
    for line in f:
        line = line.strip()
        if line.startswith(">"):
            if seq_chunks:
                genes.append("".join(seq_chunks).upper())
            seq_chunks = []
        else:
            seq_chunks.append(line)
    if seq_chunks:
        genes.append("".join(seq_chunks).upper())

# Clean CDS: multiple of 3, >= 50 codons, valid ACGT only, strip first (start) and last (stop) codon
clean_codons = []
clean_aas = []
for g in genes:
    if len(g) % 3 != 0 or len(g) < 150:
        continue
    cods = [g[i:i+3] for i in range(0, len(g), 3)]
    # strip start and stop
    body = cods[1:-1]
    if any(c not in GENETIC_CODE or GENETIC_CODE[c] == '*' for c in body):
        continue
    clean_codons.append(body)
    clean_aas.append([GENETIC_CODE[c] for c in body])

print(f"Loaded {len(genes)} raw CDS; {len(clean_codons)} clean internal CDS (>=48 internal codons)")

# Global codon usage ranks (1..61) and amino-acid usage ranks (1..20)
cod_cnt = Counter(c for g in clean_codons for c in g)
aa_cnt = Counter(a for g in clean_aas for a in g)
cod_rank = {c: i+1 for i, (c, _) in enumerate(sorted(cod_cnt.items(), key=lambda kv: (-kv[1], kv[0])))}
aa_rank = {a: i+1 for i, (a, _) in enumerate(sorted(aa_cnt.items(), key=lambda kv: (-kv[1], kv[0])))}
print("Top 5 codons:", sorted(cod_cnt.items(), key=lambda kv: -kv[1])[:5])
print("Top 5 AAs:", sorted(aa_cnt.items(), key=lambda kv: -kv[1])[:5])

def stats_across_genes(seq_list, rank_map, tier_cuts=(5, 25)):
    pos = neg = 0
    tr_sum = 0.0; tr_sq = 0.0; tr_n = 0
    T = np.zeros((3, 3), dtype=np.int64)
    gene_S = []
    for g in seq_list:
        r = np.array([rank_map[x] for x in g], dtype=np.int64)
        lr = np.log(r.astype(np.float64))
        dx = np.diff(lr)
        p = int((dx > 0).sum()); n = int((dx < 0).sum())
        pos += p; neg += n
        if p + n > 0:
            gene_S.append((p - n) / (2.0 * (p + n)))
        tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
        tr_sum += float(tr.sum()); tr_sq += float((tr**2).sum()); tr_n += len(tr)
        tier = np.where(r <= tier_cuts[0], 0, np.where(r <= tier_cuts[1], 1, 2))
        np.add.at(T, (tier[:-1], tier[1:]), 1)
    nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    zS = S / (0.5 / math.sqrt(nz))
    tau = tr_sum / tr_n
    var_tr = max(1e-18, tr_sq / tr_n - tau**2)
    zT = tau / math.sqrt(var_tr / tr_n)
    J10 = int(T[1,0] - T[0,1]); J02 = int(T[0,2] - T[2,0]); J21 = int(T[2,1] - T[1,2])
    tot_trans = int(T.sum())
    J_norm = J10 / tot_trans
    # z-score for J10 under zero net current: Var(N_10 - N_01) ~ N_10 + N_01
    zJ = J10 / math.sqrt(max(1, int(T[1,0] + T[0,1])))
    gS = np.array(gene_S)
    t_g, p_g = stats.ttest_1samp(gS, 0.0)
    return dict(S=S, zS=zS, tau=tau, zT=zT, J10=J10, J02=J02, J21=J21, J_norm=J_norm, zJ=zJ,
                nz=nz, gene_mean_S=float(gS.mean()), gene_t=float(t_g), gene_p=float(p_g), frac_pos=float((gS>0).mean()))

# 1. Full internal CDS (P-LS2a)
r_cod_full = stats_across_genes(clean_codons, cod_rank, (5, 25))
r_aa_full = stats_across_genes(clean_aas, aa_rank, (3, 10))
print("\n=== P-LS2a: Full internal CDS (excluding start & stop) ===")
print("  Codons:", r_cod_full)
print("  AAs:   ", r_aa_full)

# 2. Interior-only control (P-LS2c: strip first 30 and last 10 internal codons)
int_codons = [g[30:-10] for g in clean_codons if len(g) >= 80]
int_aas = [g[30:-10] for g in clean_aas if len(g) >= 80]
r_cod_int = stats_across_genes(int_codons, cod_rank, (5, 25))
r_aa_int = stats_across_genes(int_aas, aa_rank, (3, 10))
print(f"\n=== P-LS2c: Interior-only CDS (strip 30 N-term + 10 C-term, n={len(int_codons)} genes) ===")
print("  Codons:", r_cod_int)
print("  AAs:   ", r_aa_int)

# 3. Sharp falsification control (P-LS2b): Synonymous-codon shuffle WITHIN each gene (100 permutations)
rng = np.random.default_rng(42)
def syn_shuffle_test(seq_list, label, n_perm=100):
    obs = stats_across_genes(seq_list, cod_rank, (5, 25))
    # Pre-index positions by AA per gene
    perm_S = np.empty(n_perm)
    perm_tau = np.empty(n_perm)
    perm_J = np.empty(n_perm)
    # Faster: vectorize per-gene codon rank array and permute indices within each AA group
    pre = []
    for g in seq_list:
        r = np.array([cod_rank[c] for c in g], dtype=np.int64)
        by_aa = defaultdict(list)
        for i, c in enumerate(g):
            by_aa[GENETIC_CODE[c]].append(i)
        groups = [np.array(idxs, dtype=np.int64) for idxs in by_aa.values() if len(idxs) > 1]
        pre.append((r, groups))
    for k in range(n_perm):
        pos = neg = 0
        tr_sum = 0.0; tr_n = 0
        J10 = 0
        for r0, groups in pre:
            r = r0.copy()
            for idxs in groups:
                vals = r[idxs]
                rng.shuffle(vals)
                r[idxs] = vals
            lr = np.log(r.astype(np.float64))
            dx = np.diff(lr)
            pos += int((dx > 0).sum()); neg += int((dx < 0).sum())
            tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
            tr_sum += float(tr.sum()); tr_n += len(tr)
            t0 = (r[:-1] > 5) & (r[:-1] <= 25) & (r[1:] <= 5)
            t1 = (r[:-1] <= 5) & (r[1:] > 5) & (r[1:] <= 25)
            J10 += int(t0.sum()) - int(t1.sum())
        perm_S[k] = (pos - neg) / (2.0 * (pos + neg))
        perm_tau[k] = tr_sum / tr_n
        perm_J[k] = J10
    zS_syn = (obs["S"] - perm_S.mean()) / perm_S.std(ddof=1)
    zT_syn = (obs["tau"] - perm_tau.mean()) / perm_tau.std(ddof=1)
    zJ_syn = (obs["J10"] - perm_J.mean()) / perm_J.std(ddof=1)
    print(f"\n=== P-LS2b Synonymous-shuffle ({label}, {n_perm} perms) ===")
    print(f"  S:   obs={obs['S']:+.6f} vs syn_null={perm_S.mean():+.6f} +- {perm_S.std(ddof=1):.6f} -> z_syn={zS_syn:+.2f}")
    print(f"  tau: obs={obs['tau']:+.6f} vs syn_null={perm_tau.mean():+.6f} +- {perm_tau.std(ddof=1):.6f} -> z_syn={zT_syn:+.2f}")
    print(f"  J10: obs={obs['J10']:+d} vs syn_null={perm_J.mean():+.1f} +- {perm_J.std(ddof=1):.1f} -> z_syn={zJ_syn:+.2f}")

syn_shuffle_test(clean_codons, "FULL internal", n_perm=50)
syn_shuffle_test(int_codons, "INTERIOR (strip 30+10)", n_perm=50)
