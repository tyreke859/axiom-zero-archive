#!/usr/bin/env python3
import re, math
from collections import Counter
import numpy as np

def z_pair(a, b):
    return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0

def r_ratio_mean(gaps):
    if len(gaps) < 2: return np.nan
    g1, g2 = gaps[:-1], gaps[1:]
    mx = np.maximum(g1, g2)
    mn = np.minimum(g1, g2)
    return float(np.mean(mn / mx))

print("=== LS-3A (H45.39): Moby-Dick Word-Scale 3-Gap Reversibility & SS<=5 Persistence ===")
with open("/workspace/axiom-zero/notes/cycle139/moby_dick.txt", errors="ignore") as f:
    txt = f.read()
# Strip Gutenberg header/footer if present
s_idx = txt.find("CHAPTER 1. Loomings.")
e_idx = txt.find("End of the Project Gutenberg")
if s_idx != -1: txt = txt[s_idx: e_idx if e_idx != -1 else len(txt)]
words = re.findall(r"[a-z]+", txt.lower())
N_w = len(words)
cnt = Counter(words)
top30 = [w for w, _ in cnt.most_common(30)]
print(f"Total word tokens: {N_w}, unique: {len(cnt)}")

rng = np.random.default_rng(42)
rows = []
n_break = 0
for w in top30:
    pos = np.array([i for i, tok in enumerate(words) if tok == w], dtype=np.int64)
    g = np.diff(pos)
    c123=c321=c132=c231=c213=c312=0
    if len(g) >= 3:
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 = int(np.sum((s1<s2)&(s2<s3))); c321 = int(np.sum((s1>s2)&(s2>s3)))
        c132 = int(np.sum((s1<s3)&(s3<s2))); c231 = int(np.sum((s3<s1)&(s1<s2)))
        c213 = int(np.sum((s2<s1)&(s1<s3))); c312 = int(np.sum((s2<s3)&(s3<s1)))
    z1, z2, z3 = z_pair(c123, c321), z_pair(c132, c231), z_pair(c213, c312)
    chi2 = z1*z1 + z2*z2 + z3*z3
    if chi2 > 15.0: n_break += 1
    r_obs = r_ratio_mean(g)
    # Shuffle gaps 20 times for r_perm -> dord = r_obs - r_perm
    r_perms = [r_ratio_mean(rng.permutation(g)) for _ in range(20)]
    dord = r_obs - float(np.mean(r_perms))
    # excess_adjacent_SS <= 5 (normalized by word mean gap? Wait: use both <=5 tokens AND <= 0.25*mean_gap)
    p_s = float(np.mean(g <= 5))
    p_ss = float(np.mean((g[:-1] <= 5) & (g[1:] <= 5)))
    ex_ss5 = p_ss - p_s * p_s
    med_g = float(np.median(g))
    p_sm = float(np.mean(g <= 0.5 * med_g))
    p_ssm = float(np.mean((g[:-1] <= 0.5 * med_g) & (g[1:] <= 0.5 * med_g)))
    ex_ss_rel = p_ssm - p_sm * p_sm
    rows.append((w, len(pos), chi2, z1, dord, ex_ss5, ex_ss_rel))

print(f"Words with chi2 > 15: {n_break}/30 (max chi2 = {max(r[2] for r in rows):.2f} for '{max(rows, key=lambda r: r[2])[0]}')")
dords = np.array([r[4] for r in rows])
ss5s = np.array([r[5] for r in rows])
ssrels = np.array([r[6] for r in rows])
r2_ss5 = float(np.corrcoef(dords, ss5s)[0, 1]**2)
r2_ssrel = float(np.corrcoef(dords, ssrels)[0, 1]**2)
print(f"Q2 (dord > 0): {int(np.sum(dords > 0))}/30, mean dord = {np.mean(dords):+.5f}")
print(f"R^2(dord, excess_SS<=5) = {r2_ss5:.3f}, R^2(dord, excess_SS<=0.5*med) = {r2_ssrel:.3f}")
print("Top 8 by chi2:")
for r in sorted(rows, key=lambda x: -x[2])[:8]:
    print(f"  {r[0]:10s} N={r[1]:5d} chi2={r[2]:6.2f} zm={r[3]:+5.2f} dord={r[4]:+.5f} ex_ss5={r[5]:+.4f} ex_ssrel={r[6]:+.4f}")

print("\n=== LS-3B (H45.39): Collatz 3n+1 vs 3n-1 Marked M1 on Number Line (n=1..200,000) ===")
def stopping_times(N, sign=+1):
    # Compute total stopping time to reach a cycle (or 1) for 3n+sign
    # For 3n-1, known cycles: 1->2->1, 5->14->7->20->10->5, 17->50->25->74->...->17
    cyc_set = {1} if sign == +1 else {1, 5, 17}
    memo = {}
    out = np.zeros(N + 1, dtype=np.int32)
    for n in range(1, N + 1):
        x = n
        steps = 0
        seen = set()
        while x not in cyc_set:
            if x <= N and out[x] > 0:
                steps += int(out[x])
                break
            if x in memo:
                steps += memo[x]
                break
            if x in seen: # unknown cycle safety
                break
            seen.add(x)
            if x & 1:
                x = 3 * x + sign
            else:
                x >>= 1
            steps += 1
        out[n] = steps
    return out[1:]

for label, sgn in [("Collatz 3n+1", +1), ("Collatz 3n-1", -1)]:
    st = stopping_times(200000, sign=sgn)
    for pct in [90.0, 95.0]:
        thr = float(np.quantile(st, pct / 100.0))
        idx = np.where(st >= thr)[0] + 1
        ev_v = st[idx - 1]
        gaps = np.diff(idx)
        c123=c321=c132=c231=c213=c312=0
        s1, s2, s3 = gaps[:-2], gaps[1:-1], gaps[2:]
        c123 = int(np.sum((s1<s2)&(s2<s3))); c321 = int(np.sum((s1>s2)&(s2>s3)))
        c132 = int(np.sum((s1<s3)&(s3<s2))); c231 = int(np.sum((s3<s1)&(s1<s2)))
        c213 = int(np.sum((s2<s1)&(s1<s3))); c312 = int(np.sum((s2<s3)&(s3<s1)))
        z1 = z_pair(c123, c321)
        chi2 = z1**2 + z_pair(c132, c231)**2 + z_pair(c213, c312)**2
        q80 = float(np.quantile(ev_v, 0.80))
        na = nb = 0
        for i in range(1, len(idx) - 1):
            if ev_v[i] >= q80:
                db = idx[i] - idx[i-1]; da = idx[i+1] - idx[i]
                if da < db: na += 1
                elif da > db: nb += 1
        # Also M2_all on all consecutive threshold-exceeding pairs
        m2_dn = int(np.sum(ev_v[1:] < ev_v[:-1]))
        m2_up = int(np.sum(ev_v[1:] > ev_v[:-1]))
        print(f"  {label} top-{100-pct:.0f}% (N={len(idx):5d}): chi2={chi2:7.2f} zm={z1:+6.2f} | M1_q80={z_pair(na,nb):+6.2f} ({na}/{nb}) | M2_all={z_pair(m2_dn,m2_up):+6.2f}")
