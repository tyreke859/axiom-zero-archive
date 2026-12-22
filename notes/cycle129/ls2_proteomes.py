import numpy as np
from collections import Counter

CODON = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G',
}
AA_LIST = sorted(set(CODON.values()) - {'*'})
AA_IDX = {a: i for i, a in enumerate(AA_LIST)}

# Kyte-Doolittle hydropathy
KD = {'I':4.5,'V':4.2,'L':3.8,'F':2.8,'C':2.5,'M':1.9,'A':1.8,'G':-0.4,'T':-0.7,
      'S':-0.8,'W':-0.9,'Y':-1.3,'P':-1.6,'H':-3.2,'E':-3.5,'Q':-3.5,'D':-3.5,'N':-3.5,'K':-3.9,'R':-4.5}
# Net charge at pH 7
CHG = {a: (1.0 if a in 'KR' else (-1.0 if a in 'DE' else 0.0)) for a in AA_LIST}
# Residue volume (Zamyatnin 1972, A^3)
VOL = {'G':60.1,'A':88.6,'S':89.0,'C':108.5,'D':111.1,'P':112.7,'N':114.1,'T':116.1,'E':138.4,'V':140.0,
       'Q':143.8,'H':153.2,'M':162.9,'I':166.7,'L':166.7,'K':168.6,'R':173.4,'F':189.9,'Y':193.6,'W':227.8}

SPECIES = [
    ("E.coli (Bac)", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis (Bac)", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("B.theta (Bac)", "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna"),
    ("M.jannaschii (Arc)", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.volcanii (Arc)", "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna"),
    ("S.cerevisiae (Euk)", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna"),
    ("H.sapiens (Euk)", "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
]

def load_cds(path):
    seqs = []
    cur = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if cur:
                    seqs.append("".join(cur).upper())
                    cur = []
            else:
                cur.append(line)
        if cur:
            seqs.append("".join(cur).upper())
    prots = []
    cod_seqs = []
    for s in seqs:
        if len(s) < 9 or len(s) % 3 != 0:
            continue
        codons = [s[i:i+3] for i in range(0, len(s), 3)]
        if any(c not in CODON for c in codons):
            continue
        aa = [CODON[c] for c in codons]
        if aa[-1] == '*':
            aa = aa[:-1]
            codons = codons[:-1]
        if '*' in aa:
            continue
        prots.append("".join(aa))
        cod_seqs.append(codons)
    return prots, cod_seqs

def s_inc_seqs(arr_list):
    n_pos = 0
    n_neg = 0
    for a in arr_list:
        if len(a) < 2: continue
        d = np.diff(a)
        n_pos += int(np.sum(d > 1e-12))
        n_neg += int(np.sum(d < -1e-12))
    tot = n_pos + n_neg
    if tot == 0: return 0.0, 0.0
    S = (n_pos - n_neg) / tot
    z = (n_pos - n_neg) / np.sqrt(tot)
    return S, z

def smooth(a, w=7):
    if len(a) < w: return np.array([])
    c = np.cumsum(np.insert(a, 0, 0.0))
    return (c[w:] - c[:-w]) / w

print("=== LS-2: N->C Physicochemical & Dipeptide Currents Across 7 Proteomes (3 Domains) ===")
print(f"{'Species':<20} {'N_prot':>6} {'N_int':>6} | {'N50_H z':>8} {'N50_Q z':>8} | {'Int_H z':>8} {'Int_Q z':>8} {'Int_H7 z':>8} {'Int_Q7 z':>8} {'Int_V7 z':>8}")

dipep_z = {}
dipep_dna_z = {}

for name, path in SPECIES:
    prots, cod_seqs = load_cds(path)
    n50_H, n50_Q = [], []
    int_H, int_Q, int_H7, int_Q7, int_V7 = [], [], [], [], []
    M = np.zeros((20, 20), dtype=np.int64)
    # Track 3-1 dinucleotide relative abundance inside bulk interiors for DNA control
    cod_counts = Counter()
    dinuc_31 = Counter()
    b3_counts = Counter()
    b1_counts = Counter()
    n_int = 0

    for p, cs in zip(prots, cod_seqs):
        # N-terminal 1-50 (skip Met at pos 0 to avoid trivial M->X jump!)
        if len(p) >= 60:
            sub_n = p[1:50]
            n50_H.append(np.array([KD[a] for a in sub_n]))
            n50_Q.append(np.array([CHG[a] for a in sub_n]))
        # Bulk interior: [50:-50] for proteins len >= 150
        if len(p) >= 150:
            n_int += 1
            sub = p[50:-50]
            sub_c = cs[50:-50]
            h = np.array([KD[a] for a in sub])
            q = np.array([CHG[a] for a in sub])
            v = np.array([VOL[a] for a in sub])
            int_H.append(h)
            int_Q.append(q)
            int_H7.append(smooth(h, 7))
            int_Q7.append(smooth(q, 7))
            int_V7.append(smooth(v, 7))
            idx = np.array([AA_IDX[a] for a in sub], dtype=np.int32)
            np.add.at(M, (idx[:-1], idx[1:]), 1)
            for c in sub_c:
                cod_counts[c] += 1
            for c1, c2 in zip(sub_c[:-1], sub_c[1:]):
                dinuc_31[c1[2] + c2[0]] += 1
                b3_counts[c1[2]] += 1
                b1_counts[c2[0]] += 1

    _, znH = s_inc_seqs(n50_H)
    _, znQ = s_inc_seqs(n50_Q)
    _, ziH = s_inc_seqs(int_H)
    _, ziQ = s_inc_seqs(int_Q)
    _, ziH7 = s_inc_seqs(int_H7)
    _, ziQ7 = s_inc_seqs(int_Q7)
    _, ziV7 = s_inc_seqs(int_V7)
    print(f"{name:<20} {len(prots):>6} {n_int:>6} | {znH:>+8.2f} {znQ:>+8.2f} | {ziH:>+8.2f} {ziQ:>+8.2f} {ziH7:>+8.2f} {ziQ7:>+8.2f} {ziV7:>+8.2f}")

    # Compute 3-1 dinucleotide-predicted dipeptide asymmetry matrix
    tot_j = sum(dinuc_31.values())
    rho = {}
    for x in 'ACGT':
        for y in 'ACGT':
            px = b3_counts[x] / tot_j
            py = b1_counts[y] / tot_j
            rho[x+y] = (dinuc_31[x+y] / tot_j) / (px * py) if px*py > 0 else 1.0
    tot_c = sum(cod_counts.values())
    M_dna = np.zeros((20, 20), dtype=np.float64)
    for c1, n1 in cod_counts.items():
        i = AA_IDX[CODON[c1]]
        for c2, n2 in cod_counts.items():
            j = AA_IDX[CODON[c2]]
            M_dna[i, j] += (n1 / tot_c) * (n2 / tot_c) * rho[c1[2] + c2[0]]
    M_dna *= M.sum() / M_dna.sum()

    # Store z-scores for unordered pairs (i < j)
    z_raw = {}
    z_adj = {}
    for i in range(20):
        for j in range(i + 1, 20):
            a, b = M[i, j], M[j, i]
            s = a + b
            pair = AA_LIST[i] + AA_LIST[j]
            z_raw[pair] = (a - b) / np.sqrt(s) if s > 0 else 0.0
            # Expected probability of A->B given A+B under 3-1 DNA bias:
            da, db = M_dna[i, j], M_dna[j, i]
            p_dna = da / (da + db) if (da + db) > 0 else 0.5
            # Residual z-score vs p_dna
            z_adj[pair] = (a - s * p_dna) / np.sqrt(s * p_dna * (1 - p_dna)) if s > 0 else 0.0
    dipep_z[name] = z_raw
    dipep_dna_z[name] = z_adj

# Find universal asymmetric dipeptides across ALL 7 species!
print("\n=== Universal Asymmetric Dipeptides (Same Sign in ALL 7 Species, |z|>2 in >=6/7) ===")
names = [s[0] for s in SPECIES]
univ = []
for pair in sorted(dipep_z[names[0]].keys()):
    zs = [dipep_z[n][pair] for n in names]
    zs_adj = [dipep_dna_z[n][pair] for n in names]
    same_sign = all(z > 0 for z in zs) or all(z < 0 for z in zs)
    same_sign_adj = all(z > 0 for z in zs_adj) or all(z < 0 for z in zs_adj)
    min_abs = min(abs(z) for z in zs)
    mean_z = np.mean(zs)
    mean_adj = np.mean(zs_adj)
    if same_sign and sum(abs(z) >= 2.0 for z in zs) >= 6:
        univ.append((abs(mean_adj), pair, mean_z, mean_adj, same_sign_adj, zs, zs_adj))

univ.sort(reverse=True)
print(f"Found {len(univ)} universal same-sign raw pairs (out of 190):")
for _, pair, mz, madj, ss_adj, zs, zs_adj in univ[:20]:
    zstr = " ".join(f"{z:+5.1f}" for z in zs)
    astr = " ".join(f"{z:+5.1f}" for z in zs_adj)
    print(f"  {pair} ({'AB>BA' if mz>0 else 'BA>AB'}): raw_mean={mz:+6.2f} [{zstr}] | 3-1_adj_mean={madj:+6.2f} (all7_same={ss_adj}) [{astr}]")

# Also check how many pairs survive 3-1 DNA adjustment with SAME SIGN in ALL 7 species and |z_adj|>=3 in >=6/7
univ_adj = []
for pair in sorted(dipep_dna_z[names[0]].keys()):
    zs_adj = [dipep_dna_z[n][pair] for n in names]
    if (all(z > 0 for z in zs_adj) or all(z < 0 for z in zs_adj)) and sum(abs(z) >= 3.0 for z in zs_adj) >= 6:
        univ_adj.append((abs(np.mean(zs_adj)), pair, np.mean(zs_adj), zs_adj))
univ_adj.sort(reverse=True)
print(f"\n=== Beyond-3-1-DNA Universal Asymmetric Dipeptides (same sign 7/7, |z_adj|>=3 in >=6/7): {len(univ_adj)} / 190 ===")
for _, pair, madj, zs_adj in univ_adj[:20]:
    astr = " ".join(f"{z:+5.1f}" for z in zs_adj)
    print(f"  {pair} ({'AB>BA' if madj>0 else 'BA>AB'}): adj_mean={madj:+6.2f} [{astr}]")
