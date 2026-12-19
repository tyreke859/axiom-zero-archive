#!/usr/bin/env python3
"""Analyze 3-adic (4n +- 1)/3 map vs matched i.i.d. Markov walk."""
import math
import numpy as np

log3_4 = math.log(4.0) / math.log(3.0)
drift = (1.0/3.0)*(-1.0) + (2.0/3.0)*(log3_4 - 1.0)
print(f"log_3(4) = {log3_4:.10f}, drift = {drift:.8f} (expected slope {-1/drift:.4f} steps/log3)")

# CF of log_3(4)
x = log3_4
p0, p1, q0, q1 = 0, 1, 1, 0
cf, convs = [], []
for _ in range(10):
    a = int(math.floor(x))
    cf.append(a)
    p0, p1 = p1, a*p1 + p0
    q0, q1 = q1, a*q1 + q0
    convs.append((p1, q1, abs(log3_4 - p1/q1)))
    if x - a < 1e-12: break
    x = 1.0 / (x - a)
print("CF of log_3(4):", cf)
print("Convergents:", [(f"{p}/{q}", f"{e:.2e}") for p, q, e in convs[:8]])

def load_fft(path):
    u, ms, ncap = [], [], []
    with open(path) as f:
        for line in f:
            if line.startswith("#") or line.startswith("bin"): continue
            p = line.strip().split(",")
            u.append(float(p[1])); ms.append(float(p[2])); ncap.append(int(p[3]))
    u, ms = np.array(u), np.array(ms)
    resid = ms - (-1.0/drift)*u
    resid -= resid.mean()
    amps = 2.0 * np.abs(np.fft.rfft(resid)) / len(resid)
    amps[0] = 0.0
    return u, ms, resid, amps, max(ncap)

for P in [20, 28]:
    u, ms, r_real, a_real, cap_r = load_fft(f"/workspace/axiom-zero/notes/cycle120/ls2b_real_p{P}.csv")
    _, _, r_mk, a_mk, cap_m = load_fft(f"/workspace/axiom-zero/notes/cycle120/ls2b_mk_p{P}.csv")
    nf_r = np.median(a_real[2:])
    nf_m = np.median(a_mk[2:])
    ord_r = np.argsort(a_real[2:])[::-1] + 2
    ord_m = np.argsort(a_mk[2:])[::-1] + 2
    print(f"\n=== 3-adic 4-map at 3^{P}..3^{P+1} (cap_real={cap_r}, cap_mk={cap_m}) ===")
    print(f"REAL:   resid std={r_real.std():.4f}, median amp={nf_r:.4f}, top 6: " +
          ", ".join(f"k={k}:{a_real[k]:.4f}({a_real[k]/nf_r:.1f}x)" for k in ord_r[:6]))
    print(f"MARKOV: resid std={r_mk.std():.4f}, median amp={nf_m:.4f}, top 6: " +
          ", ".join(f"k={k}:{a_mk[k]:.4f}({a_mk[k]/nf_m:.1f}x)" for k in ord_m[:6]))
    print("Convergents (real vs Markov):")
    for k in [3, 4, 19, 42, 84, 103]:
        if k < len(a_real):
            print(f"  k={k:3d}: real={a_real[k]:.4f} ({a_real[k]/nf_r:5.1f}x med), Markov={a_mk[k]:.4f} ({a_mk[k]/nf_m:5.1f}x med), ratio={a_real[k]/max(a_mk[k],1e-9):.2f}x")
