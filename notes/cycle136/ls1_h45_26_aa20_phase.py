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

CF_ALPHA = {'A':1.42,'R':0.98,'N':0.67,'D':1.01,'C':0.70,'Q':1.11,'E':1.51,'G':0.57,'H':1.00,'I':1.08,'L':1.21,'K':1.16,'M':1.45,'F':1.13,'P':0.57,'S':0.77,'T':0.83,'W':1.08,'Y':0.69,'V':1.06}
CF_BETA  = {'A':0.83,'R':0.93,'N':0.89,'D':0.54,'C':1.19,'Q':1.10,'E':0.37,'G':0.75,'H':0.87,'I':1.60,'L':1.30,'K':0.74,'M':1.05,'F':1.38,'P':0.55,'S':0.75,'T':1.19,'W':1.37,'Y':1.47,'V':1.70}
CF_TURN  = {'A':0.66,'R':0.95,'N':1.56,'D':1.46,'C':1.19,'Q':0.98,'E':0.74,'G':1.56,'H':0.95,'I':0.47,'L':0.59,'K':1.01,'M':0.60,'F':0.60,'P':1.52,'S':1.43,'T':0.96,'W':0.96,'Y':1.14,'V':0.50}
KD_HYDRO = {'A':1.8,'R':-4.5,'N':-3.5,'D':-3.5,'C':2.5,'Q':-3.5,'E':-3.5,'G':-0.4,'H':-3.2,'I':4.5,'L':3.8,'K':-3.9,'M':1.9,'F':2.8,'P':-1.6,'S':-0.8,'T':-0.7,'W':-0.9,'Y':-1.3,'V':4.2}

def load_proteome(fna_path):
    seqs = []
    cur = []
    with open(fna_path) as f:
        for line in f:
            if line.startswith(">"):
                if cur:
                    dna = "".join(cur).upper()
                    aa = "".join(CODON_TABLE.get(dna[i:i+3], "") for i in range(0, len(dna)-2, 3)).split("*")[0]
                    if len(aa) >= 50: seqs.append(aa)
                cur = []
            else:
                cur.append(line.strip())
    if cur:
        dna = "".join(cur).upper()
        aa = "".join(CODON_TABLE.get(dna[i:i+3], "") for i in range(0, len(dna)-2, 3)).split("*")[0]
        if len(aa) >= 50: seqs.append(aa)
    return seqs

AAS = sorted(KD_HYDRO.keys())

def analyze_proteome(name, fna_path, rng):
    seqs = load_proteome(fna_path)
    total_res = sum(len(s) for s in seqs)
    print(f"\n=== {name}: {len(seqs)} proteins, {total_res} aa (UNFILTERED) ===")
    res = {}
    for aa in AAS:
        obs_sum = 0.0; perm_sum = 0.0; n_pairs = 0
        obs_loc_sum = 0.0; perm_loc_sum = 0.0; n_loc = 0
        cnt_aa = 0
        for s in seqs:
            pos = [i for i, c in enumerate(s) if c == aa]
            cnt_aa += len(pos)
            if len(pos) < 4: continue
            g = np.diff(pos).astype(np.float64)
            r_o = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
            obs_sum += float(np.sum(r_o)); n_pairs += len(r_o)
            p_acc = 0.0
            for _ in range(5):
                gp = rng.permutation(g)
                p_acc += float(np.sum(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
            perm_sum += p_acc / 5.0
            gl = g[g < 25]
            if len(gl) >= 3:
                rl = np.minimum(gl[:-1], gl[1:]) / np.maximum(gl[:-1], gl[1:])
                obs_loc_sum += float(np.sum(rl)); n_loc += len(rl)
                pl_acc = 0.0
                for _ in range(5):
                    glp = rng.permutation(gl)
                    pl_acc += float(np.sum(np.minimum(glp[:-1], glp[1:]) / np.maximum(glp[:-1], glp[1:])))
                perm_loc_sum += pl_acc / 5.0
        r_obs = obs_sum / n_pairs
        r_gp = perm_sum / n_pairs
        dmarg = r_gp - R_EXP
        dord = r_obs - r_gp
        dord_loc = (obs_loc_sum - perm_loc_sum) / n_loc if n_loc > 0 else 0.0
        freq = cnt_aa / total_res
        res[aa] = {"freq": freq, "dmarg": dmarg, "dord": dord, "dord_loc": dord_loc, "n_pairs": n_pairs}
    ranked = sorted(AAS, key=lambda a: -res[a]["dord"])
    for a in ranked:
        r = res[a]
        print(f"  {a} | f={r['freq']:.4f} | d_marg={r['dmarg']:+.5f} | d_ord={r['dord']:+.5f} | d_ord<25={r['dord_loc']:+.5f} | P_turn={CF_TURN[a]:.2f} |KD|={abs(KD_HYDRO[a]):.1f}")
    v_dord = np.array([res[a]["dord"] for a in AAS])
    v_loc  = np.array([res[a]["dord_loc"] for a in AAS])
    for prop_name, prop_map in [
        ("CF_TURN", CF_TURN), ("CF_ALPHA", CF_ALPHA), ("CF_BETA", CF_BETA),
        ("KD_HYDRO", KD_HYDRO), ("|KD_HYDRO|", {a: abs(v) for a, v in KD_HYDRO.items()}),
        ("freq", {a: res[a]["freq"] for a in AAS})
    ]:
        pv = np.array([prop_map[a] for a in AAS])
        r_all = float(np.corrcoef(v_dord, pv)[0, 1])
        r_loc = float(np.corrcoef(v_loc, pv)[0, 1])
        t_all = r_all * math.sqrt(18 / max(1e-12, 1 - r_all*r_all))
        t_loc = r_loc * math.sqrt(18 / max(1e-12, 1 - r_loc*r_loc))
        print(f"  CORR({prop_name:10s}) | d_ord: r={r_all:+.3f} (t={t_all:+.2f}) | d_ord<25: r={r_loc:+.3f} (t={t_loc:+.2f})")
    return res

rng = np.random.default_rng(13603)
r_ec = analyze_proteome("E. coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna", rng)
r_bs = analyze_proteome("B. subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna", rng)
r_mj = analyze_proteome("M. jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna", rng)

print("\n=== Cross-Species 20-AA d_ord Correlations ===")
v_ec = np.array([r_ec[a]["dord"] for a in AAS])
v_bs = np.array([r_bs[a]["dord"] for a in AAS])
v_mj = np.array([r_mj[a]["dord"] for a in AAS])
print(f"  r(E.coli, B.subtilis)    = {np.corrcoef(v_ec, v_bs)[0,1]:+.3f}")
print(f"  r(E.coli, M.jannaschii)  = {np.corrcoef(v_ec, v_mj)[0,1]:+.3f}")
print(f"  r(B.subtilis, M.jann)    = {np.corrcoef(v_bs, v_mj)[0,1]:+.3f}")
