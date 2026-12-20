import glob, math, re
from collections import Counter
import numpy as np
from scipy import stats

books = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))
# Verify post-hoc mechanism for LS-2:
# 1) What fraction of the negative S_inc(L=1) comes from transitions INTO rank-1 ("the") or rank<=5?
# 2) Check the exact 3-state rank-tier flux: Low (rank 1-3), Mid (rank 4-50), High (rank >50)
tier_tri = Counter()
net_flux = np.zeros((3, 3), dtype=np.int64)
s_no_the = []
s_raw_chk = []

for bp in books:
    with open(bp, errors="ignore") as f:
        words = re.findall(r"[a-z]+", f.read().lower())
    if len(words) < 5000: continue
    cnt = Counter(words)
    ranked = [w for w, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))]
    rmap = {w: i + 1 for i, w in enumerate(ranked)}
    ranks = np.array([rmap[w] for w in words], dtype=np.int64)
    # 3 tiers: 0 = rank 1..3 (e.g. the, and, of/to), 1 = rank 4..50 (other function words), 2 = rank >50 (content)
    tiers = np.where(ranks <= 3, 0, np.where(ranks <= 50, 1, 2))
    for a, b in zip(tiers[:-1], tiers[1:]):
        net_flux[a, b] += 1
    # Check raw S_inc vs removing ONLY rank 1 ("the")
    lr = np.log(ranks.astype(np.float64))
    dx = np.diff(lr)
    s_raw_chk.append(((dx > 0).sum() - (dx < 0).sum()) / (2.0 * (dx != 0).sum()))
    lr_no1 = lr[ranks > 1]
    dx1 = np.diff(lr_no1)
    s_no_the.append(((dx1 > 0).sum() - (dx1 < 0).sum()) / (2.0 * (dx1 != 0).sum()))

print("=== LS-2 Post-Hoc Mechanism Verification (41 Gutenberg novels) ===")
print(f"  Raw mean S_inc = {np.mean(s_raw_chk):+.5f}")
print(f"  Removing ONLY rank-1 word ('the'): mean S_inc = {np.mean(s_no_the):+.5f} (reduction = {(1 - np.mean(s_no_the)/np.mean(s_raw_chk))*100:.1f}%)")
print("  3-tier transition counts (0=rank 1-3, 1=rank 4-50, 2=rank >50):")
print(net_flux)
print("  Net asymmetric flux N(i->j) - N(j->i):")
asym = net_flux - net_flux.T
print(asym)
print(f"  Cycle flux: (1->0)={asym[1,0]:+d}, (0->2)={asym[0,2]:+d}, (2->1)={asym[2,1]:+d} (exact conservation of probability requires all 3 equal up to boundary +-1!)")

# LS-3 exact binomial tests
print("\n=== LS-3 Exact Binomial Tests (Post-2012.56 CNEOS) ===")
p_9_vs_1 = stats.binomtest(5, 5 + 21, 0.5).pvalue
p_9_vs_8 = stats.binomtest(5, 5 + 22, 0.5).pvalue
p_9_vs_non05 = stats.binomtest(5, 5 + 21 + 26 + 36 + 27 + 22 + 27 + 22, 1/8).pvalue
print(f"  .9 (5) vs .1 (21): two-sided p = {p_9_vs_1:.5f}")
print(f"  .9 (5) vs .8 (22): two-sided p = {p_9_vs_8:.5f}")
print(f"  .9 (5) vs non-{{.0,.5}} uniform (5/186, exp 23.25): p = {p_9_vs_non05:.2e}")
