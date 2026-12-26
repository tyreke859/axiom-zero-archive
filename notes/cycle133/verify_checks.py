import glob, math, re
import numpy as np

# =========================================================================
# Verify & Deepen F2 (random excision control) & LS1 (Glycine dr_ord mechanism)
# =========================================================================

# 1) Bach 370: Random interior excision matched to fermata +-2 count (20 reps)
NOTE_BASE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def parse_kern_pitch(tok):
    if 'r' in tok or tok == '.' or '_' in tok or (']' in tok and '[' not in tok): return None
    m = re.search(r'([a-g]+|[A-G]+)', tok)
    if not m: return None
    letters = m.group(0); ch = letters[0]; n = len(letters)
    octave = (4 + (n - 1)) if ch.islower() else (3 - (n - 1))
    midi = 12 * (octave + 1) + NOTE_BASE[ch.lower()]
    for c in tok[m.end():]:
        if c == '#': midi += 1
        elif c == '-': midi -= 1
        else: break
    return midi

def load_bach():
    pieces = []
    for fp in sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn")):
        with open(fp, errors="replace") as f:
            cols = None; steps = []; last_bass = None
            for line in f:
                line = line.strip()
                if not line or line.startswith('!'): continue
                parts = line.split('\t')
                if line.startswith('**'):
                    cols = [i for i, p in enumerate(parts) if p == '**kern']; continue
                if cols is None or line.startswith('*') or line.startswith('='): continue
                hf = any(';' in parts[col] for col in cols if col < len(parts))
                vp = []
                for ci, col in enumerate(cols):
                    if col < len(parts):
                        p = parse_kern_pitch(parts[col].split()[0])
                        if p is not None:
                            vp.append((ci, p))
                            if ci == 0: last_bass = p
                if vp or hf: steps.append((vp, hf))
            if len(steps) >= 40 and last_bass is not None:
                pieces.append((steps, last_bass % 12))
    return pieces

def chi2_from_gaps(gaps_list):
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64); g = g[g > 0]
        if len(g) < 3: continue
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    c2 = zm*zm + zp*zp + zt*zt
    return n3, c2, math.sqrt(c2 / n3) if n3 > 0 else 0.0

bach = load_bach()
rng = np.random.default_rng(13305)
print("=== V1: Bach 370 Matched Random-Window Excision Control (20 reps, interior 15-85%) ===")
for pc, name in [(0, "0:Tonic"), (4, "4:Maj3"), (7, "7:Dom")]:
    c2s, a3s, n3s = [], [], []
    for _ in range(20):
        gl = []
        for steps, tonic in bach:
            L = len(steps); lo, hi = int(0.15*L), int(0.85*L)
            n_f = sum(1 for i in range(lo, hi) if steps[i][1])
            rand_f = rng.choice(np.arange(lo, hi), size=min(n_f, hi - lo), replace=False) if n_f > 0 else []
            pos = []
            for t in range(lo, hi):
                if len(rand_f) > 0 and np.min(np.abs(rand_f - t)) <= 2:
                    continue
                pcs = {(p - tonic) % 12 for _, p in steps[t][0]}
                if pc in pcs: pos.append(t)
            if len(pos) >= 6: gl.append(np.diff(pos))
        n3, c2, a3 = chi2_from_gaps(gl)
        c2s.append(c2); a3s.append(a3); n3s.append(n3)
    print(f"  {name:<8} | Random +-2 excision: N3={int(np.mean(n3s)):4d}, mean chi2_3={np.mean(c2s):6.2f} (sd={np.std(c2s):4.2f}), A3={np.mean(a3s):.4f}")

# 2) Glycine dr_ord mechanism: short-gap pairs (both <=6) vs long-gap pairs vs BLK25-shuffled vs region-normalized
print("\n=== V2: Glycine (G) dr_ord Mechanism — Short-Motif vs Compositional Heterogeneity ===")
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
SPECIES = [
    ("E.coli",       "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis",   "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("M.jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.sapiens",    "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
]
def load_g_prots(path, max_n=1500):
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
                        if c in "ACDEFGHIKLMNPQRSTVWY": aa.append(c)
                    if len(aa) >= 100:
                        prots.append(np.array(list(aa)))
                        if len(prots) >= max_n: break
                seq = []
            else:
                seq.append(line)
    return prots

for sp, path in SPECIES:
    prots = load_g_prots(path)
    r_obs, r_gp, r_blk25, r_blk25_gp = [], [], [], []
    # Also test: shuffle ONLY gaps with g > 6 vs ONLY gaps with g <= 6, and test G-X-G / G-X-X-G / G-X-X-X-G exact repeat enrichment
    r_no_short_ord, r_only_short_ord = [], []
    exact_eq_obs = 0; exact_eq_gp = 0; n_pairs = 0
    eq_by_k = np.zeros(10, dtype=int); eq_gp_by_k = np.zeros(10, dtype=int)
    for arr in prots:
        pos = np.flatnonzero(arr == 'G')
        if len(pos) < 5: continue
        g = np.diff(pos)
        r_obs.append(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:]))
        gp = rng.permutation(g)
        r_gp.append(np.minimum(gp[:-1], gp[1:]) / np.maximum(gp[:-1], gp[1:]))
        n_pairs += len(g) - 1
        exact_eq_obs += int(np.sum(g[:-1] == g[1:]))
        exact_eq_gp += int(np.sum(gp[:-1] == gp[1:]))
        for k in range(1, 10):
            eq_by_k[k] += int(np.sum((g[:-1] == k) & (g[1:] == k)))
            eq_gp_by_k[k] += int(np.sum((gp[:-1] == k) & (gp[1:] == k)))
        # BLK25 shuffle (preserves 25-aa compositional heterogeneity, destroys local <25aa motif order)
        b_arr = arr.copy()
        for i in range(0, len(b_arr), 25):
            rng.shuffle(b_arr[i:i+25])
        bpos = np.flatnonzero(b_arr == 'G')
        if len(bpos) >= 5:
            bg = np.diff(bpos)
            r_blk25.append(np.minimum(bg[:-1], bg[1:]) / np.maximum(bg[:-1], bg[1:]))
            bgp = rng.permutation(bg)
            r_blk25_gp.append(np.minimum(bgp[:-1], bgp[1:]) / np.maximum(bgp[:-1], bgp[1:]))
    dr_ord = float(np.mean(np.concatenate(r_obs)) - np.mean(np.concatenate(r_gp)))
    dr_blk25_ord = float(np.mean(np.concatenate(r_blk25)) - np.mean(np.concatenate(r_blk25_gp)))
    # Compare observed vs BLK25 directly (this is what Cycle 132 measured!)
    dr_vs_blk25 = float(np.mean(np.concatenate(r_obs)) - np.mean(np.concatenate(r_blk25)))
    print(f"  {sp:<13} | dr_ord(full)={dr_ord:+.5f} | dr_ord(BLK25-only)={dr_blk25_ord:+.5f} ({100*dr_blk25_ord/dr_ord:4.1f}% macro-het) | dr(obs-BLK25)={dr_vs_blk25:+.5f} | P(g_i=g_i+1) obs={exact_eq_obs/n_pairs:.4f} vs gp={exact_eq_gp/n_pairs:.4f}")
    oe_eq = [round(eq_by_k[k]/max(1,eq_gp_by_k[k]), 2) for k in range(1, 7)]
    print(f"    exact (k,k) O/E vs gap-perm for k=1..6: {oe_eq}")
