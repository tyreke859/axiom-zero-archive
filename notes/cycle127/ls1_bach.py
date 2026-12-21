#!/usr/bin/env python3
"""LS-1: Directional Pitch-Rank Probability Currents & Octave-Folding Rank-Inversion
in J.S. Bach's 370 Four-Part Chorales (craigsapp/bach-370-chorales)."""
import glob, math, re
from collections import Counter
import numpy as np
from scipy import stats

# Humdrum **kern pitch parser -> MIDI note number
# Middle C = c (60), C = 48, CC = 36, cc = 72, etc.
BASE_SEMI = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
PITCH_RE = re.compile(r'([a-gA-G])\1*([#-]+)?')

def kern_to_midi(tok):
    # Strip ties, slurs, phrasing, duration, fermatas; skip rests 'r'
    if 'r' in tok or tok.startswith('.') or tok.startswith('*') or tok.startswith('!') or tok.startswith('='):
        return None
    # Skip continuation of tied notes ('_' or ']') so we count note attacks, not sustained continuations
    if '_' in tok or ']' in tok:
        return None
    # If chord (space-separated), take first note
    tok = tok.split()[0]
    m = re.search(r'([a-gA-G]+)', tok)
    if not m:
        return None
    letters = m.group(1)
    ch = letters[0]
    if ch.lower() not in BASE_SEMI or len(set(letters)) != 1:
        return None
    n = len(letters)
    if ch.islower():
        octave = 4 + (n - 1)  # c -> C4 (60), cc -> C5 (72)
    else:
        octave = 3 - (n - 1)  # C -> C3 (48), CC -> C2 (36)
    semi = BASE_SEMI[ch.lower()]
    # Accidentals immediately after letters
    rest = tok[m.end():]
    for c in rest:
        if c == '#': semi += 1
        elif c == '-': semi -= 1
        elif c == 'n': pass
        else: break
    return 12 * (octave + 1) + semi

files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn"))
print(f"Found {len(files)} Bach chorale .krn files")

# Parse 4 voices (in Humdrum chorales, spines are typically Bass, Tenor, Alto, Soprano left-to-right,
# or identified by *Ibass, *Itenor, *Ialto, *Isoprn)
voices_midi = {v: [] for v in ["bass", "tenor", "alto", "soprano"]}
chorale_meta = []  # (fname, mode: 'major'|'minor'|'other', {v: [midi...]})

for fn in files:
    with open(fn, encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()
    kern_cols = []
    voice_map = {}  # col -> voice name
    mode = "other"
    tracks = {}
    for line in lines:
        line = line.rstrip("\n")
        if not line or line.startswith("!"):
            continue
        cols = line.split("\t")
        if line.startswith("**"):
            kern_cols = [i for i, c in enumerate(cols) if c == "**kern"]
            # Default order in craigsapp bach-370-chorales: 0=bass, 1=tenor, 2=alto, 3=soprano
            default_names = ["bass", "tenor", "alto", "soprano"]
            for k, col_i in enumerate(kern_cols[:4]):
                voice_map[col_i] = default_names[k]
                tracks[default_names[k]] = []
            continue
        if line.startswith("*"):
            for col_i, c in enumerate(cols):
                if col_i in voice_map:
                    if c.startswith("*I"):
                        cl = c.lower()
                        if "bass" in cl: voice_map[col_i] = "bass"
                        elif "ten" in cl: voice_map[col_i] = "tenor"
                        elif "alt" in cl: voice_map[col_i] = "alto"
                        elif "sop" in cl: voice_map[col_i] = "soprano"
                    if re.match(r'^\*[A-Ga-g][#-]*:$', c):
                        # Uppercase = major, lowercase = minor in Humdrum
                        mode = "major" if c[1].isupper() else "minor"
            continue
        if line.startswith("="):
            continue
        for col_i, vname in voice_map.items():
            if col_i < len(cols):
                midi = kern_to_midi(cols[col_i])
                if midi is not None:
                    tracks[vname].append(midi)
    if all(len(tracks.get(v, [])) >= 15 for v in ["bass", "tenor", "alto", "soprano"]):
        chorale_meta.append((fn, mode, tracks))
        for v in ["bass", "tenor", "alto", "soprano"]:
            voices_midi[v].append(tracks[v])

print(f"Parsed {len(chorale_meta)} complete 4-voice chorales (major={sum(1 for _,m,_ in chorale_meta if m=='major')}, minor={sum(1 for _,m,_ in chorale_meta if m=='minor')})")

def compute_rank_current(seqs, tier_cuts=(2, 6)):
    """seqs: list of lists of symbols. Deduplicate consecutive identical symbols?
    Keep both raw (with repeats -> dx=0 ignored by S_inc anyway!) and note: S_inc naturally ignores dx=0!
    Also compute tau_rev and 3-tier J10 on non-repeated transitions (or raw)."""
    cnt = Counter(x for s in seqs for x in s)
    ranks = {x: i+1 for i, (x, _) in enumerate(sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])))}
    pos = neg = 0
    tr_sum = 0.0; tr_sq = 0.0; tr_n = 0
    T = np.zeros((3, 3), dtype=np.int64)
    per_piece_S = []
    per_piece_J = []
    for s in seqs:
        # Collapse consecutive identical pitches so we analyze genuine melodic transitions
        sc = [s[0]] + [s[i] for i in range(1, len(s)) if s[i] != s[i-1]]
        if len(sc) < 5:
            per_piece_S.append(np.nan); per_piece_J.append(np.nan); continue
        r = np.array([ranks[x] for x in sc], dtype=np.int64)
        lr = np.log(r.astype(np.float64))
        dx = np.diff(lr)
        p = int((dx > 0).sum()); n = int((dx < 0).sum())
        pos += p; neg += n
        per_piece_S.append((p - n) / (2.0 * (p + n)) if (p + n) > 0 else 0.0)
        tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
        tr_sum += float(tr.sum()); tr_sq += float((tr**2).sum()); tr_n += len(tr)
        tier = np.where(r <= tier_cuts[0], 0, np.where(r <= tier_cuts[1], 1, 2))
        Tp = np.zeros((3, 3), dtype=np.int64)
        np.add.at(Tp, (tier[:-1], tier[1:]), 1)
        T += Tp
        per_piece_J.append(int(Tp[1,0] - Tp[0,1]) / max(1, int(Tp.sum())))
    nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    zS = S / (0.5 / math.sqrt(nz))
    tau = tr_sum / tr_n
    zT = tau / math.sqrt(max(1e-18, tr_sq / tr_n - tau**2) / tr_n)
    J10 = int(T[1,0] - T[0,1]); J02 = int(T[0,2] - T[2,0]); J21 = int(T[2,1] - T[1,2])
    zJ = J10 / math.sqrt(max(1, int(T[1,0] + T[0,1])))
    return dict(S=S, zS=zS, tau=tau, zT=zT, J10=J10, J02=J02, J21=J21, zJ=zJ, nz=nz,
                n_states=len(ranks), piece_S=np.array(per_piece_S), piece_J=np.array(per_piece_J))

# Also compute raw MIDI pitch direction S_inc(pitch) (up vs down steps!)
print("\n=== RAW PITCH DIRECTION (up vs down, consecutive non-repeated notes) ===")
for v in ["soprano", "alto", "tenor", "bass"]:
    up = dn = 0
    for s in voices_midi[v]:
        dx = np.diff(s)
        up += int((dx > 0).sum()); dn += int((dx < 0).sum())
    nz = up + dn
    S = (up - dn) / (2.0 * nz)
    print(f"  {v:8s}: S_pitch={S:+.5f} (z={S/(0.5/math.sqrt(nz)):+.2f}, up={up}, dn={dn})")

print("\n=== ZIPF PITCH-RANK PROBABILITY CURRENTS: PITCH-CLASS (mod 12) vs ABSOLUTE MIDI ===")
for v in ["soprano", "alto", "tenor", "bass"]:
    seqs_midi = voices_midi[v]
    seqs_pc = [[m % 12 for m in s] for s in seqs_midi]
    # Also key-normalized pitch class (transpose every piece so its most frequent note or tonic = 0)
    m_pc = compute_rank_current(seqs_pc, tier_cuts=(2, 6))
    m_midi = compute_rank_current(seqs_midi, tier_cuts=(4, 12))
    # Paired Wilcoxon test across 370 chorales
    ok = ~np.isnan(m_pc["piece_S"]) & ~np.isnan(m_midi["piece_S"])
    wS, pS = stats.wilcoxon(m_pc["piece_S"][ok], m_midi["piece_S"][ok])
    wJ, pJ = stats.wilcoxon(m_pc["piece_J"][ok], m_midi["piece_J"][ok])
    print(f"  {v:8s} PC(12):  S={m_pc['S']:+.5f} (z={m_pc['zS']:+.2f}), tau={m_pc['tau']:+.5f} (z={m_pc['zT']:+.2f}), J10={m_pc['J10']:+d} (zJ={m_pc['zJ']:+.2f}) [J02={m_pc['J02']:+d}, J21={m_pc['J21']:+d}]")
    print(f"  {v:8s} MIDI({m_midi['n_states']}): S={m_midi['S']:+.5f} (z={m_midi['zS']:+.2f}), tau={m_midi['tau']:+.5f} (z={m_midi['zT']:+.2f}), J10={m_midi['J10']:+d} (zJ={m_midi['zJ']:+.2f}) | PC->MIDI Wilcoxon pS={pS:.2e}, pJ={pJ:.2e}")

print("\n=== MAJOR vs MINOR CHORALES (Pitch-Class mod 12, and MIDI) ===")
for v in ["soprano", "bass"]:
    for mode in ["major", "minor"]:
        sub = [tr[v] for _, md, tr in chorale_meta if md == mode]
        m_pc = compute_rank_current([[m % 12 for m in s] for s in sub], tier_cuts=(2, 6))
        m_mi = compute_rank_current(sub, tier_cuts=(4, 12))
        print(f"  {v:8s} {mode:5s} (n={len(sub):3d}): PC S={m_pc['S']:+.5f} (z={m_pc['zS']:+.2f}, J10={m_pc['J10']:+d}, zJ={m_pc['zJ']:+.2f}) | MIDI S={m_mi['S']:+.5f} (z={m_mi['zS']:+.2f}, J10={m_mi['J10']:+d}, zJ={m_mi['zJ']:+.2f})")
    # Mann-Whitney on per-piece PC S
    maj_s = compute_rank_current([[m % 12 for m in tr[v]] for _, md, tr in chorale_meta if md == "major"], tier_cuts=(2,6))["piece_S"]
    min_s = compute_rank_current([[m % 12 for m in tr[v]] for _, md, tr in chorale_meta if md == "minor"], tier_cuts=(2,6))["piece_S"]
    u, pmw = stats.mannwhitneyu(maj_s[~np.isnan(maj_s)], min_s[~np.isnan(min_s)])
    print(f"  {v:8s} Major vs Minor Mann-Whitney p(PC S)={pmw:.3e}")
