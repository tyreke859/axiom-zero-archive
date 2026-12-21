#!/usr/bin/env python3
"""FU-1 (H45.6 full follow-up): 3-1 junction-dinucleotide-preserving synonymous shuffle
and cross-kingdom test across Bacteria, Archaea, and Eukarya."""
import math, time, random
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

ORGANISMS = [
    ("E. coli K-12 (Bacteria, Gram-)", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna", False),
    ("B. subtilis 168 (Bacteria, Gram+)", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna", False),
    ("M. jannaschii (Archaea, low-GC)", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna", False),
    ("H. volcanii (Archaea, high-GC)", "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna", False),
    ("S. cerevisiae S288C (Eukarya, yeast)", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna", False),
    ("H. sapiens CCDS (Eukarya, human)", "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna", True),
]

def load_cds(path, max_genes=None):
    raw = []
    chunks = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if chunks:
                    raw.append("".join(chunks).upper())
                chunks = []
            else:
                chunks.append(line)
        if chunks:
            raw.append("".join(chunks).upper())
    clean_int = []
    gc_n = 0; tot_n = 0
    for g in raw:
        if len(g) % 3 != 0 or len(g) < 150:
            continue
        cods = [g[i:i+3] for i in range(0, len(g), 3)]
        body = cods[1:-1]
        if any(c not in GENETIC_CODE or GENETIC_CODE[c] == '*' for c in body):
            continue
        if len(body) >= 60:
            clean_int.append(body[30:-10])
        gc_n += g.count('G') + g.count('C')
        tot_n += len(g)
    if max_genes and len(clean_int) > max_genes:
        rng_sub = np.random.default_rng(42)
        idx = rng_sub.choice(len(clean_int), size=max_genes, replace=False)
        clean_int = [clean_int[i] for i in sorted(idx)]
    return clean_int, gc_n / max(1, tot_n)

def metrics_flat(flat, valid1, valid2, rank_arr, log_rank_arr, tier_arr):
    lr = log_rank_arr[flat]
    dx = lr[1:] - lr[:-1]
    dx1 = dx[valid1]
    pos = int((dx1 > 0).sum())
    neg = int((dx1 < 0).sum())
    nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    zS = S / (0.5 / math.sqrt(nz))
    d0 = dx[:-1][valid2]
    d1 = dx[1:][valid2]
    tr = np.sign(d0) * d1 - d0 * np.sign(d1)
    tau = float(tr.mean())
    zT = tau / math.sqrt(max(1e-18, float(tr.var())) / len(tr))
    t = tier_arr[flat]
    pair = t[:-1][valid1] * 3 + t[1:][valid1]
    bc = np.bincount(pair, minlength=9)
    J10 = int(bc[3] - bc[1])
    J02 = int(bc[2] - bc[6])
    J21 = int(bc[7] - bc[5])
    zJ = J10 / math.sqrt(max(1, int(bc[3] + bc[1])))
    return dict(S=S, zS=zS, tau=tau, zT=zT, J10=J10, J02=J02, J21=J21, zJ=zJ, nz=nz)

def run_organism(name, path, is_human):
    t0 = time.time()
    max_g = 5000 if is_human else None
    clean_int, gc = load_cds(path, max_genes=max_g)
    cod_cnt = Counter(c for g in clean_int for c in g)
    cods_sorted = [c for c, _ in sorted(cod_cnt.items(), key=lambda kv: (-kv[1], kv[0]))]
    c2i = {c: i for i, c in enumerate(cods_sorted)}
    K = len(cods_sorted)
    rank_arr = np.arange(1, K + 1, dtype=np.int64)
    log_rank_arr = np.log(rank_arr.astype(np.float64))
    tier_arr = np.where(rank_arr <= 5, 0, np.where(rank_arr <= 25, 1, 2)).astype(np.int64)
    aa_of = [GENETIC_CODE[c] for c in cods_sorted]
    b1_of = [c[0] for c in cods_sorted]
    b3_of = [c[2] for c in cods_sorted]

    lengths = [len(g) for g in clean_int]
    total_N = sum(lengths)
    flat = np.empty(total_N, dtype=np.int32)
    valid1 = np.ones(total_N - 1, dtype=bool)
    valid2 = np.ones(total_N - 2, dtype=bool)
    offsets = []
    pos = 0
    for g in clean_int:
        L = len(g)
        offsets.append((pos, pos + L))
        flat[pos:pos+L] = [c2i[c] for c in g]
        if pos + L < total_N:
            valid1[pos + L - 1] = False
            if pos + L - 2 >= 0:
                valid2[pos + L - 2] = False
            if pos + L - 1 < total_N - 2:
                valid2[pos + L - 1] = False
        pos += L

    obs = metrics_flat(flat, valid1, valid2, rank_arr, log_rank_arr, tier_arr)

    gene_S = []
    for a, b in offsets:
        dx = np.diff(log_rank_arr[flat[a:b]])
        p = int((dx > 0).sum()); n = int((dx < 0).sum())
        if p + n > 0:
            gene_S.append((p - n) / (2.0 * (p + n)))
    t_g, p_g = stats.ttest_1samp(gene_S, 0.0)

    aa_bkts = []
    dn_bkts = []
    movable = 0
    for a, b in offsets:
        g = flat[a:b]
        L = b - a
        b_aa = defaultdict(list)
        b_dn = defaultdict(list)
        for k in range(L):
            ci = int(g[k])
            b_aa[aa_of[ci]].append(a + k)
            if k < L - 1:
                nxt = int(g[k + 1])
                b_dn[(aa_of[ci], b1_of[ci], b1_of[nxt])].append(a + k)
        for v in b_aa.values():
            if len(v) > 1 and len(set(flat[v].tolist())) > 1:
                aa_bkts.append(v)
        for v in b_dn.values():
            if len(v) > 1 and len(set(flat[v].tolist())) > 1:
                dn_bkts.append(v)
                movable += len(v)

    py_rng = random.Random(127)
    N_PERM = 30
    flat_list = flat.tolist()

    def run_null(bkts):
        S_vals, J_vals, T_vals = [], [], []
        for _ in range(N_PERM):
            arr = flat_list[:]
            for idxs in bkts:
                vals = [arr[i] for i in idxs]
                py_rng.shuffle(vals)
                for i, val in zip(idxs, vals):
                    arr[i] = val
            m = metrics_flat(np.array(arr, dtype=np.int32), valid1, valid2, rank_arr, log_rank_arr, tier_arr)
            S_vals.append(m["S"]); J_vals.append(m["J10"]); T_vals.append(m["tau"])
        return (np.mean(S_vals), np.std(S_vals, ddof=1),
                np.mean(J_vals), np.std(J_vals, ddof=1),
                np.mean(T_vals), np.std(T_vals, ddof=1))

    s_aa_m, s_aa_sd, j_aa_m, j_aa_sd, t_aa_m, t_aa_sd = run_null(aa_bkts)
    s_dn_m, s_dn_sd, j_dn_m, j_dn_sd, t_dn_m, t_dn_sd = run_null(dn_bkts)

    zS_aa = (obs["S"] - s_aa_m) / max(1e-12, s_aa_sd)
    zJ_aa = (obs["J10"] - j_aa_m) / max(1e-12, j_aa_sd)
    zT_aa = (obs["tau"] - t_aa_m) / max(1e-12, t_aa_sd)
    zS_dn = (obs["S"] - s_dn_m) / max(1e-12, s_dn_sd)
    zJ_dn = (obs["J10"] - j_dn_m) / max(1e-12, j_dn_sd)
    zT_dn = (obs["tau"] - t_dn_m) / max(1e-12, t_dn_sd)

    # Verify exact 3-1 dinucleotide preservation on 200 genes
    def d31(arr):
        c = Counter()
        for a, b in offsets[:200]:
            for k in range(a, b - 1):
                c[(b3_of[arr[k]], b1_of[arr[k+1]])] += 1
        return c
    arr_chk = flat_list[:]
    lim = offsets[min(199, len(offsets)-1)][1]
    for idxs in dn_bkts:
        if idxs[0] < lim:
            vals = [arr_chk[i] for i in idxs]
            py_rng.shuffle(vals)
            for i, val in zip(idxs, vals):
                arr_chk[i] = val
    d_obs = d31(flat_list)
    exact_ok = (d_obs == d31(arr_chk))
    tot_j = sum(d_obs.values())
    b3_c = sum(v for (x, y), v in d_obs.items() if x == 'C') / tot_j
    b1_g = sum(v for (x, y), v in d_obs.items() if y == 'G') / tot_j
    cpg_oe = (d_obs[('C','G')] / tot_j) / max(1e-12, b3_c * b1_g)

    # Top-20% vs Bottom-20% optimal-codon genes
    opt_fracs = np.array([(rank_arr[flat[a:b]] <= 15).mean() for a, b in offsets])
    q80, q20 = np.quantile(opt_fracs, [0.8, 0.2])
    def subset_S(mask_fn):
        pos_c = neg_c = 0
        for idx_g, (a, b) in enumerate(offsets):
            if mask_fn(opt_fracs[idx_g]):
                dx = np.diff(log_rank_arr[flat[a:b]])
                pos_c += int((dx > 0).sum()); neg_c += int((dx < 0).sum())
        nz_c = pos_c + neg_c
        S_c = (pos_c - neg_c) / (2.0 * nz_c)
        return S_c, S_c / (0.5 / math.sqrt(nz_c)), nz_c
    hi_S, hi_z, _ = subset_S(lambda f: f >= q80)
    lo_S, lo_z, _ = subset_S(lambda f: f <= q20)

    # Frame +1 control
    f1_chunks = []
    f1_lens = []
    for g in clean_int:
        s = "".join(g)
        c1 = [c2i[s[i:i+3]] for i in range(1, len(s) - 3, 3) if s[i:i+3] in c2i]
        if len(c1) >= 15:
            f1_chunks.extend(c1); f1_lens.append(len(c1))
    f1_flat = np.array(f1_chunks, dtype=np.int32)
    f1_v1 = np.ones(len(f1_flat) - 1, dtype=bool)
    f1_v2 = np.ones(len(f1_flat) - 2, dtype=bool)
    p0 = 0
    for L in f1_lens:
        if p0 + L < len(f1_flat):
            f1_v1[p0 + L - 1] = False
            if p0 + L - 2 >= 0: f1_v2[p0 + L - 2] = False
            if p0 + L - 1 < len(f1_flat) - 2: f1_v2[p0 + L - 1] = False
        p0 += L
    f1_cnt = Counter(f1_chunks)
    f1_rank = np.ones(K, dtype=np.int64)
    for rk, (idx, _) in enumerate(sorted(f1_cnt.items(), key=lambda kv: (-kv[1], kv[0])), 1):
        f1_rank[idx] = rk
    f1_lr = np.log(f1_rank.astype(np.float64))
    f1_tr = np.where(f1_rank <= 5, 0, np.where(f1_rank <= 25, 1, 2)).astype(np.int64)
    f1_obs = metrics_flat(f1_flat, f1_v1, f1_v2, f1_rank, f1_lr, f1_tr)

    print(f"=== {name} ===", flush=True)
    print(f"  genes={len(clean_int)}, nz={obs['nz']:,}, GC={gc*100:.1f}%, 3-1 CpG O/E={cpg_oe:.3f}, movable={movable/total_N*100:.1f}%, exact_31={exact_ok} ({time.time()-t0:.1f}s)", flush=True)
    print(f"  OBS:      S={obs['S']:+.6f} (z={obs['zS']:+.2f}, gene_t={t_g:+.2f}, p={p_g:.2e}), J10={obs['J10']:+d} (zJ={obs['zJ']:+.2f}), tau={obs['tau']:+.6f} (zT={obs['zT']:+.2f})", flush=True)
    print(f"  SYN NULL: S={s_aa_m:+.6f}+/-{s_aa_sd:.6f} -> zS_syn={zS_aa:+.2f} | J10={j_aa_m:+.1f}+/-{j_aa_sd:.1f} -> zJ_syn={zJ_aa:+.2f} | zT_syn={zT_aa:+.2f}", flush=True)
    print(f"  3-1 NULL: S={s_dn_m:+.6f}+/-{s_dn_sd:.6f} -> zS_31={zS_dn:+.2f}  | J10={j_dn_m:+.1f}+/-{j_dn_sd:.1f} -> zJ_31={zJ_dn:+.2f}  | zT_31={zT_dn:+.2f}", flush=True)
    print(f"  TOP20%:   S_hi={hi_S:+.6f} (z={hi_z:+.2f}) vs BOT20%: S_lo={lo_S:+.6f} (z={lo_z:+.2f})", flush=True)
    print(f"  FRAME+1:  S_f1={f1_obs['S']:+.6f} (z={f1_obs['zS']:+.2f}), J10_f1={f1_obs['J10']:+d} (zJ={f1_obs['zJ']:+.2f})", flush=True)
    print(flush=True)

for name, path, is_h in ORGANISMS:
    run_organism(name, path, is_h)
