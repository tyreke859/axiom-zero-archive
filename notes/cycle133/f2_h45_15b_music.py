import glob, math, re
import numpy as np

# =========================================================================
# F2 (Cycle 133): H45.15b Survivor Follow-up — Bach 370 vs Josquin & Dufay
# =========================================================================

NOTE_BASE = {'c':0,'d':2,'e':4,'f':5,'g':7,'a':9,'b':11}

def parse_kern_pitch(tok):
    if 'r' in tok or tok == '.' or '[' not in tok and ']' in tok:
        pass
    if 'r' in tok or tok == '.': return None
    # Skip tied continuations (_ or ] without [) so we count genuine note ONSETS!
    if '_' in tok or (']' in tok and '[' not in tok):
        return None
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

def load_corpus_rich(pattern):
    pieces = []
    for fp in sorted(glob.glob(pattern)):
        with open(fp, errors="replace") as f:
            cols = None; steps = []; last_bass = None
            for line in f:
                line = line.strip()
                if not line or line.startswith('!'): continue
                parts = line.split('\t')
                if line.startswith('**'):
                    cols = [i for i, p in enumerate(parts) if p == '**kern']
                    continue
                if cols is None or line.startswith('*') or line.startswith('='): continue
                has_fermata = any(';' in parts[col] for col in cols if col < len(parts))
                voice_p = []
                for ci, col in enumerate(cols):
                    if col < len(parts):
                        tok = parts[col].split()[0]
                        p = parse_kern_pitch(tok)
                        if p is not None:
                            voice_p.append((ci, p))
                            if ci == 0: last_bass = p
                if voice_p or has_fermata:
                    steps.append((voice_p, has_fermata))
            if len(steps) >= 40 and last_bass is not None:
                pieces.append((fp.split('/')[-1], len(cols), steps, last_bass % 12))
    return pieces

def gap_metrics(gaps_list):
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    npos = nneg = 0
    r_vals = []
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
        return 0, math.nan, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
    rv = np.concatenate(r_vals)
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    s_inc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return n3, float(np.mean(rv)), chi2, zm, zp, zt, a3, s_inc

bach = load_corpus_rich("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn")
jos = load_corpus_rich("/workspace/axiom-zero/notes/cycle128/data/jrp/Jos/*.krn")
duf = load_corpus_rich("/workspace/axiom-zero/notes/cycle128/data/jrp/Duf/*.krn")
print(f"Loaded corpora: Bach={len(bach)}, Josquin={len(jos)}, Dufay={len(duf)}")

DEG_NAME = {0:"0:Tonic", 2:"2:Maj2", 4:"4:Maj3", 5:"5:P4", 7:"7:Dom", 9:"9:Maj6", 11:"11:Lead"}
KEY_PCS = [0, 2, 4, 5, 7, 9, 11]

# -------------------------------------------------------------------------
# F2a: Representation Control — Chord-Collapsed (unique PC per t_step) vs Single Voices
# -------------------------------------------------------------------------
def eval_collapsed(pieces, label, interior=False, excise_fermata=0):
    print(f"\n--- {label} (interior={interior}, excise_fermata=+-{excise_fermata}) ---")
    for pc in KEY_PCS:
        gaps_list = []
        for _, _, steps, tonic in pieces:
            L = len(steps)
            lo = int(0.15 * L) if interior else 0
            hi = int(0.85 * L) if interior else L
            # Build fermata mask
            f_idx = {i for i, (_, hf) in enumerate(steps) if hf}
            pos = []
            for t in range(lo, hi):
                if excise_fermata > 0 and any(abs(t - fi) <= excise_fermata for fi in f_idx):
                    continue
                pcs = {(p - tonic) % 12 for _, p in steps[t][0]}
                if pc in pcs:
                    pos.append(t)
            if len(pos) >= 6:
                gaps_list.append(np.diff(pos))
        n3, r, c2, zm, zp, zt, a3, si = gap_metrics(gaps_list)
        print(f"  {DEG_NAME[pc]:<8} | N3={n3:6d} | chi2_3={c2:6.2f} (z={zm:+.1f},{zp:+.1f},{zt:+.1f}) | A3={a3:.4f} | S_inc={si:+.4f} | <r>={r:.4f}")

print("=== F2a & F2b: Chord-Collapsed Unique-PC Time-Step Gaps (NO voice interleaving!) ===")
eval_collapsed(bach, "Bach 370 — Full", interior=False, excise_fermata=0)
eval_collapsed(bach, "Bach 370 — Interior 15-85%", interior=True, excise_fermata=0)
eval_collapsed(bach, "Bach 370 — Interior + Excise Fermata +-2", interior=True, excise_fermata=2)
eval_collapsed(bach, "Bach 370 — Interior + Excise Fermata +-4", interior=True, excise_fermata=4)
eval_collapsed(jos,  "Josquin JRP — Interior 15-85%", interior=True, excise_fermata=0)
eval_collapsed(duf,  "Dufay JRP — Interior 15-85%", interior=True, excise_fermata=0)

print("\n=== F2a (Part 2): Individual Voices in Bach 370 (Interior 15-85%, note-index gaps) ===")
vnames = {0: "Bass", 1: "Tenor", 2: "Alto", 3: "Soprano"}
for vi in range(4):
    print(f"  -- Voice {vi}: {vnames[vi]} (interior 15-85%) --")
    for pc in [0, 5, 7, 11]:
        gaps_list = []
        for _, ncols, steps, tonic in bach:
            if ncols < 4: continue
            seq = []
            for vp, _ in steps:
                for ci, p in vp:
                    if ci == vi:
                        seq.append((p - tonic) % 12)
            L = len(seq)
            sub = np.array(seq[int(0.15*L):int(0.85*L)], dtype=np.int8)
            pos = np.flatnonzero(sub == pc)
            if len(pos) >= 6:
                gaps_list.append(np.diff(pos))
        n3, r, c2, zm, zp, zt, a3, si = gap_metrics(gaps_list)
        print(f"    {DEG_NAME[pc]:<8} | N3={n3:5d} | chi2_3={c2:6.2f} (z={zm:+.1f},{zp:+.1f},{zt:+.1f}) | A3={a3:.4f} | S_inc={si:+.4f} | <r>={r:.4f}")

print("\n=== F2a (Part 3): Individual Voices in Bach 370 (Interior 15-85%, excise fermata +-2) ===")
for vi in [0, 3]:
    print(f"  -- Voice {vi}: {vnames[vi]} (interior 15-85%, excise fermata +-2) --")
    for pc in [0, 7]:
        gaps_list = []
        for _, ncols, steps, tonic in bach:
            if ncols < 4: continue
            L = len(steps)
            lo, hi = int(0.15*L), int(0.85*L)
            f_idx = {i for i, (_, hf) in enumerate(steps) if hf}
            pos = []
            for t in range(lo, hi):
                if any(abs(t - fi) <= 2 for fi in f_idx): continue
                for ci, p in steps[t][0]:
                    if ci == vi and (p - tonic) % 12 == pc:
                        pos.append(t)
            if len(pos) >= 6:
                gaps_list.append(np.diff(pos))
        n3, r, c2, zm, zp, zt, a3, si = gap_metrics(gaps_list)
        print(f"    {DEG_NAME[pc]:<8} | N3={n3:5d} | chi2_3={c2:6.2f} (z={zm:+.1f},{zp:+.1f},{zt:+.1f}) | A3={a3:.4f} | S_inc={si:+.4f}")
