#!/usr/bin/env python3
"""Exact backward-convolution prefactor test: A_pred(P) = A_exact(P0) * exp(-c_k * (P - P0))."""
import math, numpy as np

def step_fn(n, map_id):
    if map_id == 0:
        r = n % 3
        return n // 3 if r == 0 else (4*n - 1)//3 if r == 1 else (4*n + 1)//3
    elif map_id == 1:
        rem = n % 5
        if rem == 0: return n // 5
        r = -rem if rem <= 2 else 5 - rem
        return (6*n + r) // 5
    elif map_id == 2:
        rem = n % 7
        if rem == 0: return n // 7
        r = -rem if rem <= 3 else 7 - rem
        return (8*n + r) // 7
    elif map_id == 3:
        return n // 2 if n % 2 == 0 else (3*n + 1) // 2
    elif map_id == 4:
        return n // 2 if n % 2 == 0 else (3*n - 1) // 2

tests = [
    (0, "3-adic (4n+-1)/3", 3, 4, 2/3, 1, 9, 20, {42: 4.578, 84: 4.012, 126: 3.689, 485: 2.907, 527: 1.853}),
    (1, "5-adic (6n+r)/5",  5, 6, 4/5, 22, 6, 12, {53: 3.808, 106: 1.372, 256: 3.555, 512: 3.560}),
    (2, "7-adic (8n+r)/7",  7, 8, 6/7, 3, 5, 16, {102: 1.413, 204: 4.045, 306: 2.585}),
    (3, "2-adic (3n+1)/2",  2, 3, 1/2, 1, 15, 30, {53: 1.681, 106: 1.327, 159: 1.240, 306: 2.878}),
    (4, "2-adic (3n-1)/2",  2, 3, 1/2, 20, 15, 30, {53: 3.119, 106: 1.669, 159: 1.140, 306: 1.943}),
]

if __name__ == "__main__":
    for mid, name, p, a, q_up, stop_th, P0, P_tgt, obs in tests:
        L = math.log(a) / math.log(p)
        mu = (1 - q_up) * (-1.0) + q_up * (L - 1.0)
        var_dx = (1 - q_up) * (-1.0 - mu)**2 + q_up * (L - 1.0 - mu)**2
        vb = var_dx / (abs(mu)**3 * L**2)
        ns = np.arange(p**P0, p**(P0 + 1), dtype=np.int64)
        Ts = np.empty(len(ns), dtype=np.float64)
        memo = {}
        for idx, n0 in enumerate(ns):
            x, s = int(n0), 0
            while x > stop_th and s < 10000:
                if x in memo: s += memo[x]; break
                x = step_fn(x, mid); s += 1
            Ts[idx] = s
            if n0 < 500000: memo[int(n0)] = s
        us = np.log(ns) / math.log(p) - P0
        w = (1.0 / ns); w /= w.sum()
        mu_u, mu_T = np.sum(w * us), np.sum(w * Ts)
        beta = np.sum(w * (us - mu_u) * (Ts - mu_T)) / np.sum(w * (us - mu_u)**2)
        resid = Ts - (mu_T + beta * (us - mu_u))
        print(f"=== {name} (P0={P0} -> P={P_tgt}) ===")
        for k, A_obs in obs.items():
            A_P0 = 2.0 * abs(np.sum(w * resid * np.exp(-2j * np.pi * k * us)))
            dk = abs(k * L - round(k * L))
            ck = 2 * math.pi**2 * dk**2 * vb
            A_pred = A_P0 * math.exp(-ck * (P_tgt - P0))
            print(f"  k={k:4d}: A_P0={A_P0:.3f} pred={A_pred:.3f} obs={A_obs:.3f} ratio={A_pred/A_obs:.3f}")
