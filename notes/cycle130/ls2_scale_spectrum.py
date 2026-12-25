import os, glob, re, math
import numpy as np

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

SPECIES = [
    ("E.coli", "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis", "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("B.theta", "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna"),
    ("M.jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.volcanii", "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna"),
    ("S.cerevisiae", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna"),
    ("H.sapiens", "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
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
        codons = [s[i:i+3] for i in range(0, len(s), 3)]
        if any(c not in CODON for c in codons): continue
        aa = [CODON[c] for c in codons]
        if aa[-1] == '*': aa = aa[:-1]
        if '*' in aa or len(aa) < 150: continue
        prots.append(np.array([AA_IDX[a] for a in aa[50:-50]], dtype=np.int32))
    return prots

def kl_ep_matrix(M):
    # M is KxK count matrix; compute KL_EP and chi2 (df = K*(K-1)/2)
    K = M.shape[0]
    tot = M.sum()
    if tot == 0: return 0.0, 0.0
    chi2 = 0.0
    kl = 0.0
    for i in range(K):
        for j in range(i + 1, K):
            a, b = float(M[i, j]), float(M[j, i])
            s = a + b
            if s > 0:
                chi2 += (a - b) * (a - b) / s
            if a > 0 and b > 0:
                kl += (a - b) / tot * math.log(a / b)
    return 0.5 * kl, chi2

print("=== LS-2a: Protein Bulk-Interior Lag-l Irreversibility Spectrum (l = 1..10) ===")
lags = [1, 2, 3, 4, 5, 6, 8, 10]
print(f"{'Species':<14} " + " ".join(f"l={l:>2}(KL*1e4)" for l in lags) + " | ratio l4/l2  l3/l2")
for sp, path in SPECIES:
    prots = load_prots(path)
    kls, chi2s = [], []
    for l in lags:
        M = np.zeros((20, 20), dtype=np.int64)
        for idx in prots:
            if len(idx) > l:
                np.add.at(M, (idx[:-l], idx[l:]), 1)
        kl, c2 = kl_ep_matrix(M)
        kls.append(kl * 1e4)
        chi2s.append(c2)
    r42 = kls[3] / kls[1] if kls[1] > 0 else 0
    r32 = kls[2] / kls[1] if kls[1] > 0 else 0
    print(f"{sp:<14} " + " ".join(f"{v:11.3f}" for v in kls) + f" | {r42:6.2f}x  {r32:6.2f}x")

# --- LS-2b: Bach 370 Chorales & Josquin/Dufay JRP Polyphony ---
NOTE_BASE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def parse_kern_pitch(tok):
    if 'r' in tok or tok.startswith('.') or tok.startswith('*') or tok.startswith('!') or tok.startswith('='):
        return None
    # skip tied continuations (']' or '_')
    if ']' in tok or '_' in tok:
        return None
    m = re.search(r'([a-gA-G])\1*', tok)
    if not m: return None
    letters = m.group(0)
    ch = letters[0]
    n = len(letters)
    if ch.islower():
        octave = 4 + (n - 1)
    else:
        octave = 3 - (n - 1)
    midi = 12 * (octave + 1) + NOTE_BASE[ch.lower()]
    # accidentals right after letters
    rest = tok[m.end():]
    for c in rest:
        if c == '#': midi += 1
        elif c == '-': midi -= 1
        else: break
    return midi

def load_kern_voices(pattern):
    files = sorted(glob.glob(pattern, recursive=True))
    voices = []
    for fp in files:
        with open(fp, errors='replace') as f:
            cols = None
            cur_v = []
            for line in f:
                line = line.strip()
                if not line or line.startswith('!'): continue
                parts = line.split('\t')
                if line.startswith('**'):
                    cols = [i for i, p in enumerate(parts) if p == '**kern']
                    cur_v = [[] for _ in cols]
                    continue
                if cols is None or line.startswith('*') or line.startswith('='): continue
                for ci, col in enumerate(cols):
                    if col < len(parts):
                        p = parse_kern_pitch(parts[col].split()[0])
                        if p is not None:
                            cur_v[ci].append(p)
            for v in cur_v:
                if len(v) >= 40:
                    voices.append(np.array(v, dtype=np.float64))
    return len(files), voices

def s_inc_window(seqs, w):
    n_pos, n_neg = 0, 0
    for a in seqs:
        if len(a) <= w: continue
        if w == 1:
            d = np.diff(a)
        else:
            c = np.cumsum(np.insert(a, 0, 0.0))
            sm = (c[w:] - c[:-w]) / w
            d = np.diff(sm)
        n_pos += int(np.sum(d > 1e-12))
        n_neg += int(np.sum(d < -1e-12))
    tot = n_pos + n_neg
    if tot == 0: return 0.0, 0.0, 0
    return (n_pos - n_neg) / tot, (n_pos - n_neg) / math.sqrt(tot), tot

print("\n=== LS-2b: Musical Pitch Coarse-Grained S_inc(w) & Interval Transition Asymmetry ===")
for label, pat in [
    ("Bach 370 chorales", "/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn"),
    ("Dufay (JRP)", "/workspace/axiom-zero/notes/cycle128/data/jrp/Duf/*.krn"),
    ("Josquin (JRP)", "/workspace/axiom-zero/notes/cycle128/data/jrp/Jos/*.krn"),
]:
    nf, voices = load_kern_voices(pat)
    # Signed interval transition matrix: bin intervals into [-2: leap down <=-3, -1: step down -2..-1, 0: repeat, +1: step up 1..2, +2: leap up >=3]
    M_int = np.zeros((5, 5), dtype=np.int64)
    for v in voices:
        d = np.diff(v)
        b = np.where(d <= -3, 0, np.where(d < 0, 1, np.where(d == 0, 2, np.where(d <= 2, 3, 4))))
        np.add.at(M_int, (b[:-1], b[1:]), 1)
    kl_i, c2_i = kl_ep_matrix(M_int)
    # Specific gap-fill: leap_up(4)->step_down(1) vs step_down(1)->leap_up(4)
    lu_sd, sd_lu = M_int[4, 1], M_int[1, 4]
    z_gf = (lu_sd - sd_lu) / math.sqrt(lu_sd + sd_lu) if (lu_sd + sd_lu) > 0 else 0
    print(f"\n{label}: {nf} files, {len(voices)} voices | interval KL_EP={kl_i:.5f}, chi2={c2_i:.1f} | leapUp->stepDn vs rev: {lu_sd} vs {sd_lu} (z={z_gf:+.2f})")
    w_str = []
    for w in [1, 2, 4, 8, 16, 32]:
        S, z, tot = s_inc_window(voices, w)
        w_str.append(f"w={w:>2}: S={S:+.4f} (z={z:+6.2f})")
    print("  " + " | ".join(w_str[:3]))
    print("  " + " | ".join(w_str[3:]))

# --- LS-2c: Gutenberg 10 Novels Word-Length Scale Spectrum ---
print("\n=== LS-2c: Gutenberg 10 Novels Word-Length Lag-l KL_EP & Coarse-Grained S_inc(w) ===")
pg_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))[:10]
wl_seqs = []
for fp in pg_files:
    with open(fp, errors='replace') as f:
        toks = re.findall(r"[a-z]+", f.read().lower())
    wl_seqs.append(np.array([min(len(t), 12) for t in toks], dtype=np.int32))
print("  Lag-l KL_EP (word length capped 1..12):")
for l in [1, 2, 3, 4, 5, 8]:
    M = np.zeros((12, 12), dtype=np.int64)
    for a in wl_seqs:
        np.add.at(M, (a[:-l]-1, a[l:]-1), 1)
    kl, c2 = kl_ep_matrix(M)
    print(f"    l={l}: KL_EP={kl:.6f}, chi2={c2:10.1f}")
print("  Coarse-grained S_inc(w):")
for w in [1, 2, 4, 8, 16, 32]:
    S, z, tot = s_inc_window([a.astype(np.float64) for a in wl_seqs], w)
    print(f"    w={w:>2}: S={S:+.5f}, z={z:+7.2f} (N={tot:,})")
