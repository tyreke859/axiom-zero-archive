#!/usr/bin/env python3
"""LS-1: Gaussian Benford damping vs discrete/Zipf sharp-cutoff floor across archive datasets."""
import csv, glob, math, re, collections, numpy as np

def benford_stats(name, vals):
    x = np.asarray(vals, dtype=np.float64)
    x = x[np.isfinite(x) & (x > 0)]
    N = len(x)
    lx = np.log10(x)
    sigma = float(np.std(lx))
    c1 = abs(np.mean(np.exp(2j * np.pi * lx)))
    G1 = math.exp(-2.0 * math.pi**2 * sigma**2)
    noise = 1.0 / math.sqrt(N)
    d1 = np.clip(np.floor(10.0 ** (lx - np.floor(lx))).astype(int), 1, 9)
    obs_p = np.array([(d1 == d).mean() for d in range(1, 10)])
    ben_p = np.log10(1.0 + 1.0 / np.arange(1, 10))
    mad = float(np.mean(np.abs(obs_p - ben_p)))
    print(f"{name:34s} | N={N:7d} | sig={sigma:.3f} | |c1|={c1:.5f} | G1={G1:.2e} | 1/rtN={noise:.5f} | ratio={c1/max(G1,noise):6.2f}x | MAD={mad:.4f}")

if __name__ == "__main__":
    pops = []
    with open("/workspace/axiom-zero/notes/cycle74/sub-est2023.csv", encoding="latin1") as f:
        for row in csv.DictReader(f):
            if row.get("SUMLEV") == "162":
                try:
                    v = float(row["POPESTIMATE2023"])
                    if v > 0: pops.append(v)
                except: pass
    benford_stats("US Incorporated Places (2023)", pops)
    per, rad = [], []
    with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
        for row in csv.DictReader([l for l in f if not l.startswith("#")]):
            if row.get("koi_disposition") in ("CONFIRMED", "CANDIDATE"):
                try:
                    p = float(row["koi_period"]);  per.append(p) if p > 0 else None
                except: pass
                try:
                    pr = float(row["koi_prad"]); rad.append(pr) if pr > 0 else None
                except: pass
    benford_stats("Kepler KOI orbital periods", per)
    benford_stats("Kepler KOI planet radii", rad)
    wc = collections.Counter()
    for path in sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt")):
        with open(path, encoding="utf-8", errors="ignore") as f:
            wc.update(re.findall(r"[a-z]+", f.read().lower()))
    benford_stats("Gutenberg words (all, X>=1)", list(wc.values()))
    benford_stats("Gutenberg words (X>=10)", [v for v in wc.values() if v >= 10])
