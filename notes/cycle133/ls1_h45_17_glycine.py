import math
import numpy as np

# =========================================================================
# LS-1 (Cycle 133): H45.17 — The Glycine +6σ Repulsion Paradox
# Decompose Delta_r = Delta_r_marginal (gap-shape/tail) + Delta_r_order (gap-autocorr)
# =========================================================================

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

def load_prots(path, max_n=2000):
    prots, seq = [], []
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
                        if c in AA_TO_IDX: aa.append(c)
                    if len(aa) >= 100:
                        prots.append(np.fromiter((AA_TO_IDX[c] for c in aa), dtype=np.int8, count=len(aa)))
                        if len(prots) >= max_n: break
                seq = []
            else:
                seq.append(line)
    return prots

rng = np.random.default_rng(13303)

# Aggregate across all 7 species (and keep per-species for G, I, L, D, P, K, R)
agg = {a: {"dr_tot": [], "dr_marg": [], "dr_ord": [], "rho1": [], "cv_rat": [], "tail2_rat": [], "oe": np.zeros(16)} for a in range(20)}

print("=== LS-1: Per-Species Decomposition for Glycine (G) ===")
for sp, path in SPECIES:
    prots = load_prots(path, max_n=1500)
    for a in range(20):
        r_obs_list, r_gperm_list, r_sperm_list = [], [], []
        g1_all, g2_all = [], []
        g_obs_all, g_sperm_all = [], []
        obs_hist = np.zeros(16, dtype=np.float64)
        nul_hist = np.zeros(16, dtype=np.float64)
        for arr in prots:
            pos = np.flatnonzero(arr == a)
            if len(pos) < 5: continue
            g = np.diff(pos)
            r_obs_list.append(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:]))
            g1_all.append(g[:-1]); g2_all.append(g[1:])
            g_obs_all.append(g)
            # Gap permutation (preserves exact marginal P(g), kills consecutive correlation)
            gp = rng.permutation(g)
            r_gperm_list.append(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))
            # Sequence permutation (null geometric-like gaps)
            ppos = np.sort(rng.choice(len(arr), size=len(pos), replace=False))
            gs = np.diff(ppos)
            r_sperm_list.append(np.minimum(gs[:-1], gs[1:]) / np.maximum(gs[:-1], gs[1:]))
            g_sperm_all.append(gs)
            for v in g:
                if 1 <= v <= 15: obs_hist[v] += 1
            for v in gs:
                if 1 <= v <= 15: nul_hist[v] += 1
        if not r_obs_list: continue
        ro = float(np.mean(np.concatenate(r_obs_list)))
        rg = float(np.mean(np.concatenate(r_gperm_list)))
        rs = float(np.mean(np.concatenate(r_sperm_list)))
        dr_tot = ro - rs
        dr_marg = rg - rs
        dr_ord = ro - rg
        g1v = np.concatenate(g1_all); g2v = np.concatenate(g2_all)
        rho1 = float(np.corrcoef(g1v, g2v)[0, 1])
        go = np.concatenate(g_obs_all); gs = np.concatenate(g_sperm_all)
        cv_o = float(np.std(go) / np.mean(go))
        cv_s = float(np.std(gs) / np.mean(gs))
        mu_o = float(np.mean(go)); mu_s = float(np.mean(gs))
        t2_o = float(np.mean(go > 2.0 * mu_o))
        t2_s = float(np.mean(gs > 2.0 * mu_s))
        agg[a]["dr_tot"].append(dr_tot)
        agg[a]["dr_marg"].append(dr_marg)
        agg[a]["dr_ord"].append(dr_ord)
        agg[a]["rho1"].append(rho1)
        agg[a]["cv_rat"].append(cv_o / cv_s)
        agg[a]["tail2_rat"].append(t2_o / t2_s)
        oe = np.where(nul_hist > 0, obs_hist / nul_hist, 1.0)
        agg[a]["oe"] += oe / len(SPECIES)
        if AAS[a] == "G":
            print(f"  {sp:<13} | dr_tot={dr_tot:+.5f} = marg({dr_marg:+.5f}) + ord({dr_ord:+.5f}) | rho1={rho1:+.4f} | CV/CV0={cv_o/cv_s:.4f} | P(g>2u)/P0={t2_o/t2_s:.4f} | O/E(1..6)={np.round(oe[1:7],3)}")

print("\n=== LS-1: All 20 AAs Mean Across 7 Proteomes (3 Domains of Life) ===")
print(f"  {'AA':<3} | {'dr_tot':>8} | {'dr_marg':>8} | {'dr_ord':>8} | {'rho1':>7} | {'CV/CV0':>7} | {'T2/T20':>7} | O/E(g=1..5)")
rows = []
for a in range(20):
    d = agg[a]
    rows.append((np.mean(d["dr_tot"]), AAS[a], np.mean(d["dr_marg"]), np.mean(d["dr_ord"]), np.mean(d["rho1"]), np.mean(d["cv_rat"]), np.mean(d["tail2_rat"]), d["oe"][1:6]))
rows.sort(reverse=True)
for dr_t, aa, dr_m, dr_o, rho1, cvr, t2r, oe5 in rows:
    oe_s = " ".join(f"{x:.2f}" for x in oe5)
    print(f"  {aa:<3} | {dr_t:+.5f} | {dr_m:+.5f} | {dr_o:+.5f} | {rho1:+.4f} | {cvr:7.4f} | {t2r:7.4f} | {oe_s}")

print("\n=== LS-1: Glycine O/E(g) for g=1..15 (7-Species Mean) ===")
g_oe = agg[AA_TO_IDX["G"]]["oe"]
for g_val in range(1, 16):
    print(f"  g={g_val:2d}: O/E={g_oe[g_val]:.4f}")
