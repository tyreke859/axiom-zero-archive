import math, re, numpy as np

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

def load_ecoli_prots(path):
    seqs = []; cur = []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line: continue
            if line.startswith(">"):
                if cur: seqs.append("".join(cur)); cur = []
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

def analyze_symbol_gaps(seqs, symbols, label, seed=139):
    rng = np.random.default_rng(seed)
    # Build Markov-1 transition matrix across seqs
    sym_idx = {s: i for i, s in enumerate(symbols)}
    K = len(symbols)
    trans = np.zeros((K, K), dtype=np.float64)
    init = np.zeros(K, dtype=np.float64)
    for seq in seqs:
        idxs = [sym_idx[c] for c in seq if c in sym_idx]
        if len(idxs) < 2: continue
        init[idxs[0]] += 1
        for a, b in zip(idxs[:-1], idxs[1:]):
            trans[a, b] += 1
    init /= init.sum()
    row_sums = trans.sum(axis=1, keepdims=True)
    P = np.divide(trans, row_sums, out=np.full_like(trans, 1.0/K), where=row_sums > 0)
    cdf_P = np.cumsum(P, axis=1)
    cdf_init = np.cumsum(init)

    # Generate matched Markov-1 synthetic sequences (same lengths)
    m1_seqs = []
    for seq in seqs:
        L = len(seq)
        cur = int(np.searchsorted(cdf_init, rng.random()))
        out = [symbols[cur]]
        us = rng.random(L - 1)
        for u in us:
            cur = int(np.searchsorted(cdf_P[cur], u))
            if cur >= K: cur = K - 1
            out.append(symbols[cur])
        m1_seqs.append("".join(out))

    def stats_for(seq_list):
        res = {}
        for s in symbols:
            # Pool gaps within sequences (never crossing sequence boundaries)
            c123 = c321 = c132 = c231 = c213 = c312 = 0
            r_num = 0.0; r_den = 0
            all_g = []
            ss_adj = 0; ss_tot = 0; s_cnt = 0; g_cnt = 0
            for seq in seq_list:
                pos = [i for i, c in enumerate(seq) if c == s]
                if len(pos) < 3: continue
                g = np.diff(pos)
                all_g.append(g)
                r_num += float(np.sum(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])))
                r_den += len(g) - 1
                sh = g <= 5
                ss_adj += int(np.sum(sh[:-1] & sh[1:]))
                ss_tot += len(g) - 1
                s_cnt += int(np.sum(sh)); g_cnt += len(g)
                if len(g) >= 3:
                    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
                    c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
                    c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
                    c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
            if r_den < 50: continue
            gcat = np.concatenate(all_g)
            r_obs = r_num / r_den
            # Permutation null r_gp
            pa = 0.0
            for _ in range(10):
                gp = rng.permutation(gcat)
                pa += float(np.mean(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:])))
            r_gp = pa / 10.0
            pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
            zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
            chi2 = zm*zm + zp*zp + zt*zt
            p_s = s_cnt / g_cnt
            ex_ss = (ss_adj / ss_tot) - (p_s * p_s)
            res[s] = dict(n=len(gcat), dmarg=r_gp-R_EXP, dord=r_obs-r_gp, chi2=chi2, zm=zm, zp=zp, zt=zt, ex_ss=ex_ss)
        return res

    obs = stats_for(seqs)
    m1  = stats_for(m1_seqs)
    common = [s for s in symbols if s in obs and s in m1]
    d_obs = np.array([obs[s]['dord'] for s in common])
    d_m1  = np.array([m1[s]['dord'] for s in common])
    ex_ss = np.array([obs[s]['ex_ss'] for s in common])
    r_m1 = float(np.corrcoef(d_obs, d_m1)[0, 1])
    r_ss = float(np.corrcoef(d_obs, ex_ss)[0, 1])
    chi2s = [(obs[s]['chi2'], obs[s]['zm'], obs[s]['zp'], obs[s]['zt'], obs[s]['dord'], obs[s]['n'], s) for s in common]
    chi2s.sort(reverse=True)
    n_sig15 = sum(1 for x in chi2s if x[0] > 15.0)
    n_pos_dord = int(np.sum(d_obs > 0))
    print(f"\n=== LS-3 (H45.36): {label} ({len(common)} symbols) ===")
    print(f"  Mean dord={np.mean(d_obs):+.5f} (pos={n_pos_dord}/{len(common)}) | Markov-1 mean dord={np.mean(d_m1):+.5f}, r(obs, M1)={r_m1:+.3f}")
    print(f"  excess_adjacent_SS<=5 vs dord: r={r_ss:+.3f}, R^2={r_ss*r_ss:.3f}")
    print(f"  1D spatial reversal asymmetry: {n_sig15}/{len(common)} symbols with chi2 > 15 (Bonferroni ~15)")
    print("  Top 8 by chi2:")
    for ch, zm, zp, zt, dord, n, s in chi2s[:8]:
        print(f"    '{s}' (N={n:6d}): chi2={ch:7.2f} (zm={zm:+5.2f}, zp={zp:+5.2f}, zt={zt:+5.2f}) | dord={dord:+.5f} (M1={m1[s]['dord']:+.5f}) ex_ss={obs[s]['ex_ss']:+.5f}")
    return obs, m1

# 1. E. coli proteome (N->C)
prots = load_ecoli_prots("/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna")
print(f"Loaded E. coli proteome: {len(prots)} proteins, total AA={sum(len(p) for p in prots)}")
analyze_symbol_gaps(prots, AAS, "E. coli 20-AA Proteome (N->C)")

# 2. Moby-Dick (L->R, strip Gutenberg header/footer, letters a-z only, split by chapters/paragraphs or 1000-char chunks)
with open("/workspace/axiom-zero/notes/cycle139/moby_dick.txt", errors="ignore") as f:
    txt = f.read()
s_idx = txt.find("CHAPTER 1.")
e_idx = txt.find("*** END OF THE PROJECT GUTENBERG")
if s_idx > 0 and e_idx > s_idx: txt = txt[s_idx:e_idx]
# Letters only (a-z), preserving continuous text stream in 5000-char blocks to mirror multi-sequence pooling
clean = re.sub(r"[^a-z]", "", txt.lower())
chunks = [clean[i:i+5000] for i in range(0, len(clean) - 5000, 5000)]
print(f"\nLoaded Moby-Dick letters: {len(clean)} chars in {len(chunks)} chunks")
LETTERS = list("abcdefghijklmnopqrstuvwxyz")
analyze_symbol_gaps(chunks, LETTERS, "Moby-Dick 26 Letters (L->R, letters-only)")

# Also test Moby-Dick INCLUDING spaces (a-z + space) to check if word boundaries drive asymmetry!
clean_sp = re.sub(r"[^a-z ]+", " ", txt.lower())
chunks_sp = [clean_sp[i:i+5000] for i in range(0, len(clean_sp) - 5000, 5000)]
analyze_symbol_gaps(chunks_sp, LETTERS, "Moby-Dick 26 Letters (L->R, with spaces)")
