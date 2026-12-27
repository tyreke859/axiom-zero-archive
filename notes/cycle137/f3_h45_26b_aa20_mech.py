import math, numpy as np

R_EXP = 2.0 * math.log(2.0) - 1.0
CODON_TABLE = {
    'TTT':'F','TTC':'F','TTA':'L','TTG':'L','CTT':'L','CTC':'L','CTA':'L','CTG':'L',
    'ATT':'I','ATC':'I','ATA':'I','ATG':'M','GTT':'V','GTC':'V','GTA':'V','GTG':'V',
    'TCT':'S','TCC':'S','TCA':'S','TCG':'S','CCT':'P','CCC':'P','CCA':'P','CCG':'P',
    'ACT':'T','ACC':'T','ACA':'T','ACG':'T','GCT':'A','GCC':'A','GCA':'A','GCG':'A',
    'TAT':'Y','TAC':'Y','TAA':'*','TAG':'*','CAT':'H','CAC':'H','CAA':'Q','CAG':'Q',
    'AAT':'N','AAC':'N','AAA':'K','AAG':'K','GAT':'D','GAC':'D','GAA':'E','GAG':'E',
    'TGT':'C','TGC':'C','TGA':'*','TGG':'W','CGT':'R','CGC':'R','CGA':'R','CGG':'R',
    'AGT':'S','AGC':'S','AGA':'R','AGG':'R','GGT':'G','GGC':'G','GGA':'G','GGG':'G'
}
AAS = sorted(list(set(CODON_TABLE.values()) - {'*'}))

def load_proteome(path):
    seqs = []; cur = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            if line.startswith(">"):
                if cur: seqs.append("".join(cur))
                cur = []
            else:
                cur.append(line.upper())
        if cur: seqs.append("".join(cur))
    prots = []
    for dna in seqs:
        aa = []
        for i in range(0, len(dna) - 2, 3):
            c = CODON_TABLE.get(dna[i:i+3], '')
            if c == '*': break
            if c: aa.append(c)
        if len(aa) >= 60:
            prots.append("".join(aa))
    return prots

def dord_from_pos_list(pos_list, rng, n_perm=5):
    obs_s = 0.0; perm_s = 0.0; n_p = 0
    for pos in pos_list:
        if len(pos) < 4: continue
        g = np.diff(pos).astype(np.float64)
        obs_s += float(np.sum(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
        n_p += len(g) - 1
        pa = 0.0
        for _ in range(n_perm):
            gp = rng.permutation(g)
            pa += float(np.sum(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
        perm_s += pa / n_perm
    return (obs_s - perm_s) / n_p if n_p > 0 else 0.0

def analyze(name, path):
    rng = np.random.default_rng(137)
    prots = load_proteome(path)
    dord_v, fano_v, dyad_v = [], [], []
    c_raw_pos, c_merged_pos = [], []
    for aa in AAS:
        pos_list = []
        fano_num = 0.0; fano_den = 0.0
        n_dyad_obs = 0; n_dyad_exp = 0.0
        for s in prots:
            pos = [i for i, ch in enumerate(s) if ch == aa]
            pos_list.append(pos)
            # 30-aa window intra-protein Fano factor
            n_win = len(s) // 30
            if n_win >= 3 and len(pos) >= 3:
                w = np.zeros(n_win, dtype=np.float64)
                for p in pos:
                    wi = p // 30
                    if wi < n_win: w[wi] += 1.0
                mu = np.mean(w)
                if mu > 0:
                    fano_num += float(np.var(w, ddof=1))
                    fano_den += float(mu)
            # Isolated dyad excess at gap<=5: fraction of gaps <=5 that are flanked by gaps >10
            if len(pos) >= 4:
                g = np.diff(pos)
                # compare observed isolated short gaps (g[i]<=5 & g[i-1]>10 & g[i+1]>10) to shuffled
                iso = int(np.sum((g[1:-1] <= 5) & (g[:-2] > 10) & (g[2:] > 10)))
                p_s = np.mean(g <= 5); p_l = np.mean(g > 10)
                n_dyad_obs += iso
                n_dyad_exp += (len(g) - 2) * p_s * p_l * p_l
            if aa == 'C':
                c_raw_pos.append(pos)
                # Collapse gap<=5 dyads to single event
                if pos:
                    mp = [pos[0]]
                    for p in pos[1:]:
                        if p - mp[-1] > 5:
                            mp.append(p)
                    c_merged_pos.append(mp)
        d = dord_from_pos_list(pos_list, rng)
        fano = fano_num / fano_den if fano_den > 0 else 1.0
        dyad_ex = (n_dyad_obs - n_dyad_exp) / max(n_dyad_exp, 1.0)
        dord_v.append(d); fano_v.append(fano); dyad_v.append(dyad_ex)

    y = np.array(dord_v); x1 = np.array(fano_v); x2 = np.array(dyad_v)
    X = np.column_stack([np.ones(len(y)), x1, x2])
    beta, _, _, _ = np.linalg.lstsq(X, y, rcond=None)
    yhat = X @ beta
    r2 = 1.0 - np.sum((y - yhat)**2) / np.sum((y - np.mean(y))**2)
    r_fano = np.corrcoef(x1, y)[0, 1]
    r_dyad = np.corrcoef(x2, y)[0, 1]
    c_raw = dord_from_pos_list(c_raw_pos, rng)
    c_mrg = dord_from_pos_list(c_merged_pos, rng)
    red = (1.0 - abs(c_mrg) / abs(c_raw)) * 100.0 if abs(c_raw) > 0 else 0.0
    print(f"\n=== {name} (N={len(prots)} proteins) ===")
    print(f"  2-feature R^2 = {r2:.3f} | r(Fano30, dord) = {r_fano:+.3f} | r(DyadEx, dord) = {r_dyad:+.3f}")
    print(f"  Cysteine dyad collapse (gap<=5): raw dord={c_raw:+.5f} -> merged={c_mrg:+.5f} (|dord| reduced by {red:.1f}%)")
    # Print top 4 & bottom 4 AAs
    order = np.argsort(y)
    print("  Bottom 4:", [(AAS[i], round(y[i],4), round(x1[i],3), round(x2[i],3)) for i in order[:4]])
    print("  Top 4:   ", [(AAS[i], round(y[i],4), round(x1[i],3), round(x2[i],3)) for i in order[-4:][::-1]])

for nm, pth in [
    ("E. coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B. subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("M. jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
]:
    analyze(nm, pth)
