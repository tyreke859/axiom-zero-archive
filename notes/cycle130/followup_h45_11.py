import numpy as np
from collections import Counter
import math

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
SYN = {}
for c, a in CODON.items():
    if a != '*':
        SYN.setdefault(a, []).append(c)

# TOP-IDP disorder propensity (Campen et al. 2008)
TOP_IDP = {
    'W':-0.884,'F':-0.697,'Y':-0.510,'I':-0.486,'M':-0.397,'L':-0.326,'V':-0.121,
    'N':0.007,'C':0.020,'T':0.059,'A':0.060,'G':0.166,'R':0.180,'D':0.192,
    'H':0.303,'Q':0.318,'S':0.341,'K':0.586,'E':0.736,'P':0.987
}
# Kyte-Doolittle hydropathy
KD = {'I':4.5,'V':4.2,'L':3.8,'F':2.8,'C':2.5,'M':1.9,'A':1.8,'G':-0.4,'T':-0.7,
      'S':-0.8,'W':-0.9,'Y':-1.3,'P':-1.6,'H':-3.2,'E':-3.5,'Q':-3.5,'D':-3.5,'N':-3.5,'K':-3.9,'R':-4.5}
# Chou-Fasman (1978) alpha-helix & beta-sheet propensities
CF_A = {'E':1.51,'M':1.45,'A':1.42,'L':1.21,'K':1.16,'F':1.13,'Q':1.11,'W':1.08,'I':1.08,'V':1.06,
        'D':1.01,'H':1.00,'R':0.98,'T':0.83,'S':0.77,'C':0.70,'Y':0.69,'N':0.67,'P':0.57,'G':0.57}
CF_B = {'V':1.70,'I':1.60,'Y':1.47,'F':1.38,'W':1.37,'L':1.30,'C':1.19,'T':1.19,'Q':1.10,'M':1.05,
        'R':0.93,'N':0.89,'H':0.87,'A':0.83,'S':0.75,'G':0.75,'K':0.74,'P':0.55,'D':0.54,'E':0.37}
CHG = {a: (1.0 if a in 'KR' else (-1.0 if a in 'DE' else 0.0)) for a in AA_LIST}
VOL = {'G':60.1,'A':88.6,'S':89.0,'C':108.5,'D':111.1,'P':112.7,'N':114.1,'T':116.1,'E':138.4,'V':140.0,
       'Q':143.8,'H':153.2,'M':162.9,'I':166.7,'L':166.7,'K':168.6,'R':173.4,'F':189.9,'Y':193.6,'W':227.8}

SPECIES = [
    ("E.coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("B.theta", "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna"),
    ("M.jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.volcanii", "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna"),
    ("S.cerevisiae", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna"),
    ("H.sapiens", "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
]

TOP_X = ['E', 'G', 'W', 'I', 'T', 'H', 'C', 'D', 'V', 'L']
# Sign convention: log2(PX / XP), so positive means PX > XP (PE>EP, PG>GP, PW>WP), negative means XP > PX (IP>PI, TP>PT, HP>PH, CP>PC)

def load_cds_with_headers(path):
    records = []
    hdr, cur = None, []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if hdr is not None and cur:
                    records.append((hdr, "".join(cur).upper()))
                hdr = line[1:]
                cur = []
            else:
                cur.append(line)
        if hdr is not None and cur:
            records.append((hdr, "".join(cur).upper()))
    out = []
    for h, s in records:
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
        gc = (s.count('G') + s.count('C')) / len(s)
        out.append((h, "".join(aa), codons, gc))
    return out

def compute_cai(records):
    # Identify ribosomal proteins from headers (Sharp & Li 1987 reference set)
    ribo_idx = [k for k, (h, p, cs, gc) in enumerate(records)
                if ('ribosomal' in h.lower() or '30s ' in h.lower() or '50s ' in h.lower() or '40s ' in h.lower() or '60s ' in h.lower())
                and 'modifying' not in h.lower() and 'methyl' not in h.lower() and 'kinase' not in h.lower()]
    use_ribo = len(ribo_idx) >= 20
    if use_ribo:
        ref_codons = Counter()
        for k in ribo_idx:
            for c in records[k][2]:
                ref_codons[c] += 1
        # Sharp-Li relative adaptiveness w_c
        w = {}
        for a, clist in SYN.items():
            if len(clist) == 1:
                w[clist[0]] = 1.0
                continue
            mx = max(ref_codons[c] for c in clist)
            for c in clist:
                w[c] = max(ref_codons[c], 0.5) / max(mx, 0.5)
        cais = []
        for h, p, cs, gc in records:
            vals = [math.log(w[c]) for c in cs if len(SYN[CODON[c]]) > 1]
            cais.append(math.exp(sum(vals)/len(vals)) if vals else 0.0)
        return np.array(cais), f"ribo({len(ribo_idx)})"
    else:
        # Fallback: effective number of codons (ENC-like bias: negative entropy of synonymous usage)
        # Compute per-gene mean RSCU-chi2 or negative syn entropy
        scores = []
        for h, p, cs, gc in records:
            cc = Counter(cs)
            s_bias = 0.0
            n_aa = 0
            for a, clist in SYN.items():
                if len(clist) < 2: continue
                tot = sum(cc[c] for c in clist)
                if tot < 5: continue
                ent = -sum((cc[c]/tot)*math.log(cc[c]/tot) for c in clist if cc[c] > 0)
                s_bias += (math.log(len(clist)) - ent) / math.log(len(clist))
                n_aa += 1
            scores.append(s_bias / n_aa if n_aa > 0 else 0.0)
        return np.array(scores), "syn_bias(no_ribo_hdr)"

def lfc_z(px, xp):
    tot = px + xp
    if tot == 0 or px == 0 or xp == 0:
        return 0.0, 0.0
    lfc = math.log2(px / xp)
    z = (px - xp) / math.sqrt(tot)
    return lfc, z

def diff_z(px1, xp1, px2, xp2):
    # Compare log-odds between group 1 and group 2
    if min(px1, xp1, px2, xp2) < 5:
        return 0.0, 0.0
    l1 = math.log2(px1 / xp1)
    l2 = math.log2(px2 / xp2)
    # delta in natural log odds, SE = sqrt(1/a + 1/b + 1/c + 1/d)
    se_ln = math.sqrt(1/px1 + 1/xp1 + 1/px2 + 1/xp2)
    z = (math.log(px1/xp1) - math.log(px2/xp2)) / se_ln
    return l1 - l2, z

all_19_lfc = {x: [] for x in AA_LIST if x != 'P'}

print("=== FULL FOLLOW-UP OF H45.11 ACROSS 7 PROTEOMES (3 DOMAINS) ===")
# Store summaries across species
t1_codons = {x: [] for x in ['E','G','W','I','T','C']}
t1_gc = {x: [] for x in ['E','G','W','I','T','C']}
t2_nopp = {x: [] for x in TOP_X}
t3_cai = {x: [] for x in TOP_X}
t3_pp_ctrl = []
t4_dis = {x: [] for x in TOP_X}
t4_kd = {x: [] for x in TOP_X}
t5_hel = {x: [] for x in TOP_X}
t5_hyd = {x: [] for x in TOP_X}

for sp, path in SPECIES:
    recs = load_cds_with_headers(path)
    cais, cai_mode = compute_cai(recs)
    # Filter to bulk interior proteins (len >= 150)
    int_idx = [k for k, (h, p, cs, gc) in enumerate(recs) if len(p) >= 150]
    int_cais = cais[int_idx]
    int_gcs = np.array([recs[k][3] for k in int_idx])
    cai_hi = np.percentile(int_cais, 85)
    cai_lo = np.percentile(int_cais, 50)
    gc_q = np.percentile(int_gcs, [25, 50, 75])

    # Counters
    all_px = Counter(); all_xp = Counter()
    nopp_px = Counter(); nopp_xp = Counter()
    cod_px = {pc: Counter() for pc in SYN['P']}
    cod_xp = {pc: Counter() for pc in SYN['P']}
    gc_px = [Counter() for _ in range(4)]
    gc_xp = [Counter() for _ in range(4)]
    cai_hi_px = Counter(); cai_hi_xp = Counter()
    cai_lo_px = Counter(); cai_lo_xp = Counter()
    pp_hi, tot_hi, pp_lo, tot_lo = 0, 0, 0, 0

    # For Tests 4 & 5: collect per-site (X, is_PX, flank_idp, flank_kd, d_alpha, d_hyd)
    site_records = []

    for k_pos, k in enumerate(int_idx):
        h, p, cs, gc = recs[k]
        cai_val = int_cais[k_pos]
        is_hi = cai_val >= cai_hi
        is_lo = cai_val <= cai_lo
        gq = 0 if gc <= gc_q[0] else (1 if gc <= gc_q[1] else (2 if gc <= gc_q[2] else 3))

        sub = p[50:-50]
        sub_c = cs[50:-50]
        L = len(sub)
        if is_hi: tot_hi += L - 1
        if is_lo: tot_lo += L - 1

        # Precompute arrays on full protein p so flanking windows at boundary of [50:-50] have full 15-aa flanks!
        idp_arr = np.array([TOP_IDP[a] for a in p])
        kd_arr = np.array([KD[a] for a in p])
        cfa_arr = np.array([CF_A[a] for a in p])
        nonp_arr = np.array([0.0 if a == 'P' else 1.0 for a in p])

        for j in range(L - 1):
            a, b = sub[j], sub[j+1]
            if a == 'P' and b == 'P':
                if is_hi: pp_hi += 1
                if is_lo: pp_lo += 1
                continue
            if a != 'P' and b != 'P':
                continue
            is_px = (a == 'P')
            x = b if is_px else a
            pc = sub_c[j] if is_px else sub_c[j+1]
            if is_px:
                all_px[x] += 1
                cod_px[pc][x] += 1
                gc_px[gq][x] += 1
                if is_hi: cai_hi_px[x] += 1
                if is_lo: cai_lo_px[x] += 1
            else:
                all_xp[x] += 1
                cod_xp[pc][x] += 1
                gc_xp[gq][x] += 1
                if is_hi: cai_hi_xp[x] += 1
                if is_lo: cai_lo_xp[x] += 1

            # Check PP-adjacent in full protein
            gi = 50 + j
            prev_p = (p[gi-1] == 'P')
            next_p = (p[gi+2] == 'P')
            if not prev_p and not next_p:
                if is_px: nopp_px[x] += 1
                else: nopp_xp[x] += 1

            # Flanking windows (strictly excluding (gi, gi+1) AND excluding P residues!)
            if x in TOP_X:
                # 15 upstream + 15 downstream
                u15_m = nonp_arr[gi-15:gi]
                d15_m = nonp_arr[gi+2:gi+17]
                n15 = u15_m.sum() + d15_m.sum()
                if n15 >= 15:
                    fl_idp = ((idp_arr[gi-15:gi]*u15_m).sum() + (idp_arr[gi+2:gi+17]*d15_m).sum()) / n15
                    fl_kd  = ((kd_arr[gi-15:gi]*u15_m).sum()  + (kd_arr[gi+2:gi+17]*d15_m).sum())  / n15
                else:
                    fl_idp = np.nan; fl_kd = np.nan
                # 10 upstream vs 10 downstream for helix boundary & hydropathy boundary
                u10_m = nonp_arr[gi-10:gi]
                d10_m = nonp_arr[gi+2:gi+12]
                nu10, nd10 = u10_m.sum(), d10_m.sum()
                if nu10 >= 5 and nd10 >= 5:
                    d_alpha = (cfa_arr[gi+2:gi+12]*d10_m).sum()/nd10 - (cfa_arr[gi-10:gi]*u10_m).sum()/nu10
                    d_hyd   = (kd_arr[gi+2:gi+12]*d10_m).sum()/nd10  - (kd_arr[gi-10:gi]*u10_m).sum()/nu10
                else:
                    d_alpha = np.nan; d_hyd = np.nan
                site_records.append((x, is_px, fl_idp, fl_kd, d_alpha, d_hyd))

    # Record all 19 LFCs
    for x in AA_LIST:
        if x != 'P':
            lfc, _ = lfc_z(all_px[x], all_xp[x])
            all_19_lfc[x].append(lfc)

    # PP positive control in CAI
    pp_rate_hi = pp_hi / max(tot_hi, 1) * 1e4
    pp_rate_lo = pp_lo / max(tot_lo, 1) * 1e4
    pp_ratio = pp_rate_hi / pp_rate_lo if pp_rate_lo > 0 else 1.0
    t3_pp_ctrl.append((sp, cai_mode, pp_rate_hi, pp_rate_lo, pp_ratio))

    # Test 1: Codon-pair & GC-quartile sign consistency
    for x in ['E','G','W','I','T','C']:
        overall_sign = 1 if all_px[x] > all_xp[x] else -1
        c_match = sum(1 for pc in SYN['P'] if (cod_px[pc][x] - cod_xp[pc][x]) * overall_sign > 0)
        g_match = sum(1 for q in range(4) if (gc_px[q][x] - gc_xp[q][x]) * overall_sign > 0)
        t1_codons[x].append((sp, c_match, [round(lfc_z(cod_px[pc][x], cod_xp[pc][x])[0], 2) for pc in ['CCT','CCC','CCA','CCG']]))
        t1_gc[x].append((sp, g_match, [round(lfc_z(gc_px[q][x], gc_xp[q][x])[0], 2) for q in range(4)]))

    # Test 2: No-PP retention
    for x in TOP_X:
        l_all, _ = lfc_z(all_px[x], all_xp[x])
        l_no, _  = lfc_z(nopp_px[x], nopp_xp[x])
        t2_nopp[x].append((sp, l_all, l_no))

    # Test 3: CAI hi vs lo
    for x in TOP_X:
        l_hi, _ = lfc_z(cai_hi_px[x], cai_hi_xp[x])
        l_lo, _ = lfc_z(cai_lo_px[x], cai_lo_xp[x])
        dl, zd = diff_z(cai_hi_px[x], cai_hi_xp[x], cai_lo_px[x], cai_lo_xp[x])
        t3_cai[x].append((sp, l_hi, l_lo, dl, zd))

    # Tests 4 & 5: per-site thresholds across all TOP_X sites in this species
    valid_idp = np.array([r[2] for r in site_records if not math.isnan(r[2])])
    valid_kd  = np.array([r[3] for r in site_records if not math.isnan(r[3])])
    valid_da  = np.array([r[4] for r in site_records if not math.isnan(r[4])])
    valid_dh  = np.array([r[5] for r in site_records if not math.isnan(r[5])])
    idp_lo, idp_hi = np.percentile(valid_idp, [30, 70])
    kd_lo, kd_hi   = np.percentile(valid_kd, [30, 70])
    da_lo, da_hi   = np.percentile(valid_da, [25, 75])
    dh_lo, dh_hi   = np.percentile(valid_dh, [25, 75])

    for x in TOP_X:
        # Disorder (top 30% IDP) vs Structured (bottom 30% IDP)
        s_px = sum(1 for r in site_records if r[0]==x and r[1] and r[2] <= idp_lo)
        s_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[2] <= idp_lo)
        d_px = sum(1 for r in site_records if r[0]==x and r[1] and r[2] >= idp_hi)
        d_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[2] >= idp_hi)
        dl, zd = diff_z(s_px, s_xp, d_px, d_xp)
        t4_dis[x].append((sp, lfc_z(s_px, s_xp)[0], lfc_z(d_px, d_xp)[0], dl, zd))

        # Hydrophobic (top 30% KD) vs Hydrophilic (bottom 30% KD)
        h_px = sum(1 for r in site_records if r[0]==x and r[1] and r[3] >= kd_hi)
        h_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[3] >= kd_hi)
        p_px = sum(1 for r in site_records if r[0]==x and r[1] and r[3] <= kd_lo)
        p_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[3] <= kd_lo)
        dlk, zdk = diff_z(h_px, h_xp, p_px, p_xp)
        t4_kd[x].append((sp, lfc_z(h_px, h_xp)[0], lfc_z(p_px, p_xp)[0], dlk, zdk))

        # Helix boundary: N-cap (top 25% d_alpha: coil->helix) vs C-cap (bottom 25% d_alpha: helix->coil)
        nc_px = sum(1 for r in site_records if r[0]==x and r[1] and r[4] >= da_hi)
        nc_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[4] >= da_hi)
        cc_px = sum(1 for r in site_records if r[0]==x and r[1] and r[4] <= da_lo)
        cc_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[4] <= da_lo)
        dlh, zdh = diff_z(nc_px, nc_xp, cc_px, cc_xp)
        t5_hel[x].append((sp, lfc_z(nc_px, nc_xp)[0], lfc_z(cc_px, cc_xp)[0], dlh, zdh))

        # Hydropathy gradient: entering core (top 25% d_hyd) vs exiting core (bottom 25% d_hyd)
        en_px = sum(1 for r in site_records if r[0]==x and r[1] and r[5] >= dh_hi)
        en_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[5] >= dh_hi)
        ex_px = sum(1 for r in site_records if r[0]==x and r[1] and r[5] <= dh_lo)
        ex_xp = sum(1 for r in site_records if r[0]==x and not r[1] and r[5] <= dh_lo)
        dly, zdy = diff_z(en_px, en_xp, ex_px, ex_xp)
        t5_hyd[x].append((sp, lfc_z(en_px, en_xp)[0], lfc_z(ex_px, ex_xp)[0], dly, zdy))

print("\n--- TEST 0: All 19 Amino Acids log2(PX/XP) Across 7 Species (mean, min, max) ---")
rows19 = []
for x, vals in all_19_lfc.items():
    rows19.append((np.mean(vals), x, min(vals), max(vals), sum(v>0 for v in vals), CF_A[x], CF_B[x], KD[x], CHG[x], VOL[x]))
rows19.sort(reverse=True)
print(f"{'X':>2} {'mean_LFC':>9} {'min':>7} {'max':>7} {'pos/7':>5} | {'CF_a':>5} {'CF_b':>5} {'KD':>5} {'Q':>4} {'Vol':>5}")
for m, x, mn, mx, pos, cfa, cfb, kd, q, vol in rows19:
    print(f"{x:>2} {m:>+9.3f} {mn:>+7.3f} {mx:>+7.3f} {pos:>5} | {cfa:>5.2f} {cfb:>5.2f} {kd:>+5.1f} {q:>+4.1f} {vol:>5.1f}")
# Correlations of mean LFC across 19 AAs with physicochemical scales
xs = [r[1] for r in rows19]
ys = np.array([r[0] for r in rows19])
for nm, sc in [("CF_alpha", CF_A), ("CF_beta", CF_B), ("CF_a-b", {a:CF_A[a]-CF_B[a] for a in xs}), ("KD", KD), ("CHG", CHG), ("VOL", VOL), ("TOP_IDP", TOP_IDP)]:
    v = np.array([sc[a] for a in xs])
    r = np.corrcoef(ys, v)[0,1]
    print(f"  corr(mean log2(PX/XP), {nm:<8}) = {r:+.3f}")

print("\n--- TEST 1: Exact Proline Codon (CCT/CCC/CCA/CCG) & Gene-GC Quartile Sign Consistency ---")
for x in ['E','G','W','I','T','C']:
    c_tot = sum(r[1] for r in t1_codons[x])
    g_tot = sum(r[1] for r in t1_gc[x])
    print(f"  P{x}/{x}P: codon sign matches = {c_tot}/28, GC-quartile sign matches = {g_tot}/28")
    for sp, cm, vals in t1_codons[x]:
        if cm < 4:
            print(f"    (codon exception {sp}: {cm}/4 {vals})")

print("\n--- TEST 2: Polyproline Exclusion (All vs Isolated Single-Proline) ---")
for x in TOP_X:
    m_all = np.mean([r[1] for r in t2_nopp[x]])
    m_no  = np.mean([r[2] for r in t2_nopp[x]])
    ret = (m_no / m_all * 100) if abs(m_all) > 1e-6 else 0.0
    print(f"  P{x}/{x}P: mean LFC all={m_all:+.3f}, isolated_noPP={m_no:+.3f} (retained={ret:.1f}%)")

print("\n--- TEST 3: CAI Stratification (Top 15% High-CAI vs Bottom 50% Low-CAI) ---")
print("  Positive control (PP per 10^4 dipeptides):")
for sp, mode, rhi, rlo, rat in t3_pp_ctrl:
    print(f"    {sp:<13} [{mode:<20}]: hi={rhi:5.2f}, lo={rlo:5.2f}, hi/lo={rat:.3f}")
print(f"  {'Pair':<6} {'mean_hi':>8} {'mean_lo':>8} {'mean_d':>8} {'same_dir':>9} | per-species z_diff (E.c B.s B.t M.j H.v S.c H.s)")
for x in TOP_X:
    m_hi = np.mean([r[1] for r in t3_cai[x]])
    m_lo = np.mean([r[2] for r in t3_cai[x]])
    m_d  = np.mean([r[3] for r in t3_cai[x]])
    zs   = [r[4] for r in t3_cai[x]]
    # Check if |LFC| gets STRONGER in high-CAI (sign(m_lo) * d > 0)
    sg = 1 if m_lo >= 0 else -1
    stronger = sum(1 for r in t3_cai[x] if r[3] * sg > 0)
    zstr = " ".join(f"{z:+5.1f}" for z in zs)
    print(f"  P{x}/{x}P {m_hi:>+8.3f} {m_lo:>+8.3f} {m_d:>+8.3f} {stronger:>4}/7 str | {zstr}")

print("\n--- TEST 4: Structured (Bottom 30% TOP-IDP) vs Disordered (Top 30% TOP-IDP) Non-Proline Flanks ---")
print(f"  {'Pair':<6} {'mean_str':>8} {'mean_dis':>8} {'mean_d':>8} {'str>|dis|':>9} | per-species z(str-dis) (E.c B.s B.t M.j H.v S.c H.s)")
for x in TOP_X:
    m_s = np.mean([r[1] for r in t4_dis[x]])
    m_d = np.mean([r[2] for r in t4_dis[x]])
    md  = np.mean([r[3] for r in t4_dis[x]])
    zs  = [r[4] for r in t4_dis[x]]
    stronger = sum(1 for r in t4_dis[x] if abs(r[1]) > abs(r[2]))
    zstr = " ".join(f"{z:+5.1f}" for z in zs)
    print(f"  P{x}/{x}P {m_s:>+8.3f} {m_d:>+8.3f} {md:>+8.3f} {stronger:>4}/7     | {zstr}")

print("\n--- TEST 4b: Hydrophobic (Top 30% KD) vs Hydrophilic (Bottom 30% KD) Non-Proline Flanks ---")
print(f"  {'Pair':<6} {'mean_hyd':>8} {'mean_phi':>8} {'mean_d':>8} {'hyd>|phi|':>9} | per-species z(hyd-phi)")
for x in TOP_X:
    m_s = np.mean([r[1] for r in t4_kd[x]])
    m_d = np.mean([r[2] for r in t4_kd[x]])
    md  = np.mean([r[3] for r in t4_kd[x]])
    zs  = [r[4] for r in t4_kd[x]]
    stronger = sum(1 for r in t4_kd[x] if abs(r[1]) > abs(r[2]))
    zstr = " ".join(f"{z:+5.1f}" for z in zs)
    print(f"  P{x}/{x}P {m_s:>+8.3f} {m_d:>+8.3f} {md:>+8.3f} {stronger:>4}/7     | {zstr}")

print("\n--- TEST 5a: Flanking alpha-Helix Boundary Polarity (N-cap coil->helix vs C-cap helix->coil) ---")
print(f"  {'Pair':<6} {'mean_Nc':>8} {'mean_Cc':>8} {'mean_d':>8} | per-species z(Ncap-Ccap) (E.c B.s B.t M.j H.v S.c H.s)")
for x in TOP_X:
    m_n = np.mean([r[1] for r in t5_hel[x]])
    m_c = np.mean([r[2] for r in t5_hel[x]])
    md  = np.mean([r[3] for r in t5_hel[x]])
    zs  = [r[4] for r in t5_hel[x]]
    zstr = " ".join(f"{z:+5.1f}" for z in zs)
    print(f"  P{x}/{x}P {m_n:>+8.3f} {m_c:>+8.3f} {md:>+8.3f} | {zstr}")

print("\n--- TEST 5b: Flanking Hydropathy Gradient (Enter-Core vs Exit-Core) ---")
print(f"  {'Pair':<6} {'mean_En':>8} {'mean_Ex':>8} {'mean_d':>8} | per-species z(Enter-Exit)")
for x in TOP_X:
    m_n = np.mean([r[1] for r in t5_hyd[x]])
    m_c = np.mean([r[2] for r in t5_hyd[x]])
    md  = np.mean([r[3] for r in t5_hyd[x]])
    zs  = [r[4] for r in t5_hyd[x]]
    zstr = " ".join(f"{z:+5.1f}" for z in zs)
    print(f"  P{x}/{x}P {m_n:>+8.3f} {m_c:>+8.3f} {md:>+8.3f} | {zstr}")
