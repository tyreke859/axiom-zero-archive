import os, glob, re, math, csv
import numpy as np

R_POIS = 2.0 * math.log(2.0) - 1.0

def r_and_chi2(gaps_list):
    r_vals = []
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64)
        g = g[g > 0]
        if len(g) < 3: continue
        g1, g2 = g[:-1], g[1:]
        r_vals.append(np.minimum(g1, g2) / np.maximum(g1, g2))
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    if not r_vals: return 0, np.nan, np.nan, 0.0
    rv = np.concatenate(r_vals)
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    chi2 = pz(c123, c321)**2 + pz(c132, c231)**2 + pz(c213, c312)**2
    return len(rv), float(np.mean(rv)), float(np.std(rv, ddof=1)/math.sqrt(len(rv))), chi2

# =========================================================================
# 1. P-3a: Gutenberg Novels (content vs function words) & Primes mod 10
# =========================================================================
print("=== LS-3a: Gutenberg Novels — Rare Content vs Function Word Inter-Arrival Gaps ===")
rng = np.random.default_rng(13104)
pg_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))[:10]
# Read all 10 novels
novels = []
for fp in pg_files:
    with open(fp, errors='replace') as f:
        toks = re.findall(r"[a-z]+", f.read().lower())
    if len(toks) > 10000:
        novels.append(toks)

# Compare function words ("the", "and", "of") vs frequent content words ("man", "time", "hand", "eyes", "house", "night")
# Benchmark each against exact within-novel random permutation null (same word count N_w in same length L!)
for w in ["the", "and", "of", "man", "time", "hand", "eyes", "house", "night"]:
    obs_gaps, null_gaps = [], []
    for toks in novels:
        L = len(toks)
        pos = np.flatnonzero(np.array(toks) == w)
        if len(pos) >= 20:
            obs_gaps.append(np.diff(pos))
            # Exact permutation null: draw len(pos) distinct positions uniformly from [0, L)
            npos = np.sort(rng.choice(L, size=len(pos), replace=False))
            null_gaps.append(np.diff(npos))
    nr, ro, se_o, c2_o = r_and_chi2(obs_gaps)
    _,  rn, se_n, c2_n = r_and_chi2(null_gaps)
    dr = ro - rn
    z_dr = dr / math.sqrt(se_o**2 + se_n**2) if se_o > 0 else 0
    print(f"  word '{w:<6}' | N_r={nr:6d} | <r>_obs={ro:.5f} <r>_perm={rn:.5f} | dr={dr:+.5f} (z={z_dr:+6.2f}) | chi2_3={c2_o:6.2f}")

print("\n=== LS-3a: Primes mod 10 (index gaps between successive primes p == a mod 10, p in [1e5, 5e6]) ===")
N_LIM = 5_000_000
sv = np.ones(N_LIM + 1, dtype=bool); sv[:2] = False
for i in range(2, int(N_LIM**0.5) + 1):
    if sv[i]: sv[i*i::i] = False
primes = np.flatnonzero(sv)
p_sub = primes[primes >= 100_000]
L_p = len(p_sub)
for res in [1, 3, 7, 9]:
    pos = np.flatnonzero((p_sub % 10) == res)
    obs_g = np.diff(pos)
    npos = np.sort(rng.choice(L_p, size=len(pos), replace=False))
    null_g = np.diff(npos)
    nr, ro, se_o, c2_o = r_and_chi2([obs_g])
    _,  rn, se_n, c2_n = r_and_chi2([null_g])
    dr = ro - rn
    z_dr = dr / math.sqrt(se_o**2 + se_n**2)
    print(f"  p == {res} (mod 10) | N_r={nr:6d} | <r>_obs={ro:.5f} <r>_perm={rn:.5f} | dr={dr:+.5f} (z={z_dr:+6.2f}) | chi2_3={c2_o:5.2f}")

# =========================================================================
# 2. P-3b: All 20 Amino Acids Inter-Arrival Gaps Across 7 Proteomes (3 Domains)
# =========================================================================
print("\n=== LS-3b: 20 Amino Acids Inter-Arrival <r>_obs - <r>_perm Across 7 Proteomes ===")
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
SPECIES = [
    ("E.coli",       "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis",   "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("B.theta",      "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna"),
    ("M.jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.volcanii",   "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna"),
    ("S.cerevisiae", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna"),
    ("H.sapiens",    "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
]

def load_prots(path, max_n=2500):
    seqs, cur = [], []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if cur: seqs.append("".join(cur).upper()); cur = []
            else: cur.append(line)
        if cur: seqs.append("".join(cur).upper())
    prots = []
    for s in seqs:
        if len(s) < 450 or len(s) % 3 != 0: continue
        aa = []
        ok = True
        for i in range(0, len(s) - 3, 3):
            a = CODON.get(s[i:i+3])
            if a is None or a == '*': ok = False; break
            aa.append(a)
        if ok and len(aa) >= 150:
            prots.append(np.array(list(aa[50:-50])))
            if len(prots) >= max_n: break
    return prots

# Store dr and z and chi2 per AA per species
aa_dr = {a: [] for a in AA_LIST}
aa_z  = {a: [] for a in AA_LIST}
aa_c2 = {a: [] for a in AA_LIST}

for sp, path in SPECIES:
    prots = load_prots(path, max_n=2000)
    for a in AA_LIST:
        obs_g, null_g = [], []
        for arr in prots:
            L = len(arr)
            pos = np.flatnonzero(arr == a)
            if len(pos) >= 6:
                obs_g.append(np.diff(pos))
                npos = np.sort(rng.choice(L, size=len(pos), replace=False))
                null_g.append(np.diff(npos))
        nr, ro, se_o, c2_o = r_and_chi2(obs_g)
        _,  rn, se_n, _    = r_and_chi2(null_g)
        dr = ro - rn
        z = dr / math.sqrt(se_o**2 + se_n**2) if (se_o > 0 and se_n > 0) else 0.0
        aa_dr[a].append(dr); aa_z[a].append(z); aa_c2[a].append(c2_o)

print("  AA | mean_dr  | neg/7 | mean_z  | max_chi2 | per-species z (Ec Bs Bt Mj Hv Sc Hs)")
for a in sorted(AA_LIST, key=lambda x: np.mean(aa_dr[x])):
    mdr = float(np.mean(aa_dr[a]))
    n_neg = sum(1 for v in aa_dr[a] if v < 0)
    mz = float(np.mean(aa_z[a]))
    mc2 = float(np.max(aa_c2[a]))
    zs = " ".join(f"{z:+5.1f}" for z in aa_z[a])
    print(f"   {a} | {mdr:+.5f} |  {n_neg}/7  | {mz:+7.2f} |  {mc2:6.2f}  | {zs}")
