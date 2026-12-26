import math, numpy as np

# LS-1 (Cycle 135): H45.22 — Structural Origin of Soluble Prokaryotic Glycine Δr_ord & (4,4) O/E = 1.62
#   1. Leave-top-k%-proteins-out sweep (k = 1%, 2%, 5%, 10%) in StrictSol & Soluble across 3 prokaryotes
#   2. Top 10 contributing StrictSol proteins (headers & motifs)
#   3. Full 20-amino-acid StrictSol Δr_ord spectrum in E. coli, B. subtilis, M. jannaschii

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

def load_prots_with_hdr(path, max_n=2500):
    prots = []; hdr = ""; seq = []
    with open(path) as f:
        for line in f:
            if line.startswith(">"):
                if seq:
                    s = "".join(seq).upper()
                    aa = "".join(CODON.get(s[i:i+3], "") for i in range(0, len(s)-2, 3)).split("*")[0]
                    if len(aa) >= 100: prots.append((hdr, aa))
                    seq = []
                    if len(prots) >= max_n: break
                hdr = line[1:].strip()
            else:
                seq.append(line.strip())
    if seq and len(prots) < max_n:
        s = "".join(seq).upper()
        aa = "".join(CODON.get(s[i:i+3], "") for i in range(0, len(s)-2, 3)).split("*")[0]
        if len(aa) >= 100: prots.append((hdr, aa))
    return prots

def max_kd19(seq):
    vals = [KD.get(c, 0.0) for c in seq]
    if len(vals) < 19: return -10.0
    cs = np.cumsum([0.0] + vals)
    return float(np.max((cs[19:] - cs[:-19]) / 19.0))

def per_protein_aa_stats(prots, aa_char, rng, n_perm=30):
    rows = []
    for hdr, seq in prots:
        idx = [i for i, ch in enumerate(seq) if ch == aa_char]
        if len(idx) < 6: continue
        g = np.diff(idx)
        r = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
        obs_s = float(np.sum(r))
        gp_s = 0.0
        eq4_obs = int(np.sum((g[:-1] == 4) & (g[1:] == 4)))
        eq3_obs = int(np.sum((g[:-1] == 3) & (g[1:] == 3)))
        eq4_exp = 0.0; eq3_exp = 0.0
        for _ in range(n_perm):
            gp = rng.permutation(g)
            rp = np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])
            gp_s += float(np.sum(rp)) / n_perm
            eq4_exp += float(np.sum((gp[:-1] == 4) & (gp[1:] == 4))) / n_perm
            eq3_exp += float(np.sum((gp[:-1] == 3) & (gp[1:] == 3))) / n_perm
        rows.append({
            "hdr": hdr, "len": len(seq), "n_pairs": len(r),
            "diff": obs_s - gp_s, "dord": (obs_s - gp_s) / len(r),
            "eq4_obs": eq4_obs, "eq4_exp": eq4_exp,
            "eq3_obs": eq3_obs, "eq3_exp": eq3_exp,
        })
    return rows

def agg(rows):
    n_p = sum(x["n_pairs"] for x in rows)
    diff = sum(x["diff"] for x in rows)
    e4o = sum(x["eq4_obs"] for x in rows); e4e = sum(x["eq4_exp"] for x in rows)
    e3o = sum(x["eq3_obs"] for x in rows); e3e = sum(x["eq3_exp"] for x in rows)
    return diff / n_p if n_p else 0.0, n_p, (e4o / e4e if e4e > 0 else float("nan")), (e3o / e3e if e3e > 0 else float("nan")), e4o

rng = np.random.default_rng(13502)
species = [
    ("E. coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B. subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("M. jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
]

print("=== LS-1: Leave-Top-k%-Out Test for Soluble Glycine Delta_r_ord & (4,4) O/E ===")
for name, path in species:
    prots = load_prots_with_hdr(path, 2500)
    strict = [p for p in prots if max_kd19(p[1]) < 1.0]
    sol = [p for p in prots if max_kd19(p[1]) < 1.6]
    print(f"\n--- {name} (StrictSol={len(strict)}, Soluble={len(sol)}) ---")
    for lab, subset in [("StrictSol", strict), ("Soluble", sol)]:
        rows = per_protein_aa_stats(subset, "G", rng, n_perm=30)
        d0, np0, oe4_0, oe3_0, e4o_0 = agg(rows)
        # Also compute median per-protein dord and fraction > 0!
        dords = np.array([x["dord"] for x in rows])
        frac_pos = float(np.mean(dords > 0))
        med = float(np.median(dords))
        print(f"  {lab:10s} ALL (N={len(rows):4d}, pairs={np0:6d}): d_ord={d0:+.5f} | (4,4)O/E={oe4_0:.2f} (n={e4o_0}) | (3,3)O/E={oe3_0:.2f} | med={med:+.5f} | frac>0={frac_pos:.3f}")
        # Sort by diff descending (positive contributors) and drop top k%
        rows_sorted = sorted(rows, key=lambda x: x["diff"], reverse=True)
        for kpct in [1, 2, 5, 10]:
            drop = max(1, int(round(len(rows_sorted) * kpct / 100.0)))
            rem = rows_sorted[drop:]
            dk, npk, oe4_k, oe3_k, e4o_k = agg(rem)
            print(f"    drop top {kpct:2d}% ({drop:3d} prots): d_ord={dk:+.5f} ({100*dk/d0 if d0 else 0:5.1f}% left) | (4,4)O/E={oe4_k:.2f} (n={e4o_k}) | (3,3)O/E={oe3_k:.2f}")
        # Also symmetric trimmed (drop top k% AND bottom k% by diff) to check unbiased bulk!
        for kpct in [2, 5]:
            drop = max(1, int(round(len(rows_sorted) * kpct / 100.0)))
            rem = rows_sorted[drop:-drop]
            dk, npk, oe4_k, oe3_k, e4o_k = agg(rem)
            print(f"    SYM trim {kpct:2d}% ({drop:3d} each): d_ord={dk:+.5f} ({100*dk/d0 if d0 else 0:5.1f}% left) | (4,4)O/E={oe4_k:.2f} (n={e4o_k}) | (3,3)O/E={oe3_k:.2f}")
        if lab == "StrictSol":
            print("    Top 8 StrictSol Glycine contributors:")
            for r in rows_sorted[:8]:
                print(f"      diff={r['diff']:+6.2f} pairs={r['n_pairs']:3d} dord={r['dord']:+.4f} (4,4)={r['eq4_obs']:2d}/{r['eq4_exp']:.1f} | {r['hdr'][:95]}")

print("\n=== LS-1b: Full 20-AA StrictSol Delta_r_ord Spectrum ===")
AAS = "ACDEFGHIKLMNPQRSTVWY"
for name, path in species:
    prots = load_prots_with_hdr(path, 2500)
    strict = [p for p in prots if max_kd19(p[1]) < 1.0]
    res = []
    for aa in AAS:
        rows = per_protein_aa_stats(strict, aa, rng, n_perm=15)
        d, n_p, oe4, oe3, e4o = agg(rows)
        res.append((aa, d, n_p, oe4, oe3))
    res.sort(key=lambda x: x[1], reverse=True)
    print(f"\n--- {name} StrictSol 20-AA ranked by Delta_r_ord ---")
    top_str = ", ".join(f"{a}:{d:+.4f}(4,4={o4:.2f})" for a,d,n,o4,o3 in res[:7])
    bot_str = ", ".join(f"{a}:{d:+.4f}" for a,d,n,o4,o3 in res[-5:])
    print(f"  TOP 7: {top_str}")
    print(f"  BOT 5: {bot_str}")
