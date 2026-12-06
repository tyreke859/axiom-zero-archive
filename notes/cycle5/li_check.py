# Does the summed HL over-prediction per decade equal li - pi (the PNT bias)? Sum_g N_HL(x,g) telescopes to int dt/log t.
import json, mpmath as mp, numpy as np
mp.mp.dps = 30
D = json.load(open("gaps_1e+09.json"))
pi = {k: D["checkpoints"][str(10**k)][1] for k in range(4, 10)}
print("pi:", pi)
for a, b in [(4,5),(5,6),(6,7),(7,8),(8,9)]:
    rows = json.load(open(f"tos_full_{a}_{b}.json"))
    o = sum(r[1] for r in rows); e = sum(r[2] for r in rows)
    h = np.array(D["checkpoints"][str(10**b)][0]) - np.array(D["checkpoints"][str(10**a)][0])
    big = int(h[214:].sum())
    li_diff = float(mp.li(10**b) - mp.li(10**a)); pi_diff = pi[b] - pi[a]
    print(f"({a},{b}]: HL-obs (g<=212) = {e-o:8.1f} | (li-li) - (pi-pi) = {li_diff-pi_diff:8.1f} | obs gaps>212: {big}")
for k in range(4, 10): print(k, "li - pi =", float(mp.li(10**k)) - pi[k])
