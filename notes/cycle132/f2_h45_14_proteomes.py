import math, re
from collections import Counter
import numpy as np

# =========================================================================
# F2: H45.14 Survivor Follow-up — 3-Domain Amino-Acid Inter-Arrival Law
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
    prots = []
    seq = []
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
                    if len(aa) >= 80:
                        prots.append("".join(aa))
                        if len(prots) >= max_n: break
                seq = []
            else:
                seq.append(line)
    if seq and len(prots) < max_n:
        s = "".join(seq).upper()
        aa = []
        for i in range(0, len(s) - 2, 3):
            c = CODON_TABLE.get(s[i:i+3], 'X')
            if c == '*': break
            if c in AA_TO_IDX: aa.append(c)
        if len(aa) >= 80:
            prots.append("".join(aa))
    return prots

def mask_low_complexity(prot):
    L = len(prot)
    mask = np.zeros(L, dtype=bool)
    # 1) Homopolymer runs >= 4
    i = 0
    while i < L:
        j = i + 1
        while j < L and prot[j] == prot[i]:
            j += 1
        if j - i >= 4:
            mask[i:j] = True
        i = j
    # 2) Short-period tandem repeats: period p in 1..6 repeated >= 3 times
    for p in range(2, 7):
        i = 0
        while i <= L - 3 * p:
            unit = prot[i:i+p]
            reps = 1
            while i + (reps + 1) * p <= L and prot[i + reps * p : i + (reps + 1) * p] == unit:
                reps += 1
            if reps >= 3:
                mask[i : i + reps * p] = True
                i += reps * p
            else:
                i += 1
    # 3) Local Shannon entropy window=15, H < 2.2 bits
    W = 15
    if L >= W:
        for i in range(0, L - W + 1, 3):
            win = prot[i:i+W]
            cnts = Counter(win).values()
            H = -sum((c / W) * math.log2(c / W) for c in cnts)
            if H < 2.2:
                mask[i:i+W] = True
    # Extract contiguous unmasked segments of length >= 40
    segs = []
    start = None
    for idx in range(L):
        if not mask[idx]:
            if start is None: start = idx
        else:
            if start is not None:
                if idx - start >= 40:
                    segs.append(prot[start:idx])
                start = None
    if start is not None and L - start >= 40:
        segs.append(prot[start:L])
    return segs, float(np.mean(mask))

def compute_aa_r(prots, rng, min_gap=1, block_size=None):
    # Returns dict aa -> (n_r, r_obs, r_perm, dr, z, oe_g1..6)
    obs_sum = np.zeros(20); obs_sq = np.zeros(20); obs_n = np.zeros(20, dtype=np.int64)
    prm_sum = np.zeros(20); prm_sq = np.zeros(20); prm_n = np.zeros(20, dtype=np.int64)
    obs_g = np.zeros((20, 7), dtype=np.int64)  # g=1..6
    prm_g = np.zeros((20, 7), dtype=np.int64)

    for prot in prots:
        arr = np.fromiter((AA_TO_IDX[c] for c in prot), dtype=np.int8, count=len(prot))
        L = len(arr)
        # Permutation
        if block_size is None:
            perm = rng.permutation(arr)
        else:
            perm = arr.copy()
            for start in range(0, L, block_size):
                end = min(L, start + block_size)
                if end - start > 1:
                    rng.shuffle(perm[start:end])
        for a in range(20):
            for is_perm, seq in ((False, arr), (True, perm)):
                pos = np.flatnonzero(seq == a)
                if len(pos) < 4:
                    continue
                g = np.diff(pos)
                # Record g=1..6 counts (before filtering)
                if min_gap == 1:
                    for k in range(1, 7):
                        cnt = int(np.sum(g == k))
                        if is_perm: prm_g[a, k] += cnt
                        else: obs_g[a, k] += cnt
                if min_gap > 1:
                    g = g[g >= min_gap]
                    if len(g) < 2:
                        continue
                g1, g2 = g[:-1], g[1:]
                r = np.minimum(g1, g2) / np.maximum(g1, g2)
                if is_perm:
                    prm_sum[a] += float(np.sum(r))
                    prm_sq[a] += float(np.sum(r * r))
                    prm_n[a] += len(r)
                else:
                    obs_sum[a] += float(np.sum(r))
                    obs_sq[a] += float(np.sum(r * r))
                    obs_n[a] += len(r)

    out = {}
    for a, ch in enumerate(AAS):
        no, np_ = int(obs_n[a]), int(prm_n[a])
        if no < 10 or np_ < 10:
            out[ch] = (0, math.nan, math.nan, math.nan, math.nan, {})
            continue
        ro = obs_sum[a] / no
        rp = prm_sum[a] / np_
        vo = max(1e-12, obs_sq[a] / no - ro * ro) / no
        vp = max(1e-12, prm_sq[a] / np_ - rp * rp) / np_
        dr = ro - rp
        z = dr / math.sqrt(vo + vp)
        oe = {k: (obs_g[a, k] / prm_g[a, k] if prm_g[a, k] > 0 else math.nan) for k in range(1, 7)}
        out[ch] = (no, ro, rp, dr, z, oe)
    return out

rng = np.random.default_rng(13202)
all_res = {mode: {} for mode in ("raw", "g>=2", "masked", "block25", "block30")}
mask_fracs = {}

for sp, path in SPECIES:
    prots = load_prots(path, max_n=2000)
    # Mask repeats
    masked_segs = []
    mfracs = []
    for p in prots:
        segs, mf = mask_low_complexity(p)
        masked_segs.extend(segs)
        mfracs.append(mf)
    mask_fracs[sp] = float(np.mean(mfracs))
    all_res["raw"][sp]     = compute_aa_r(prots, rng, min_gap=1, block_size=None)
    all_res["g>=2"][sp]    = compute_aa_r(prots, rng, min_gap=2, block_size=None)
    all_res["masked"][sp]  = compute_aa_r(masked_segs, rng, min_gap=1, block_size=None)
    all_res["block25"][sp] = compute_aa_r(prots, rng, min_gap=1, block_size=25)
    all_res["block30"][sp] = compute_aa_r(prots, rng, min_gap=1, block_size=30)

print("=== Masked fraction per species ===")
for sp, mf in mask_fracs.items():
    print(f"  {sp:<14}: {mf*100:.2f}% masked")

print("\n=== SUMMARY ACROSS 7 PROTEOMES (all 20 AAs): mean z and sign consistency (neg/7, pos/7) ===")
print(f"{'AA':>2} | {'RAW z (n-/p+)':>15} | {'g>=2 z (n-/p+)':>15} | {'MASK z (n-/p+)':>15} | {'BLK25 z (n-/p+)':>16} | {'BLK30 z (n-/p+)':>16} | {'O/E g=1':>7} {'g=2':>5} {'g=3':>5} {'g=4':>5}")
for ch in AAS:
    row = []
    for mode in ("raw", "g>=2", "masked", "block25", "block30"):
        zs = [all_res[mode][sp][ch][4] for sp, _ in SPECIES]
        mz = float(np.mean(zs))
        nneg = sum(1 for z in zs if z < 0)
        npos = sum(1 for z in zs if z > 0)
        row.append(f"{mz:+6.2f} ({nneg}/{npos})")
    oes = [float(np.mean([all_res["raw"][sp][ch][5][k] for sp, _ in SPECIES])) for k in (1, 2, 3, 4)]
    print(f" {ch} | {row[0]:>15} | {row[1]:>15} | {row[2]:>15} | {row[3]:>16} | {row[4]:>16} | {oes[0]:7.3f} {oes[1]:5.3f} {oes[2]:5.3f} {oes[3]:5.3f}")

print("\n=== F2c CHARGE CONTRAST: Basic (K,R,H) vs Acidic (D,E) per species (RAW / g>=2 / MASK / BLK25) ===")
for sp, _ in SPECIES:
    parts = []
    for ch in ("K", "R", "H", "D", "E", "I", "L", "N", "P", "G"):
        zr = all_res["raw"][sp][ch][4]
        zg = all_res["g>=2"][sp][ch][4]
        zm = all_res["masked"][sp][ch][4]
        zb = all_res["block25"][sp][ch][4]
        parts.append(f"{ch}:{zr:+.1f}/{zg:+.1f}/{zm:+.1f}/{zb:+.1f}")
    print(f"  {sp:<12} | " + " ".join(parts[:5]))
    print(f"  {'':<12} | " + " ".join(parts[5:]))

print("\n=== F2a/F2c O/E(g=1..6) for Key AAs (mean across 7 species) ===")
for ch in ("K", "R", "H", "D", "E", "I", "L", "N", "P", "G"):
    vals = [float(np.mean([all_res["raw"][sp][ch][5][k] for sp, _ in SPECIES])) for k in range(1, 7)]
    print(f"  {ch}: " + "  ".join(f"g={k}:{v:.3f}" for k, v in enumerate(vals, 1)))
