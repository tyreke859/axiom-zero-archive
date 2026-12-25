import csv, math
import numpy as np

# 1. Check IBTrACS 3-gap chi2_3 across definitions (usa, any, td) and split-half (1980-2001 vs 2002-2023)
def c3(ts):
    ts = np.sort(ts)
    g = np.diff(ts); g = g[g > 0]
    s1, s2, s3 = g[:-2], g[1:-1], g[2:]
    def pz(a, b): return (a - b)/math.sqrt(a+b) if (a+b)>0 else 0.0
    zm = pz(int(np.sum((s1<s2)&(s2<s3))), int(np.sum((s1>s2)&(s2>s3))))
    zp = pz(int(np.sum((s1<s3)&(s3<s2))), int(np.sum((s3<s1)&(s1<s2))))
    zt = pz(int(np.sum((s2<s1)&(s1<s3))), int(np.sum((s2<s3)&(s3<s1))))
    return len(g), zm*zm+zp*zp+zt*zt, zm, zp, zt

print("=== VERIFY 1: IBTrACS 3-gap chi2_3 by definition and split-half ===")
by_def = {}
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    for r in csv.DictReader(f):
        by_def.setdefault(r["def"], []).append((int(r["season"]), float(r["t"])))

for d in ["usa", "any", "td"]:
    rows = by_def.get(d, [])
    ts_all = [t for _, t in rows]
    ts_h1 = [t for yr, t in rows if yr <= 2001]
    ts_h2 = [t for yr, t in rows if yr >= 2002]
    print(f"  def={d:<3} ALL (N={len(ts_all):4d}): chi2={c3(ts_all)[1]:6.2f} (zm={c3(ts_all)[2]:+.2f} zp={c3(ts_all)[3]:+.2f} zt={c3(ts_all)[4]:+.2f})")
    print(f"         <=2001 (N={len(ts_h1):4d}): chi2={c3(ts_h1)[1]:6.2f} (zm={c3(ts_h1)[2]:+.2f} zp={c3(ts_h1)[3]:+.2f} zt={c3(ts_h1)[4]:+.2f})")
    print(f"         >=2002 (N={len(ts_h2):4d}): chi2={c3(ts_h2)[1]:6.2f} (zm={c3(ts_h2)[2]:+.2f} zp={c3(ts_h2)[3]:+.2f} zt={c3(ts_h2)[4]:+.2f})")

# 2. Check KPY vs YPK per species (C2H2 zinc-finger hypothesis)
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
SPECIES = [
    ("E.coli",       "/workspace/axiom-zero/notes/cycle126/data/ecoli_cds.fna"),
    ("B.subtilis",   "/workspace/axiom-zero/notes/cycle127/data/bsubtilis_cds.fna"),
    ("B.theta",      "/workspace/axiom-zero/notes/cycle128/data/btheta_cds.fna"),
    ("M.jannaschii", "/workspace/axiom-zero/notes/cycle127/data/mjannaschii_cds.fna"),
    ("H.volcanii",   "/workspace/axiom-zero/notes/cycle127/data/hvolcanii_cds.fna"),
    ("S.cerevisiae", "/workspace/axiom-zero/notes/cycle127/data/scerevisiae_cds.fna"),
    ("H.sapiens",    "/workspace/axiom-zero/notes/cycle127/data/hsapiens_ccds.fna"),
]
print("\n=== VERIFY 2: KPY vs YPK per species (C2H2 zinc-finger TGEKPY check) ===")
for sp, path in SPECIES:
    seqs, cur = [], []
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith(">"):
                if cur: seqs.append("".join(cur).upper()); cur = []
            else: cur.append(line)
        if cur: seqs.append("".join(cur).upper())
    kpy = ypk = tgekpy = 0
    for s in seqs:
        if len(s) < 450 or len(s) % 3 != 0: continue
        aa = [CODON.get(s[i:i+3]) for i in range(0, len(s)-3, 3)]
        if None in aa or '*' in aa or len(aa) < 150: continue
        p = "".join(aa[50:-50])
        kpy += p.count("KPY"); ypk += p.count("YPK"); tgekpy += p.count("GEKPY")
    print(f"  {sp:<13} | KPY={kpy:5d} YPK={ypk:5d} log2={math.log2((kpy+0.5)/(ypk+0.5)):+.3f} | GEKPY={tgekpy:5d}")
