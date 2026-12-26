import math, numpy as np

# =========================================================================
# LS-3 (Cycle 134): H45.21 — Structural Origin of Prokaryotic Glycine Local Delta_r_ord
#   Test TM-zipper hypothesis (Kyte-Doolittle max 19-aa window >= 1.6) vs Soluble proteins
#   in E. coli, B. subtilis, M. jannaschii, plus masking GxxxG / GxxxxG / GxGxxG
# =========================================================================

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
KD = {
    'I':4.5,'V':4.2,'L':3.8,'F':2.8,'C':2.5,'M':1.9,'A':1.8,'G':-0.4,'T':-0.7,'S':-0.8,
    'W':-0.9,'Y':-1.3,'P':-1.6,'H':-3.2,'E':-3.5,'Q':-3.5,'D':-3.5,'N':-3.5,'K':-3.9,'R':-4.5
}

def load_prots(path, max_n=2500):
    prots = []; seq = []
    with open(path) as f:
        for line in f:
            if line.startswith(">"):
                if seq:
                    s = "".join(seq).upper()
                    aa = "".join(CODON.get(s[i:i+3], "") for i in range(0, len(s)-2, 3)).split("*")[0]
                    if len(aa) >= 100: prots.append(aa)
                    seq = []
                    if len(prots) >= max_n: break
            else:
                seq.append(line.strip())
    return prots

def max_kd19(seq):
    vals = [KD.get(c, 0.0) for c in seq]
    if len(vals) < 19: return -10.0
    cs = np.cumsum([0.0] + vals)
    w = (cs[19:] - cs[:-19]) / 19.0
    return float(np.max(w))

def gly_ord_stats(prots, rng, n_perm=20):
    obs_s = 0.0; gp_s = 0.0; n_p = 0
    eq_obs = {k: 0 for k in range(1, 7)}
    eq_exp = {k: 0.0 for k in range(1, 7)}
    for p in prots:
        idx = [i for i, ch in enumerate(p) if ch == 'G']
        if len(idx) < 6: continue
        g = np.diff(idx)
        r = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
        obs_s += float(np.sum(r)); n_p += len(r)
        for k in range(1, 7):
            eq_obs[k] += int(np.sum((g[:-1] == k) & (g[1:] == k)))
        for _ in range(n_perm):
            gp = rng.permutation(g)
            rp = np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])
            gp_s += float(np.sum(rp)) / n_perm
            for k in range(1, 7):
                eq_exp[k] += float(np.sum((gp[:-1] == k) & (gp[1:] == k))) / n_perm
    if n_p == 0: return None
    dord = (obs_s - gp_s) / n_p
    oe = {k: (eq_obs[k] / eq_exp[k] if eq_exp[k] > 0 else float("nan")) for k in range(1, 7)}
    return {"n_prot": len(prots), "n_pairs": n_p, "dord": dord, "oe": oe}

rng = np.random.default_rng(13404)
species = [
    ("E. coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B. subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("M. jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
]

print("=== LS-3: Prokaryotic Glycine Delta_r_ord — Transmembrane (KD19>=1.6) vs Soluble (KD19<1.6) ===")
for name, path in species:
    prots = load_prots(path, 2500)
    tm = [p for p in prots if max_kd19(p) >= 1.6]
    sol = [p for p in prots if max_kd19(p) < 1.6]
    # Strict soluble: KD19 < 1.0
    sol_strict = [p for p in prots if max_kd19(p) < 1.0]
    print(f"\n-- {name} (total={len(prots)}, TM={len(tm)}, Soluble={len(sol)}, StrictSol={len(sol_strict)}) --")
    for lab, sub in [("ALL", prots), ("TM (KD>=1.6)", tm), ("Soluble (KD<1.6)", sol), ("StrictSol (<1.0)", sol_strict)]:
        st = gly_ord_stats(sub, rng)
        oes = " ".join(f"k={k}:{st['oe'][k]:.2f}" for k in [1,2,3,4,5])
        print(f"  {lab:18s} | Np={st['n_prot']:4d} | pairs={st['n_pairs']:6d} | d_ord={st['dord']:+.5f} | (k,k) O/E: {oes}")
