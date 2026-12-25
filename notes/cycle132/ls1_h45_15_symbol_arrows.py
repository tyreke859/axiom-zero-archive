import glob, math, re
from collections import Counter
import numpy as np

# =========================================================================
# LS-1 (H45.15): Symbol-Class 3-Gap Directional Arrows (Prose, Music, Proteins)
# =========================================================================

def gap_r_and_chi2(gaps_list):
    r_vals = []
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    npos = nneg = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64)
        g = g[g > 0]
        if len(g) < 3: continue
        g1, g2 = g[:-1], g[1:]
        r_vals.append(np.minimum(g1, g2) / np.maximum(g1, g2))
        d = g2 - g1
        npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    if not r_vals:
        return 0, 0, math.nan, math.nan, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
    rv = np.concatenate(r_vals)
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    s_inc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return len(rv), n3, float(np.mean(rv)), float(np.std(rv, ddof=1) / math.sqrt(len(rv))), chi2, zm, zp, zt, a3, s_inc

rng = np.random.default_rng(13203)

# -------------------------------------------------------------------------
# P-A1: Prose — Gutenberg 10 Novels
# -------------------------------------------------------------------------
print("=== P-A1: Gutenberg 10 Novels — Function vs Content Words (Delta r & 3-Gap chi2_3) ===")
pg_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))[:10]
novels = []
for fp in pg_files:
    with open(fp, errors="replace") as f:
        toks = re.findall(r"[a-z]+", f.read().lower())
    if len(toks) > 10000:
        novels.append((fp.split("/")[-1], np.array(toks)))

FUNC_WORDS = ["the", "of", "and", "to", "in", "a"]
CONTENT_WORDS = ["man", "time", "hand", "eyes", "house", "night", "head", "door", "room", "voice"]
STOP = set(FUNC_WORDS) | {"i","he","she","it","you","we","they","that","was","for","on","with","as","his","her","at","by","this","had","not","but","from","or","have","an","be","which","one","all","were","so","my","him","me","there","their","no","if","would","what","up","out","about","who","into","more","when","said","been","them","could","will","do","only","then","now","some","like","very","your","our","are","is","its","did","am","has","may","must","can","should","than","them","these","those","such","how","where","why","after","before","over","under","upon","again","still","well","much","little","down","off","away","back","come","came","go","went","see","saw","know","knew","think","thought","make","made","say","tell","told","look","looked","mr","mrs","miss"}

for group_name, words in [("FUNCTION", FUNC_WORDS), ("CONTENT-FIXED", CONTENT_WORDS)]:
    print(f"  -- {group_name} --")
    for w in words:
        obs_g, prm_g = [], []
        for _, toks in novels:
            pos = np.flatnonzero(toks == w)
            if len(pos) >= 20:
                obs_g.append(np.diff(pos))
                npos = np.sort(rng.choice(len(toks), size=len(pos), replace=False))
                prm_g.append(np.diff(npos))
        nr, n3, ro, seo, c2, zm, zp, zt, a3, si = gap_r_and_chi2(obs_g)
        _, _, rp, sep, c2p, _, _, _, _, _ = gap_r_and_chi2(prm_g)
        dr = ro - rp
        zdr = dr / math.sqrt(seo**2 + sep**2) if seo > 0 else 0.0
        print(f"    {w:<8} | N3={n3:6d} | dr={dr:+.5f} (z={zdr:+6.2f}) | chi2_3={c2:6.2f} (zm={zm:+.2f} zp={zp:+.2f} zt={zt:+.2f}) | S_inc={si:+.4f} A3={a3:.4f}")

# Also test per-novel top 10 distinctive topic/character nouns (count >= 80, not in STOP)
obs_topic, prm_topic = [], []
n_words_picked = 0
for fname, toks in novels:
    cnt = Counter(toks)
    cand = [w for w, c in cnt.most_common(120) if w not in STOP and len(w) >= 4 and c >= 80][:10]
    for w in cand:
        pos = np.flatnonzero(toks == w)
        obs_topic.append(np.diff(pos))
        npos = np.sort(rng.choice(len(toks), size=len(pos), replace=False))
        prm_topic.append(np.diff(npos))
        n_words_picked += 1
nr, n3, ro, seo, c2, zm, zp, zt, a3, si = gap_r_and_chi2(obs_topic)
_, _, rp, sep, c2p, _, _, _, _, _ = gap_r_and_chi2(prm_topic)
dr = ro - rp; zdr = dr / math.sqrt(seo**2 + sep**2)
print(f"  -- POOLED TOP-10 TOPIC/CHARACTER NOUNS PER NOVEL ({n_words_picked} series) --")
print(f"    TOPIC100 | N3={n3:6d} | dr={dr:+.5f} (z={zdr:+6.2f}) | chi2_3={c2:6.2f} (zm={zm:+.2f} zp={zp:+.2f} zt={zt:+.2f}) | S_inc={si:+.4f} A3={a3:.4f} (perm chi2={c2p:.2f})")

# -------------------------------------------------------------------------
# P-A2: Music — Bach 370 & Josquin 476 (relative pitch-class inter-arrival)
# -------------------------------------------------------------------------
print("\n=== P-A2: Music — Bach 370 & Josquin 476 (Tonic-Relative PC Inter-Arrival & 3-Gap Arrow) ===")
NOTE_BASE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}
def parse_kern_pitch(tok):
    if 'r' in tok or tok.startswith('.') or tok.startswith('*') or tok.startswith('!') or tok.startswith('='): return None
    if ']' in tok or '_' in tok: return None
    m = re.search(r'([a-gA-G])\1*', tok)
    if not m: return None
    letters = m.group(0); ch = letters[0]; n = len(letters)
    octave = (4 + (n - 1)) if ch.islower() else (3 - (n - 1))
    midi = 12 * (octave + 1) + NOTE_BASE[ch.lower()]
    for c in tok[m.end():]:
        if c == '#': midi += 1
        elif c == '-': midi -= 1
        else: break
    return midi

def load_corpus(pattern):
    pieces = []
    for fp in sorted(glob.glob(pattern)):
        with open(fp, errors="replace") as f:
            cols = None; events = []; t_step = 0; last_bass = None
            for line in f:
                line = line.strip()
                if not line or line.startswith('!'): continue
                parts = line.split('\t')
                if line.startswith('**'):
                    cols = [i for i, p in enumerate(parts) if p == '**kern']
                    continue
                if cols is None or line.startswith('*') or line.startswith('='): continue
                t_step += 1
                step_p = []
                for ci, col in enumerate(cols):
                    if col < len(parts):
                        p = parse_kern_pitch(parts[col].split()[0])
                        if p is not None:
                            step_p.append((t_step, p))
                            if ci == 0: last_bass = p
                events.extend(step_p)
            if len(events) >= 60 and last_bass is not None:
                pieces.append((events, last_bass % 12))
    return pieces

DEG_NAME = {0:"0:Tonic",1:"1:b2",2:"2:Maj2",3:"3:m3",4:"4:Maj3",5:"5:P4",6:"6:TT",7:"7:Dom",8:"8:m6",9:"9:Maj6",10:"10:m7",11:"11:Lead"}

for cname, pat in [("Bach 370", "/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn"),
                   ("Josquin JRP", "/workspace/axiom-zero/notes/cycle128/data/jrp/Jos/*.krn")]:
    pieces = load_corpus(pat)
    print(f"  -- {cname} ({len(pieces)} works, 10 random tie-break reps) --")
    # Average over 10 random tie-breaking realizations
    acc = {pc: {"dr": [], "zdr": [], "c2": [], "zm": [], "zp": [], "zt": [], "si": [], "a3": [], "n3": []} for pc in range(12)}
    for rep in range(10):
        obs_by_pc = {pc: [] for pc in range(12)}
        prm_by_pc = {pc: [] for pc in range(12)}
        for events, tonic in pieces:
            # Random tie-breaking for simultaneous chord onsets
            keys = rng.random(len(events))
            order = sorted(range(len(events)), key=lambda i: (events[i][0], keys[i]))
            seq = np.array([(events[i][1] - tonic) % 12 for i in order], dtype=np.int8)
            pseq = rng.permutation(seq)
            for pc in range(12):
                pos = np.flatnonzero(seq == pc)
                if len(pos) >= 10:
                    obs_by_pc[pc].append(np.diff(pos))
                ppos = np.flatnonzero(pseq == pc)
                if len(ppos) >= 10:
                    prm_by_pc[pc].append(np.diff(ppos))
        for pc in range(12):
            nr, n3, ro, seo, c2, zm, zp, zt, a3, si = gap_r_and_chi2(obs_by_pc[pc])
            _, _, rp, sep, _, _, _, _, _, _ = gap_r_and_chi2(prm_by_pc[pc])
            dr = ro - rp
            zdr = dr / math.sqrt(seo**2 + sep**2) if (seo and sep and seo > 0) else 0.0
            acc[pc]["dr"].append(dr); acc[pc]["zdr"].append(zdr); acc[pc]["c2"].append(c2)
            acc[pc]["zm"].append(zm); acc[pc]["zp"].append(zp); acc[pc]["zt"].append(zt)
            acc[pc]["si"].append(si); acc[pc]["a3"].append(a3); acc[pc]["n3"].append(n3)
    for pc in range(12):
        d = acc[pc]
        print(f"    {DEG_NAME[pc]:<8} | N3={int(np.mean(d['n3'])):6d} | dr={np.mean(d['dr']):+.5f} (z={np.mean(d['zdr']):+6.2f}) | chi2_3={np.mean(d['c2']):6.2f} (z={np.mean(d['zm']):+.1f},{np.mean(d['zp']):+.1f},{np.mean(d['zt']):+.1f}) | S_inc={np.mean(d['si']):+.4f} A3={np.mean(d['a3']):.4f}")

# -------------------------------------------------------------------------
# P-A3: Proteins — 7 Proteomes N-to-C 3-Gap Arrow (Full vs N-trim 50 vs C-trim 50)
# -------------------------------------------------------------------------
print("\n=== P-A3: 7 Proteomes — Per-AA N-to-C 3-Gap Arrow (Full vs N-trim 50 vs C-trim 50) ===")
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
                    if len(aa) >= 130:
                        prots.append(np.fromiter((AA_TO_IDX[c] for c in aa), dtype=np.int8, count=len(aa)))
                        if len(prots) >= max_n: break
                seq = []
            else:
                seq.append(line)
    return prots

# Pool counts across all 7 proteomes and also track per-species chi2
pooled = {mode: {a: np.zeros(8, dtype=np.int64) for a in range(20)} for mode in ("full", "ntrim50", "ctrim50", "bothtrim")}
sp_chi2 = {mode: {a: [] for a in range(20)} for mode in ("full", "ntrim50", "ctrim50", "bothtrim")}

for sp, path in SPECIES:
    prots = load_prots(path, max_n=2000)
    for mode in ("full", "ntrim50", "ctrim50", "bothtrim"):
        sp_cnt = np.zeros((20, 8), dtype=np.int64)
        for arr in prots:
            if mode == "full": sub = arr
            elif mode == "ntrim50": sub = arr[50:]
            elif mode == "ctrim50": sub = arr[:-50]
            else:
                if len(arr) < 180: continue
                sub = arr[50:-50]
            for a in range(20):
                pos = np.flatnonzero(sub == a)
                if len(pos) < 4: continue
                g = np.diff(pos)
                s1, s2, s3 = g[:-2], g[1:-1], g[2:]
                sp_cnt[a, 0] += int(np.sum((s1 < s2) & (s2 < s3)))
                sp_cnt[a, 1] += int(np.sum((s1 > s2) & (s2 > s3)))
                sp_cnt[a, 2] += int(np.sum((s1 < s3) & (s3 < s2)))
                sp_cnt[a, 3] += int(np.sum((s3 < s1) & (s1 < s2)))
                sp_cnt[a, 4] += int(np.sum((s2 < s1) & (s1 < s3)))
                sp_cnt[a, 5] += int(np.sum((s2 < s3) & (s3 < s1)))
                d = g[1:] - g[:-1]
                sp_cnt[a, 6] += int(np.sum(d > 0))
                sp_cnt[a, 7] += int(np.sum(d < 0))
        for a in range(20):
            pooled[mode][a] += sp_cnt[a]
            c = sp_cnt[a]
            def pz(x, y): return (x - y) / math.sqrt(x + y) if (x + y) > 0 else 0.0
            c2 = pz(c[0], c[1])**2 + pz(c[2], c[3])**2 + pz(c[4], c[5])**2
            sp_chi2[mode][a].append((sp, c2, (c[6]-c[7])/max(1, c[6]+c[7])))

print(f"{'AA':>2} | {'FULL chi2 (zm,zp,zt) S_inc':>30} | {'N-TRIM50 chi2 S_inc':>22} | {'C-TRIM50 chi2 S_inc':>22} | {'BOTH50 chi2 S_inc':>20} | {'sp>11.3(p<.01)':>14}")
for a, ch in enumerate(AAS):
    def fmt(mode):
        c = pooled[mode][a]
        def pz(x, y): return (x - y) / math.sqrt(x + y) if (x + y) > 0 else 0.0
        zm, zp, zt = pz(c[0], c[1]), pz(c[2], c[3]), pz(c[4], c[5])
        c2 = zm*zm + zp*zp + zt*zt
        si = (c[6] - c[7]) / max(1, c[6] + c[7])
        return c2, zm, zp, zt, si
    f0 = fmt("full"); f1 = fmt("ntrim50"); f2 = fmt("ctrim50"); f3 = fmt("bothtrim")
    n_sig = sum(1 for _, c2, _ in sp_chi2["full"][a] if c2 >= 11.34)
    n_sig_b = sum(1 for _, c2, _ in sp_chi2["bothtrim"][a] if c2 >= 11.34)
    print(f" {ch} | {f0[0]:6.1f} ({f0[1]:+4.1f},{f0[2]:+4.1f},{f0[3]:+4.1f}) {f0[4]:+.4f} | {f1[0]:6.1f} {f1[4]:+.4f}         | {f2[0]:6.1f} {f2[4]:+.4f}         | {f3[0]:6.1f} {f3[4]:+.4f}       | full:{n_sig}/7 both:{n_sig_b}/7")
