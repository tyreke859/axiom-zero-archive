import csv, math, glob, re
import numpy as np

R_POIS = 2.0 * math.log(2.0) - 1.0

def gap_stats(g):
    g = np.asarray(g, dtype=np.float64)
    g = g[g > 0]
    r = np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])
    rm, rse = float(np.mean(r)), float(np.std(r, ddof=1)/math.sqrt(len(r)))
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    def pz(a, b): return (a - b)/math.sqrt(a+b) if (a+b)>0 else 0.0
    zm = pz(int(np.sum((s1<s2)&(s2<s3))), int(np.sum((s1>s2)&(s2>s3))))
    zp = pz(int(np.sum((s1<s3)&(s3<s2))), int(np.sum((s3<s1)&(s1<s2))))
    zt = pz(int(np.sum((s2<s1)&(s1<s3))), int(np.sum((s2<s3)&(s3<s1))))
    return len(g), rm, (rm-R_POIS)/rse, zm*zm+zp*zp+zt*zt, zm, zp, zt

print("=== DIAGNOSTIC 1: IBTrACS 6-hour Quantization & Hemisphere Split ===")
tc_all, tc_nh, tc_sh = [], [], []
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    for row in csv.DictReader(f):
        if row.get("def") == "usa":
            t = float(row["t"]); b = row["basin"]
            tc_all.append(t)
            if b in ("NA", "EP", "WP", "NI"): tc_nh.append(t)
            else: tc_sh.append(t)
tc_all = np.sort(tc_all); tc_nh = np.sort(tc_nh); tc_sh = np.sort(tc_sh)
print("  Raw exact-tie count (dt==0) in GLOBAL:", int(np.sum(np.diff(tc_all) == 0)), "/", len(tc_all)-1)
print("  Raw GLOBAL:", gap_stats(np.diff(tc_all)))
print("  Raw NH only:", gap_stats(np.diff(tc_nh)))
print("  Raw SH only:", gap_stats(np.diff(tc_sh)))

rng = np.random.default_rng(13105)
# Jitter by Uniform(-0.125, +0.125) days (exact de-quantization of 6-hour synoptic timestamps!)
j_r, j_c2, j_zm, j_zp, j_zt = [], [], [], [], []
for _ in range(200):
    tj = np.sort(tc_all + rng.uniform(-0.125, 0.125, size=len(tc_all)))
    _, rm, zr, c2, zm, zp, zt = gap_stats(np.diff(tj))
    j_r.append(rm); j_c2.append(c2); j_zm.append(zm); j_zp.append(zp); j_zt.append(zt)
print(f"  De-quantized GLOBAL (+-3h jitter, 200 reps): <r>={np.mean(j_r):.5f} (vs R_POIS={R_POIS:.5f}), chi2_3 mean={np.mean(j_c2):.2f} median={np.median(j_c2):.2f} (zm={np.mean(j_zm):+.2f} zp={np.mean(j_zp):+.2f} zt={np.mean(j_zt):+.2f})")

# Also test 6-hour QUANTIZED DOY-matched Poisson null!
doy_obs = np.mod(tc_all, 365.2425)
hist, _ = np.histogram(doy_obs, bins=365, range=(0.0, 365.2425))
hist_sm = np.convolve(np.concatenate([hist[-3:], hist, hist[:3]]), np.ones(7)/7.0, mode='valid')
probs = hist_sm / np.sum(hist_sm)
q_r, q_c2 = [], []
for _ in range(200):
    yrs = rng.integers(0, 44, size=len(tc_all))
    days = rng.choice(365, size=len(tc_all), p=probs) + rng.random(len(tc_all))
    sim_t = np.sort(np.round((yrs * 365.2425 + days) * 4.0) / 4.0) # 6-hour quantized!
    _, rm, _, c2, _, _, _ = gap_stats(np.diff(sim_t))
    q_r.append(rm); q_c2.append(c2)
print(f"  6h-QUANTIZED DOY-Poisson Null (200 reps): <r>={np.mean(q_r):.5f} ± {np.std(q_r):.5f}, chi2_3 mean={np.mean(q_c2):.2f} 95th={np.percentile(q_c2,95):.2f}")

print("\n=== DIAGNOSTIC 2: Bach 370 SATB Voice Superposition with RANDOM Tie-Breaking ===")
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

bach_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle127/data/bach370/kern/*.krn"))
chorales = []
for fp in bach_files:
    with open(fp, errors='replace') as f:
        cols = None; v_events = None; t_step = 0
        for line in f:
            line = line.strip()
            if not line or line.startswith('!'): continue
            parts = line.split('\t')
            if line.startswith('**'):
                cols = [i for i, p in enumerate(parts) if p == '**kern']
                v_events = [[] for _ in cols]; continue
            if cols is None or line.startswith('*') or line.startswith('='): continue
            t_step += 1
            for ci, col in enumerate(cols):
                if col < len(parts):
                    p = parse_kern_pitch(parts[col].split()[0])
                    if p is not None: v_events[ci].append((t_step, p))
        if v_events and len(v_events) == 4 and all(len(v) >= 20 for v in v_events):
            chorales.append(v_events)

from itertools import combinations
for K in [1, 2, 3, 4]:
    n_pos = n_neg = 0
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    combs = list(combinations(range(4), K))
    for ch in chorales:
        for comb in combs:
            ev = []
            for vi in comb:
                for ts, p in ch[vi]:
                    ev.append((ts, float(rng.random()), p)) # random tie-breaking!
            ev.sort()
            pitches = np.array([e[2] for e in ev], dtype=np.float64)
            d = np.diff(pitches)
            n_pos += int(np.sum(d > 0)); n_neg += int(np.sum(d < 0))
            s1, s2, s3 = pitches[:-2], pitches[1:-1], pitches[2:]
            c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
            c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
            c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    nc = len(combs)
    S_inc = (n_pos - n_neg) / (n_pos + n_neg)
    z_s = (n_pos - n_neg) / math.sqrt((n_pos + n_neg) * nc)
    def pz(a, b): return (a - b)/math.sqrt(a+b) if (a+b)>0 else 0.0
    chi2 = pz(c123/nc, c321/nc)**2 + pz(c132/nc, c231/nc)**2 + pz(c213/nc, c312/nc)**2
    n3 = (c123+c321+c132+c231+c213+c312)/nc
    print(f"  K={K} voices (random ties) | S_inc={S_inc:+.5f} (z={z_s:+6.2f}) | chi2_3={chi2:7.2f} A3={math.sqrt(chi2/n3):.5f}")
