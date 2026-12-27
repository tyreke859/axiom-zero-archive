import math, numpy as np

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
AA_IDX = {a: i for i, a in enumerate(AAS)}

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
            prots.append(np.array([AA_IDX[x] for x in aa], dtype=np.int8))
    return prots

def compute_dord_all20(prots, seed=138, n_perm=5):
    rng = np.random.default_rng(seed)
    dord = np.zeros(20)
    rho1_log = np.zeros(20)
    g1_frac = np.zeros(20)
    eq_excess = np.zeros(20) # excess of g[i] == g[i+1] over shuffled
    # Additive decomposition of dord by gap pair class:
    # (S,S) both <=5; (S,L)/(L,S) one <=5 one >5; (L,L) both >5
    dec_ss = np.zeros(20); dec_sl = np.zeros(20); dec_ll = np.zeros(20)
    for ai in range(20):
        obs_s = 0.0; perm_s = 0.0; n_p = 0
        ss_o = ss_p = sl_o = sl_p = ll_o = ll_p = 0.0
        eq_o = eq_p = 0.0
        lg1_all, lg2_all = [], []
        n_g1 = 0; n_gtot = 0
        for arr in prots:
            pos = np.flatnonzero(arr == ai)
            if len(pos) < 4: continue
            g = np.diff(pos).astype(np.float64)
            n_g1 += int(np.sum(g == 1)); n_gtot += len(g)
            a, b = g[:-1], g[1:]
            r = np.minimum(a, b) / np.maximum(a, b)
            obs_s += float(np.sum(r))
            n_p += len(r)
            eq_o += float(np.sum(a == b))
            m_ss = (a <= 5) & (b <= 5)
            m_ll = (a > 5) & (b > 5)
            m_sl = (~m_ss) & (~m_ll)
            ss_o += float(np.sum(r[m_ss])); sl_o += float(np.sum(r[m_sl])); ll_o += float(np.sum(r[m_ll]))
            lg = np.log(g)
            lg1_all.append(lg[:-1] - lg.mean())
            lg2_all.append(lg[1:] - lg.mean())
            ps = pss = psl = pll = peq = 0.0
            for _ in range(n_perm):
                gp = rng.permutation(g)
                pa, pb = gp[:-1], gp[1:]
                pr = np.minimum(pa, pb) / np.maximum(pa, pb)
                ps += float(np.sum(pr))
                peq += float(np.sum(pa == pb))
                pm_ss = (pa <= 5) & (pb <= 5)
                pm_ll = (pa > 5) & (pb > 5)
                pm_sl = (~pm_ss) & (~pm_ll)
                pss += float(np.sum(pr[pm_ss])); psl += float(np.sum(pr[pm_sl])); pll += float(np.sum(pr[pm_ll]))
            perm_s += ps / n_perm; eq_p += peq / n_perm
            ss_p += pss / n_perm; sl_p += psl / n_perm; ll_p += pll / n_perm
        dord[ai] = (obs_s - perm_s) / n_p
        dec_ss[ai] = (ss_o - ss_p) / n_p
        dec_sl[ai] = (sl_o - sl_p) / n_p
        dec_ll[ai] = (ll_o - ll_p) / n_p
        eq_excess[ai] = (eq_o - eq_p) / n_p
        g1_frac[ai] = n_g1 / n_gtot if n_gtot else 0.0
        x = np.concatenate(lg1_all); y = np.concatenate(lg2_all)
        rho1_log[ai] = float(np.corrcoef(x, y)[0, 1])
    return dict(dord=dord, rho1=rho1_log, g1_frac=g1_frac, eq_ex=eq_excess, ss=dec_ss, sl=dec_sl, ll=dec_ll)

def generate_markov1_proteome(prots, seed=139):
    rng = np.random.default_rng(seed)
    # Build global 20x20 transition matrix + initial distribution
    T = np.ones((20, 20), dtype=np.float64) * 1e-6
    init = np.ones(20, dtype=np.float64) * 1e-6
    for arr in prots:
        init[arr[0]] += 1.0
        np.add.at(T, (arr[:-1], arr[1:]), 1.0)
    init /= init.sum()
    cdf_init = np.cumsum(init)
    T /= T.sum(axis=1, keepdims=True)
    cdf_T = np.cumsum(T, axis=1)
    syn = []
    for arr in prots:
        L = len(arr)
        out = np.empty(L, dtype=np.int8)
        u = rng.random(L)
        cur = int(np.searchsorted(cdf_init, u[0]))
        if cur >= 20: cur = 19
        out[0] = cur
        for k in range(1, L):
            cur = int(np.searchsorted(cdf_T[cur], u[k]))
            if cur >= 20: cur = 19
            out[k] = cur
        syn.append(out)
    return syn

def generate_local_iid_proteome(prots, seed=140):
    # Shuffle amino acids WITHIN each protein (exact per-protein composition, 0 sequence order)
    rng = np.random.default_rng(seed)
    return [rng.permutation(arr) for arr in prots]

for nm, pth in [
    ("E. coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B. subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("M. jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
]:
    prots = load_proteome(pth)
    obs = compute_dord_all20(prots, seed=138)
    syn_m1 = generate_markov1_proteome(prots, seed=139)
    m1 = compute_dord_all20(syn_m1, seed=141)
    syn_iid = generate_local_iid_proteome(prots, seed=140)
    iid = compute_dord_all20(syn_iid, seed=142)

    r_m1 = float(np.corrcoef(obs['dord'], m1['dord'])[0, 1])
    r_iid = float(np.corrcoef(obs['dord'], iid['dord'])[0, 1])
    r_rho1 = float(np.corrcoef(obs['dord'], obs['rho1'])[0, 1])
    r_eq = float(np.corrcoef(obs['dord'], obs['eq_ex'])[0, 1])
    r_ss = float(np.corrcoef(obs['dord'], obs['ss'])[0, 1])
    r_sl = float(np.corrcoef(obs['dord'], obs['sl'])[0, 1])
    r_ll = float(np.corrcoef(obs['dord'], obs['ll'])[0, 1])
    # Also variance share of additive decomposition: cov(dord, component) / var(dord)
    v = float(np.var(obs['dord']))
    sh_ss = float(np.cov(obs['dord'], obs['ss'], ddof=0)[0,1]) / v
    sh_sl = float(np.cov(obs['dord'], obs['sl'], ddof=0)[0,1]) / v
    sh_ll = float(np.cov(obs['dord'], obs['ll'], ddof=0)[0,1]) / v

    print(f"\n=== {nm} (N_prots={len(prots)}) ===")
    print(f"  Markov-1 synthetic vs obs dord: r = {r_m1:+.4f} (mean|m1|={np.mean(np.abs(m1['dord'])):.5f} vs obs={np.mean(np.abs(obs['dord'])):.5f})")
    print(f"  Per-protein shuffled i.i.d. vs obs: r = {r_iid:+.4f} (mean|iid|={np.mean(np.abs(iid['dord'])):.5f})")
    print(f"  Correlations with obs dord: rho1(log g)={r_rho1:+.4f} | eq_ex(g_i==g_i+1)={r_eq:+.4f}")
    print(f"  Additive gap-pair decomp (SS<=5, SL, LL>5): r = ({r_ss:+.3f}, {r_sl:+.3f}, {r_ll:+.3f}) | var-share = ({sh_ss:+.3f}, {sh_sl:+.3f}, {sh_ll:+.3f})")
    order = np.argsort(obs['dord'])
    print("  AA  |  dord   | m1_dord |  rho1   |  dec_SS |  dec_SL |  dec_LL |  eq_ex")
    for i in list(order[:5]) + list(order[-5:]):
        print(f"   {AAS[i]}  | {obs['dord'][i]:+.5f} | {m1['dord'][i]:+.5f} | {obs['rho1'][i]:+.5f} | {obs['ss'][i]:+.5f} | {obs['sl'][i]:+.5f} | {obs['ll'][i]:+.5f} | {obs['eq_ex'][i]:+.5f}")
