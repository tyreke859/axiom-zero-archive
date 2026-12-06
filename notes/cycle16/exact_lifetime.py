#!/usr/bin/env python3
"""Exact lifetime law for Poisson(sigma) Galton-Watson, independent of the simulation.
q_t = P(T <= t) = P(extinct by generation t); q_1 = exp(-sigma) (ancestor has no child),
q_{t+1} = f(q_t) with f(s) = exp(sigma (s-1)). P(T=t) = q_t - q_{t-1}, q_0 = 0.
Also exact E[S | T=t] via generating-function recursion is skipped; we report
exact P(T=t), its local log-slope, OLS slopes on windows, and compare with sim."""
import json, math
import numpy as np
sim = json.load(open("crackling.json"))
res = {}
for sigma in (1.0, 0.95, 0.9):
    q = [0.0]
    for t in range(1, 20001):
        q.append(math.exp(-sigma) if t == 1 else math.exp(sigma * (q[-1] - 1)))
    q = np.array(q)
    p = np.diff(q)                    # p[t-1] = P(T=t)
    t = np.arange(1, len(p) + 1)
    def ols(lo, hi):
        m = (t >= lo) & (t <= hi)
        return float(np.polyfit(np.log(t[m]), np.log(p[m]), 1)[0])
    loc = {str(k): float((math.log(p[k]) - math.log(p[k - 2])) / (math.log(k + 1) - math.log(k - 1))) for k in (3, 5, 10, 20, 50, 100, 1000, 10000) if p[k] > 0}
    r = {"ols_T2_8": ols(2, 8), "ols_T2_12": ols(2, 12), "ols_T2_20": ols(2, 20),
         "ols_T100_1000": ols(100, 1000), "local_slope_at": loc,
         "P_T_gt": {str(k): float(1 - q[k]) for k in (5, 10, 20, 40, 80)},
         "sim_ols_T2_12": sim[str(sigma)]["ols_taut_T2_12"],
         "sim_P_T_gt": sim[str(sigma)]["P_T_gt"]}
    if sigma == 1.0:
        r["t_times_survival"] = {str(k): float(k * (1 - q[k])) for k in (10, 100, 1000, 10000)}
    res[str(sigma)] = r
    print(sigma, json.dumps(r, indent=1))
json.dump(res, open("exact_lifetime.json", "w"), indent=1)
