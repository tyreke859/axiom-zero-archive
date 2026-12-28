import re, math, glob, datetime, numpy as np

# --- 1. GOES >= M1.0 dt > 6h within-AR central-meridian (|lon| <= 45) ---
flares = []
for fn in sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt")):
    with open(fn, errors="ignore") as f:
        for line in f:
            if len(line) < 65 or not line.startswith("31777"): continue
            pass

# Auto-detect line prefix from actual GOES files (they start with 5-digit station code e.g. 31777 or date)
flares = []
for fn in sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt")):
    with open(fn, errors="ignore") as f:
        for line in f:
            if len(line) < 65 or not re.match(r"^\d{5}\d{6}", line): continue
            try:
                yy = int(line[5:7]); mm = int(line[7:9]); dd = int(line[9:11])
                yr = 1900 + yy if yy >= 70 else 2000 + yy
                hhmm = line[23:27].strip()
                if len(hhmm) != 4 or not hhmm.isdigit(): hhmm = line[13:17].strip()
                if len(hhmm) != 4 or not hhmm.isdigit(): continue
                hh, mi = int(hhmm[:2]), int(hhmm[2:])
                extra_d = 1 if hh >= 24 else 0
                hh = hh % 24
                dt = datetime.datetime(yr, mm, dd, hh, mi) + datetime.timedelta(days=extra_d)
                t_hr = (dt - datetime.datetime(1996, 1, 1)).total_seconds() / 3600.0
                m_cls = re.search(r"([ABCMX])\s*(\d{2})", line[55:68])
                if not m_cls: continue
                cls_ch, num = m_cls.group(1), int(m_cls.group(2)) / 10.0
                flux = {'A':1e-8,'B':1e-7,'C':1e-6,'M':1e-5,'X':1e-4}[cls_ch] * num
                m_loc = re.search(r"([NS])(\d{2})([EW])(\d{2})", line[28:45])
                lon = int(m_loc.group(4)) * (1 if m_loc.group(3) == 'W' else -1) if m_loc else None
                m_ar = re.search(r"\b(\d{4,5})\b", line[75:92])
                ar = m_ar.group(1) if m_ar else None
                flares.append((t_hr, flux, ar, lon))
            except Exception:
                continue

flares.sort(key=lambda x: x[0])
m_flares = [x for x in flares if x[1] >= 1e-5]
print(f"GOES parsed: total={len(flares)}, >=M1.0={len(m_flares)}, with_AR={sum(1 for x in m_flares if x[2])}, with_|lon|<=45={sum(1 for x in m_flares if x[3] is not None and abs(x[3])<=45)}")

def test_goes_m1(flist, min_dt_hr, q=0.80, label=""):
    ts = np.array([x[0] for x in flist]); vs = np.array([x[1] for x in flist])
    g = np.diff(ts); qthr = np.quantile(vs, q)
    na = nb = 0
    for i in range(1, len(ts)-1):
        if vs[i] >= qthr and g[i-1] > min_dt_hr and g[i] > min_dt_hr:
            if g[i] < g[i-1]: na += 1
            elif g[i] > g[i-1]: nb += 1
    z = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    print(f"  {label:40s}: N={len(flist):4d} | dt>{min_dt_hr:4.1f}h M1 z={z:+5.2f} (na={na}, nb={nb})")

test_goes_m1(m_flares, 0.0, label="Full-disk >=M1.0 (all dt)")
test_goes_m1(m_flares, 6.0, label="Full-disk >=M1.0 (dt>6h)")
test_goes_m1(m_flares, 12.0, label="Full-disk >=M1.0 (dt>12h)")

by_ar = {}
for x in m_flares:
    if x[2]: by_ar.setdefault(x[2], []).append(x)

def test_within_ar(ar_dict, min_dt_hr, lon_max=None, q=0.80, label=""):
    all_vs = [x[1] for lst in ar_dict.values() for x in lst if (lon_max is None or (x[3] is not None and abs(x[3]) <= lon_max))]
    qthr = np.quantile(all_vs, q)
    na = nb = n_used = 0
    for ar, lst in ar_dict.items():
        sub = [x for x in lst if (lon_max is None or (x[3] is not None and abs(x[3]) <= lon_max))]
        if len(sub) < 3: continue
        sub.sort(key=lambda x: x[0])
        ts = np.array([x[0] for x in sub]); vs = np.array([x[1] for x in sub])
        g = np.diff(ts); n_used += len(sub)
        for i in range(1, len(ts)-1):
            if vs[i] >= qthr and g[i-1] > min_dt_hr and g[i] > min_dt_hr:
                if g[i] < g[i-1]: na += 1
                elif g[i] > g[i-1]: nb += 1
    z = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    print(f"  {label:40s}: N={n_used:4d} | dt>{min_dt_hr:4.1f}h M1 z={z:+5.2f} (na={na}, nb={nb})")

test_within_ar(by_ar, 0.0, lon_max=None, label="Within-AR >=M1.0 (all lon, all dt)")
test_within_ar(by_ar, 6.0, lon_max=None, label="Within-AR >=M1.0 (all lon, dt>6h)")
test_within_ar(by_ar, 6.0, lon_max=45,   label="Within-AR >=M1.0 (|lon|<=45, dt>6h)")
test_within_ar(by_ar, 12.0, lon_max=45,  label="Within-AR >=M1.0 (|lon|<=45, dt>12h)")

# --- 2. E. coli 'M' start-codon boundary control ---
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
seqs = []; cur = []
with open("/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna") as f:
    for line in f:
        line = line.strip()
        if not line: continue
        if line.startswith(">"):
            if cur: seqs.append("".join(cur)); cur = []
        else: cur.append(line.upper())
    if cur: seqs.append("".join(cur))
prots = []
for dna in seqs:
    aa = []
    for i in range(0, len(dna)-2, 3):
        c = CODON_TABLE.get(dna[i:i+3], '')
        if c == '*': break
        if c: aa.append(c)
    if len(aa) >= 60: prots.append("".join(aa))

for name, trim in [("Full N->C (incl pos 0)", 0), ("Interior N->C (pos >= 1)", 1), ("Interior N->C (pos >= 30, excl signal pep)", 30)]:
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    for p in prots:
        sub = p[trim:]
        pos = [i for i, c in enumerate(sub) if c == 'M']
        if len(pos) < 4: continue
        g = np.diff(pos)
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    print(f"E. coli 'M' {name:42s}: chi2={chi2:6.2f} (zm={zm:+5.2f}, zp={zp:+5.2f}, zt={zt:+5.2f})")
