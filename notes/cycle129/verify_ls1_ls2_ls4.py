import numpy as np, csv
from collections import Counter

# 1. LS-1: Exact q=8 gap-by-gap cancellation & HL exponential model
s = np.ones(90_000_001, dtype=bool); s[:2] = False
for i in range(2, int(90_000_000**0.5) + 1):
    if s[i]: s[i*i::i] = False
primes = np.flatnonzero(s)
sub = primes[primes >= 10_000_000]
gs = np.diff(sub)
print("=== 1. q=8 Gap-by-Gap Breakdown (p in [10M, 90M]) ===")
tot2 = tot6 = 0
for k in range(10):
    g2, g6 = 8*k + 2, 8*k + 6
    c2, c6 = int(np.sum(gs == g2)), int(np.sum(gs == g6))
    tot2 += c2; tot6 += c6
    print(f"  k={k}: g={g2:>2} ({c2:>7,}) vs g={g6:>2} ({c6:>7,}) diff={c2-c6:>+8,} cum={tot2-tot6:>+8,}")
all2, all6 = int(np.sum(gs % 8 == 2)), int(np.sum(gs % 8 == 6))
print(f"  TOTAL: g=2(8)={all2:,} vs g=6(8)={all6:,}, diff={all2-all6:+,}, z={(all2-all6)/np.sqrt(all2+all6):+.2f}")

# 2. LS-4: Urban areas k*s_k, TC genesis, Kepler >=4p within- vs across-system shuffle
rng = np.random.default_rng(42)
ua_pops = []
with open("/workspace/axiom-zero/notes/cycle75/ua2020.csv") as f:
    for row in csv.DictReader(f):
        for col in ["POP", "POP20", "pop", "POPULATION"]:
            if col in row and row[col]:
                try:
                    v = float(row[col].replace(",",""))
                    if v > 0: ua_pops.append(v); break
                except: pass
ua_pops = np.sort(ua_pops)[::-1][:500]
ua_s = -np.diff(np.log(ua_pops))
ks = np.arange(1, len(ua_s) + 1)
ua_norm = (ks * ua_s)[ua_s > 0]
rt_n = np.minimum(ua_norm[:-1], ua_norm[1:]) / np.maximum(ua_norm[:-1], ua_norm[1:])
sh_n = [np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])) for g in (rng.permutation(ua_norm) for _ in range(500))]
print(f"US Urban Areas k*s_k (n={len(rt_n)}): <r_obs>={rt_n.mean():.5f} +/- {rt_n.std(ddof=1)/np.sqrt(len(rt_n)):.5f}, <r_shuf>={np.mean(sh_n):.5f}, z={(rt_n.mean()-np.mean(sh_n))/np.std(sh_n,ddof=1):+.2f}")

ts_tc = []
with open("/workspace/axiom-zero/notes/cycle89/genesis.csv") as f:
    for row in csv.DictReader(f):
        if row["def"] == "usa":
            try: ts_tc.append(float(row["t"]))
            except: pass
tc_gaps = np.diff(np.sort(ts_tc))
tc_gaps = tc_gaps[tc_gaps > 0]
rt_tc = np.minimum(tc_gaps[:-1], tc_gaps[1:]) / np.maximum(tc_gaps[:-1], tc_gaps[1:])
sh_tc = [np.mean(np.minimum(g[:-1], g[1:]) / np.maximum(g[:-1], g[1:])) for g in (rng.permutation(tc_gaps) for _ in range(200))]
print(f"TC genesis global dt (n={len(rt_tc)}): <r_obs>={rt_tc.mean():.5f} +/- {rt_tc.std(ddof=1)/np.sqrt(len(rt_tc)):.5f}, <r_shuf>={np.mean(sh_tc):.5f}, z={(rt_tc.mean()-np.mean(sh_tc))/np.std(sh_tc,ddof=1):+.2f}")
