#!/usr/bin/env python3
import math, numpy as np

log3_4 = math.log(4.0) / math.log(3.0)
drift = (1.0/3.0)*(-1.0) + (2.0/3.0)*(log3_4 - 1.0)

def spec(path, label):
    u, ms = [], []
    with open(path) as f:
        next(f)
        for line in f:
            p = line.strip().split(",")
            u.append(float(p[1])); ms.append(float(p[2]))
    u, ms = np.array(u), np.array(ms)
    resid = ms - (-1.0/drift)*u
    resid -= resid.mean()
    amps = 2.0 * np.abs(np.fft.rfft(resid)) / len(resid)
    amps[0] = 0.0
    nf = np.median(amps[2:])
    print(f"{label:38s} | std={resid.std():.3f} | med={nf:.4f} | k=42:{amps[42]:.4f} ({amps[42]/nf:5.1f}x) | k=84:{amps[84]:.4f} | k=126:{amps[126]:.4f}")
    return amps

a_real = spec("/workspace/axiom-zero/notes/cycle120/ls2c_real1_p20.csv", "Real 3-adic 4-map (stop n==1, 3^20)")
a_n05  = spec("/workspace/axiom-zero/notes/cycle120/ls2c_mk_e005_p20.csv", "Narrow-landing Markov (eps=0.005)")
a_n02  = spec("/workspace/axiom-zero/notes/cycle120/ls2c_mk_e002_p20.csv", "Narrow-landing Markov (eps=0.002)")
a_n005 = spec("/workspace/axiom-zero/notes/cycle120/ls2c_mk_e0005_p20.csv", "Narrow-landing Markov (eps=0.0005)")
print(f"Real / Narrow-Markov(eps=0.005) at k=42: {a_real[42]/a_n05[42]:.2f}x")
print(f"Real / Narrow-Markov(eps=0.002) at k=42: {a_real[42]/a_n02[42]:.2f}x")
print(f"Real / Narrow-Markov(eps=0.0005) at k=42: {a_real[42]/a_n005[42]:.2f}x")
