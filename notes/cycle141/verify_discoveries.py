#!/usr/bin/env python3
import csv, math, struct, subprocess
from collections import defaultdict
import numpy as np

def rankdata(a):
    a = np.asarray(a, dtype=float)
    n = len(a); order = np.argsort(a, kind="mergesort"); ranks = np.empty(n, dtype=float); s = a[order]; i = 0
    while i < n:
        j = i
        while j + 1 < n and s[j + 1] == s[i]: j += 1
        ranks[order[i:j + 1]] = 0.5 * (i + j) + 1.0; i = j + 1
    return ranks

def pearsonr(x, y):
    x = np.asarray(x, dtype=float); y = np.asarray(y, dtype=float)
    x = x - np.mean(x); y = y - np.mean(y)
    den = math.sqrt(float(np.sum(x*x) * np.sum(y*y)))
    if den == 0: return 0.0, 1.0
    r = float(np.sum(x*y) / den)
    t = r * math.sqrt((len(x) - 2) / max(1e-15, 1 - r*r))
    return r, math.erfc(abs(t) / math.sqrt(2.0))

def spearmanr(x, y): return pearsonr(rankdata(x), rankdata(y))

# =========================================================================
# CHECK 1: LS-1 VOLCANO MATCHED-SAMPLE DURATION CONFOUND PROOF
# =========================================================================
print("=== CHECK 1: VOLCANO MATCHED-SAMPLE DURATION CONFOUND (1850-2026) ===")
def parse_date(y_s, m_s, d_s):
    if not y_s: return None
    try: y = float(y_s)
    except ValueError: return None
    m = int(m_s) if m_s and m_s.isdigit() and int(m_s) > 0 else 0
    d = int(d_s) if d_s and d_s.isdigit() and int(d_s) > 0 else 0
    frac = ((m - 1) * 30.4375 + ((d if d > 0 else 15) - 1)) / 365.25 if m > 0 else 0.5
    return y + frac

by_v = defaultdict(list)
with open("/workspace/axiom-zero/notes/cycle141/data/gvp_holocene_eruptions.csv", newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r.get("Activity_Type") != "Confirmed Eruption": continue
        ts = parse_date(r.get("StartDateYear"), r.get("StartDateMonth"), r.get("StartDateDay"))
        if ts is None or ts < 1850: continue
        te = parse_date(r.get("EndDateYear"), r.get("EndDateMonth"), r.get("EndDateDay"))
        vs = r.get("ExplosivityIndexMax", "").strip()
        vei = int(float(vs)) if vs != "" else None
        by_v[r["Volcano_Number"]].append((ts, te, vei))

for v in by_v: by_v[v].sort(key=lambda x: x[0])

# Matched triples: BOTH onset-to-onset AND end-to-onset positive, VEI known, duration >= 0
matched_v = defaultdict(list)
for v, evs in by_v.items():
    for i in range(1, len(evs) - 1):
        ts0, te0, _ = evs[i-1]
        ts1, te1, vei1 = evs[i]
        ts2, te2, _ = evs[i+1]
        if vei1 is None or te0 is None or te1 is None: continue
        da_on = ts1 - ts0; db_on = ts2 - ts1
        da_rep = ts1 - te0; db_rep = ts2 - te1
        dur = te1 - ts1
        if da_on > 0 and db_on > 0 and da_rep > 0 and db_rep > 0 and dur >= 0:
            matched_v[v].append((da_on, db_on, da_rep, db_rep, dur, vei1))

for mode_name, idx_a, idx_b in [("ONSET-TO-ONSET (matched)", 0, 1), ("END-TO-ONSET REPOSE (matched)", 2, 3)]:
    w_da, w_db, w_vei, w_lrat, w_dur = [], [], [], [], []
    n_vols = 0
    for v, trs in matched_v.items():
        if len(trs) < 10: continue
        vvei = np.array([x[5] for x in trs], dtype=float)
        if np.std(vvei) == 0: continue
        n_vols += 1
        lda = np.log([x[idx_a] for x in trs])
        ldb = np.log([x[idx_b] for x in trs])
        vdur = np.array([x[4] for x in trs], dtype=float)
        w_da.extend((lda - np.mean(lda)) / np.std(lda, ddof=1))
        w_db.extend((ldb - np.mean(ldb)) / np.std(ldb, ddof=1))
        w_vei.extend((vvei - np.mean(vvei)) / np.std(vvei, ddof=1))
        w_lrat.extend((ldb - lda) - np.mean(ldb - lda))
        w_dur.extend(rankdata(vdur) / len(vdur))
    rb, pb = spearmanr(w_vei, w_da)
    ra, pa = spearmanr(w_vei, w_db)
    rr, pr = spearmanr(w_vei, w_lrat)
    rd, pd = spearmanr(w_vei, w_dur)
    print(f"  {mode_name:32s} (N={len(w_vei)}, {n_vols} vols): rho_bef={rb:+.4f} (p={pb:.2e}), rho_aft={ra:+.4f} (p={pa:.2e}), rho_lrat_c={rr:+.4f} (p={pr:.2e}) | rho(VEI,dur)={rd:+.4f} (p={pd:.2e})")

# =========================================================================
# CHECK 2: LS-2 PROTEOME d>=6 GLOBAL GRADIENT vs LOCAL ORDER CONTROL
# =========================================================================
print("\n=== CHECK 2: PROTEOME d=2..5 & d>=6 GRADIENT CONTROL & CONSERVED PAIRS ===")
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

def load_prots(path, trim=30, min_len=120, max_n=5000):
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
                        if c in AA_TO_IDX: aa.append(AA_TO_IDX[c])
                    if len(aa) >= min_len:
                        prots.append(np.array(aa[trim:len(aa)-trim], dtype=np.int16))
                        if len(prots) >= max_n: break
                seq = []
            else: seq.append(line)
    return prots

def run_c_zlag(seqs, K=20):
    in_p, out_p = "/tmp/z_in2.bin", "/tmp/z_out2.bin"
    with open(in_p, "wb") as f:
        f.write(struct.pack("<ii", len(seqs), K))
        for arr in seqs:
            a16 = np.asarray(arr, dtype=np.int16)
            f.write(struct.pack("<i", len(a16))); f.write(a16.tobytes())
    subprocess.run(["/workspace/axiom-zero/notes/cycle141/zlag_fast", in_p, "0", out_p], check=True)
    with open(out_p, "rb") as f: raw = f.read()
    KK = K * K; off = 4 * KK * 8
    kf = np.frombuffer(raw[:off], dtype=np.int64).reshape(4, K, K)
    nt = np.frombuffer(raw[off:2*off], dtype=np.int64).reshape(4, K, K)
    with np.errstate(divide='ignore', invalid='ignore'):
        Z = np.where(nt > 0, (2.0 * kf - nt) / np.sqrt(nt.astype(float)), 0.0)
    return Z

tri_aa = [(a, b) for a in range(20) for b in range(a+1, 20)]

# Global N-half vs C-half gradient g(A) for E. coli & H. sapiens & M. jannaschii
rng = np.random.default_rng(7)
for sp_name, sp_path in [("E.coli", SPECIES[0][1]), ("M.jannaschii", SPECIES[3][1]), ("H.sapiens", SPECIES[6][1])]:
    prots = load_prots(sp_path, trim=30, min_len=120)
    Z = run_c_zlag(prots)
    # Compute global N-to-C gradient g(a) = mean(relative_pos in [0,1]) - 0.5
    pos_sum = np.zeros(20); cnt = np.zeros(20)
    for p in prots:
        rel = np.linspace(0.0, 1.0, len(p))
        for a in range(20):
            m = (p == a)
            pos_sum[a] += np.sum(rel[m]); cnt[a] += np.sum(m)
    g = pos_sum / np.maximum(1, cnt) - 0.5  # >0 means C-enriched, <0 means N-enriched
    # If A is N-enriched (g[A]<0) and B is C-enriched (g[B]>0), then B is ahead of A -> Z_lag(A,B) > 0!
    # So gradient predictor is g[B] - g[A]!
    g_pred = np.array([g[b] - g[a] for a, b in tri_aa])
    z_d25 = np.array([Z[2, a, b] for a, b in tri_aa])
    z_d6  = np.array([Z[3, a, b] for a, b in tri_aa])
    r25, p25 = pearsonr(g_pred, z_d25)
    r6,  p6  = pearsonr(g_pred, z_d6)

    # Control: shuffle each protein within 30-aa non-overlapping windows (preserves global gradient, kills local order)
    shuf_prots = []
    for p in prots:
        q = p.copy()
        for start in range(0, len(q), 30):
            rng.shuffle(q[start:start+30])
        shuf_prots.append(q)
    Zs = run_c_zlag(shuf_prots)
    rms_obs = [math.sqrt(float(np.mean([Z[bi,a,b]**2 for a,b in tri_aa]))) for bi in range(4)]
    rms_shf = [math.sqrt(float(np.mean([Zs[bi,a,b]**2 for a,b in tri_aa]))) for bi in range(4)]

    # Stricter trim [80, L-80) on L>=240
    p80 = load_prots(sp_path, trim=80, min_len=240)
    Z80 = run_c_zlag(p80)
    rms_80 = [math.sqrt(float(np.mean([Z80[bi,a,b]**2 for a,b in tri_aa]))) for bi in range(4)]
    print(f"  {sp_name:12s}: grad_R2(d2-5)={r25**2:.3f} (r={r25:+.3f}), grad_R2(d>=6)={r6**2:.3f} (r={r6:+.3f})")
    print(f"    rmsZ obs [ALL/d1/d2-5/d>=6]: {rms_obs[0]:.2f}/{rms_obs[1]:.2f}/{rms_obs[2]:.2f}/{rms_obs[3]:.2f} | 30aa-shuf: {rms_shf[0]:.2f}/{rms_shf[1]:.2f}/{rms_shf[2]:.2f}/{rms_shf[3]:.2f} | trim80(n={len(p80)}): {rms_80[0]:.2f}/{rms_80[1]:.2f}/{rms_80[2]:.2f}/{rms_80[3]:.2f}")

# Top 10 universally conserved d=2..5 pairs across ALL 7 species!
all_Z25 = []
for sp_name, sp_path in SPECIES:
    Z = run_c_zlag(load_prots(sp_path, trim=30, min_len=120))
    all_Z25.append(Z[2])
all_Z25 = np.array(all_Z25)  # (7, 20, 20)
cons = []
for a, b in tri_aa:
    vals = all_Z25[:, a, b]
    same_sign = int(np.sum(vals > 0)) if np.mean(vals) > 0 else int(np.sum(vals < 0))
    cons.append((abs(np.mean(vals)), float(np.mean(vals)), same_sign, AAS[a], AAS[b], [round(float(x), 1) for x in vals]))
cons.sort(reverse=True)
print("\nTop 10 universally conserved d=2..5 AA pairs across ALL 7 species (Bacteria+Archaea+Eukarya):")
for _, mn, ss, a, b, vals in cons[:10]:
    direction = f"{a}->{b}" if mn > 0 else f"{b}->{a}"
    print(f"  {direction:5s} meanZ={mn:+5.2f} ({ss}/7 same sign) | {[v if mn>0 else -v for v in vals]}")

# =========================================================================
# CHECK 3: LS-4 PRIME GAPS 3-GAP chi2 = 70.22 MYSTERY
# =========================================================================
print("\n=== CHECK 3: PRIME GAPS 3-GAP chi2 = 70.22 DECOMPOSITION ===")
LIMIT = 7_400_000
sieve = np.ones(LIMIT + 1, dtype=bool); sieve[:2] = False
for i in range(2, int(LIMIT**0.5) + 1):
    if sieve[i]: sieve[i*i::i] = False
primes = np.where(sieve)[0][:500_000]

def detail_3gap(g, label):
    g1, g2, g3 = g[:-2], g[1:-1], g[2:]
    ok = (g1 != g2) & (g2 != g3) & (g1 != g3)
    g1, g2, g3 = g1[ok], g2[ok], g3[ok]
    c0 = int(np.sum((g1 < g2) & (g2 < g3))); c5 = int(np.sum((g3 < g2) & (g2 < g1)))
    c1 = int(np.sum((g1 < g3) & (g3 < g2))); c3 = int(np.sum((g2 < g3) & (g3 < g1)))
    c2 = int(np.sum((g2 < g1) & (g1 < g3))); c4 = int(np.sum((g3 < g1) & (g1 < g2)))
    z05 = (c0 - c5) / math.sqrt(c0 + c5)
    z13 = (c1 - c3) / math.sqrt(c1 + c3)
    z24 = (c2 - c4) / math.sqrt(c2 + c4)
    chi2 = z05**2 + z13**2 + z24**2
    print(f"  {label:32s}: chi2={chi2:6.2f} | (123 vs 321) z={z05:+6.2f} ({c0} vs {c5}) | (132 vs 231) z={z13:+6.2f} ({c1} vs {c3}) | (213 vs 312) z={z24:+6.2f} ({c2} vs {c4})")

detail_3gap(np.diff(primes[100:]), "All primes p_101..p_500k")
detail_3gap(np.diff(primes[100_000:]), "Late primes p_100k..p_500k")
# Check by starting residue p[i] mod 6!!
pg = np.diff(primes[100:])
p_start = primes[100:-3]
for r in [1, 5]:
    mask = (p_start % 6 == r)
    g1, g2, g3 = pg[:-2][mask], pg[1:-1][mask], pg[2:][mask]
    ok = (g1 != g2) & (g2 != g3) & (g1 != g3)
    g1, g2, g3 = g1[ok], g2[ok], g3[ok]
    c0 = int(np.sum((g1 < g2) & (g2 < g3))); c5 = int(np.sum((g3 < g2) & (g2 < g1)))
    c1 = int(np.sum((g1 < g3) & (g3 < g2))); c3 = int(np.sum((g2 < g3) & (g3 < g1)))
    c2 = int(np.sum((g2 < g1) & (g1 < g3))); c4 = int(np.sum((g3 < g1) & (g1 < g2)))
    z05 = (c0 - c5) / math.sqrt(c0 + c5); z13 = (c1 - c3) / math.sqrt(c1 + c3); z24 = (c2 - c4) / math.sqrt(c2 + c4)
    print(f"  p_start == {r} (mod 6)             : chi2={z05**2+z13**2+z24**2:6.2f} | z05={z05:+6.2f} | z13={z13:+6.2f} | z24={z24:+6.2f}")
detail_3gap(np.diff(primes[primes % 10 == 1]), "p == 1 (mod 10)")
detail_3gap(np.diff(primes[primes % 10 == 3]), "p == 3 (mod 10)")
