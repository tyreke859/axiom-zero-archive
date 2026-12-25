import os, math
import numpy as np
from itertools import combinations
def mannwhitneyu_greater(x, y):
    # Exact one-sided Mann-Whitney U p-value (small n)
    u_obs = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in x for b in y)
    all_v = list(x) + list(y)
    nx = len(x)
    cnt, ge = 0, 0
    for idx in combinations(range(len(all_v)), nx):
        s_idx = set(idx)
        gx = [all_v[i] for i in idx]
        gy = [all_v[i] for i in range(len(all_v)) if i not in s_idx]
        u = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in gx for b in gy)
        cnt += 1
        if u >= u_obs - 1e-12: ge += 1
    return u_obs, ge / cnt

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
AA_NO_P = [a for a in AA_LIST if a != 'P']
AA_IDX = {a: i for i, a in enumerate(AA_LIST)}
TOP_IDP = {
    'W':-0.884,'F':-0.697,'Y':-0.510,'I':-0.486,'M':-0.397,'L':-0.326,'V':-0.121,
    'N':0.007,'C':0.020,'T':0.059,'A':0.060,'G':0.166,'R':0.180,'D':0.192,
    'H':0.303,'Q':0.318,'S':0.341,'K':0.586,'E':0.736,'P':0.987
}

SPECIES = [
    ("E.coli",       "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis",   "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("B.theta",      "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna"),
    ("M.jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.volcanii",   "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna"),
    ("S.cerevisiae", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna"),
    ("H.sapiens",    "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
]

def load_prots(path):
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
            c = s[i:i+3]
            a = CODON.get(c)
            if a is None or a == '*': ok = False; break
            aa.append(a)
        if ok and len(aa) >= 150:
            # bulk interior [50:-50] as in E167/E168
            prots.append("".join(aa[50:-50]))
    return prots

UNAN8 = ['E', 'W', 'G', 'C', 'H', 'I', 'T', 'L']
CIS_PROM = ['W', 'Y', 'F', 'G']
CIS_DISF = ['I', 'L', 'V', 'D', 'M']

# Storage: spacer k=0..4, per species, per AA
sp_PX = {k: {sp: {a: 0 for a in AA_NO_P} for sp, _ in SPECIES} for k in range(5)}
sp_XP = {k: {sp: {a: 0 for a in AA_NO_P} for sp, _ in SPECIES} for k in range(5)}

# Also globular vs disordered flank spacer decay (k=0..4) using non-Proline TOP_IDP of +-10 window
sp_PX_glob = {k: {sp: {a: 0 for a in UNAN8} for sp, _ in SPECIES} for k in range(5)}
sp_XP_glob = {k: {sp: {a: 0 for a in UNAN8} for sp, _ in SPECIES} for k in range(5)}
sp_PX_dis  = {k: {sp: {a: 0 for a in UNAN8} for sp, _ in SPECIES} for k in range(5)}
sp_XP_dis  = {k: {sp: {a: 0 for a in UNAN8} for sp, _ in SPECIES} for k in range(5)}

# Cysteine-poor (<=2 Cys in whole interior) vs Cysteine-rich (>=8 Cys) test for CP vs PC
cys_test = {}

# Tripeptide cooperativity: X-P-Y vs Y-P-X for key pairs (E, W, G, C, I, T)
# Compare log2(W-P-X / X-P-W) vs additive expectation log2(WP/PW) + log2(PX/XP)
tri_counts = {sp: {} for sp, _ in SPECIES}

for sp, path in SPECIES:
    prots = load_prots(path)
    cp_low, pc_low, cp_hi, pc_hi = 0, 0, 0, 0
    for p in prots:
        L = len(p)
        # Cys count
        nc = p.count('C')
        if nc <= 2:
            cp_low += p.count('CP')
            pc_low += p.count('PC')
        elif nc >= 8:
            cp_hi += p.count('CP')
            pc_hi += p.count('PC')
        # Fast scan of Proline positions
        idp_arr = None
        for idx, ch in enumerate(p):
            if ch != 'P': continue
            # compute non-Proline flank IDP lazily only if needed
            lo = max(0, idx - 10)
            hi = min(L, idx + 11)
            flank = [TOP_IDP[c] for j, c in enumerate(p[lo:hi], lo) if c != 'P' and j != idx]
            f_idp = sum(flank) / len(flank) if flank else 0.0
            is_dis = (f_idp > 0.15)
            is_glob = (f_idp < -0.05)
            for k in range(5):
                step = k + 1
                # P ·_k X
                if idx + step < L:
                    x = p[idx + step]
                    if x != 'P':
                        sp_PX[k][sp][x] += 1
                        if x in UNAN8:
                            if is_dis: sp_PX_dis[k][sp][x] += 1
                            elif is_glob: sp_PX_glob[k][sp][x] += 1
                # X ·_k P
                if idx - step >= 0:
                    x = p[idx - step]
                    if x != 'P':
                        sp_XP[k][sp][x] += 1
                        if x in UNAN8:
                            if is_dis: sp_XP_dis[k][sp][x] += 1
                            elif is_glob: sp_XP_glob[k][sp][x] += 1
            # Tripeptide X-P-Y
            if 0 < idx < L - 1:
                x, y = p[idx - 1], p[idx + 1]
                if x != 'P' and y != 'P':
                    tri_counts[sp][(x, y)] = tri_counts[sp].get((x, y), 0) + 1
    cys_test[sp] = (cp_low, pc_low, cp_hi, pc_hi)

print("=== LS-1: 19-AA log2(PX/XP) at k=0 (adjacent) across 7 species ===")
mean_k0 = {}
for a in AA_NO_P:
    vals = []
    for sp, _ in SPECIES:
        px, xp = sp_PX[0][sp][a], sp_XP[0][sp][a]
        vals.append(math.log2((px + 0.5) / (xp + 0.5)))
    m = float(np.mean(vals))
    sd = float(np.std(vals, ddof=1))
    n_pos = sum(1 for v in vals if v > 0)
    mean_k0[a] = (m, sd, n_pos, vals)

for a, (m, sd, npos, vals) in sorted(mean_k0.items(), key=lambda kv: -kv[1][0]):
    tag = "CIS+" if a in CIS_PROM else ("CIS-" if a in CIS_DISF else "    ")
    print(f"  {a} [{tag}] | mean={m:+.4f} sd={sd:.4f} pos={npos}/7 | " + " ".join(f"{v:+.2f}" for v in vals))

# P-1b: Mann-Whitney test CIS_PROM vs CIS_DISF
prom_vals = [mean_k0[a][0] for a in CIS_PROM]
disf_vals = [mean_k0[a][0] for a in CIS_DISF]
u_stat, p_mw = mannwhitneyu_greater(prom_vals, disf_vals)
print(f"\nP-1b cis-Pro test: CIS_PROM {CIS_PROM} = {[round(v,3) for v in prom_vals]} (mean {np.mean(prom_vals):+.4f})")
print(f"                   CIS_DISF {CIS_DISF} = {[round(v,3) for v in disf_vals]} (mean {np.mean(disf_vals):+.4f})")
print(f"                   Mann-Whitney U={u_stat}, one-sided p={p_mw:.5f}")

print("\n=== P-1a: Spacer Decay |log2(P·_k X / X·_k P)| for k=0..4 (Unanimous Top-8) ===")
print("  AA  |   k=0    |   k=1    |   k=2    |   k=3    |   k=4    | ratio k1/k0 | ratio k2/k0")
ratios_k1, ratios_k2 = [], []
for a in UNAN8:
    ms = []
    for k in range(5):
        vs = [math.log2((sp_PX[k][sp][a]+0.5)/(sp_XP[k][sp][a]+0.5)) for sp, _ in SPECIES]
        ms.append(float(np.mean(vs)))
    r1 = abs(ms[1])/abs(ms[0])
    r2 = abs(ms[2])/abs(ms[0])
    ratios_k1.append(r1); ratios_k2.append(r2)
    print(f"  {a}   | {ms[0]:+8.4f} | {ms[1]:+8.4f} | {ms[2]:+8.4f} | {ms[3]:+8.4f} | {ms[4]:+8.4f} |   {r1:6.3f}    |   {r2:6.3f}")
print(f"  Mean |k1/k0| = {np.mean(ratios_k1):.3f} (collapse {(1-np.mean(ratios_k1))*100:.1f}%), Mean |k2/k0| = {np.mean(ratios_k2):.3f}")

print("\n=== P-1a Split: Globular vs Disordered Flank Spacer Decay (mean signed log2 across 7 species) ===")
for grp, dPX, dXP in [("Globular (IDP<-0.05)", sp_PX_glob, sp_XP_glob), ("Disordered (IDP>0.15)", sp_PX_dis, sp_XP_dis)]:
    print(f"  {grp}:")
    for a in ['E', 'W', 'G', 'C', 'I', 'T']:
        ms = [float(np.mean([math.log2((dPX[k][sp][a]+0.5)/(dXP[k][sp][a]+0.5)) for sp, _ in SPECIES])) for k in range(5)]
        print(f"    {a}: k0={ms[0]:+.3f}  k1={ms[1]:+.3f}  k2={ms[2]:+.3f}  k3={ms[3]:+.3f}  k4={ms[4]:+.3f}")

print("\n=== P-1b Cysteine-Poor (<=2 Cys) vs Cysteine-Rich (>=8 Cys) Control for CP vs PC ===")
for sp, (cpl, pcl, cph, pch) in cys_test.items():
    rl = math.log2((pcl+0.5)/(cpl+0.5))
    rh = math.log2((pch+0.5)/(cph+0.5))
    zl = (pcl - cpl)/math.sqrt(pcl + cpl) if (pcl+cpl)>0 else 0
    zh = (pch - cph)/math.sqrt(pch + cph) if (pch+cph)>0 else 0
    print(f"  {sp:<13} | <=2 Cys: PC={pcl:5d} CP={cpl:5d} log2(PC/CP)={rl:+.3f} (z={zl:+6.2f}) | >=8 Cys: PC={pch:5d} CP={cph:5d} log2(PC/CP)={rh:+.3f} (z={zh:+6.2f})")

print("\n=== P-1c Tripeptide Additivity Check: log2(X-P-Y / Y-P-X) vs [log2(XP/PX) + log2(PY/YP)] ===")
# Pool counts across all 7 species for high-N pairs
obs_tri, pred_tri, labels = [], [], []
pool_px = {a: sum(sp_PX[0][sp][a] for sp, _ in SPECIES) for a in AA_NO_P}
pool_xp = {a: sum(sp_XP[0][sp][a] for sp, _ in SPECIES) for a in AA_NO_P}
pool_tri = {}
for sp, _ in SPECIES:
    for k, v in tri_counts[sp].items():
        pool_tri[k] = pool_tri.get(k, 0) + v
for i, x in enumerate(AA_NO_P):
    for y in AA_NO_P[i+1:]:
        cxy = pool_tri.get((x, y), 0)
        cyx = pool_tri.get((y, x), 0)
        if cxy + cyx < 200: continue
        obs = math.log2((cxy + 0.5) / (cyx + 0.5))
        # Independent expectation: P(X-P-Y)/P(Y-P-X) = [P(XP)/P(PX)] * [P(PY)/P(YP)]
        pred = math.log2(pool_xp[x]/pool_px[x]) + math.log2(pool_px[y]/pool_xp[y])
        obs_tri.append(obs); pred_tri.append(pred); labels.append(f"{x}P{y}")
obs_tri = np.array(obs_tri); pred_tri = np.array(pred_tri)
r_corr = float(np.corrcoef(obs_tri, pred_tri)[0, 1])
slope = float(np.polyfit(pred_tri, obs_tri, 1)[0])
resid = obs_tri - pred_tri
print(f"  N_pairs={len(obs_tri)} (count>=200): r(obs, additive_pred) = {r_corr:.4f}, OLS slope = {slope:.4f}, RMSE = {np.sqrt(np.mean(resid**2)):.4f}")
top_dev = np.argsort(-np.abs(resid))[:10]
print("  Largest non-additive tripeptide residuals (obs - additive_pred):")
for idx in top_dev:
    print(f"    {labels[idx]}: obs={obs_tri[idx]:+.3f}, pred={pred_tri[idx]:+.3f}, resid={resid[idx]:+.3f}")
