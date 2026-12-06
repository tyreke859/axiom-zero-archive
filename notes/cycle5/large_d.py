# For larger gaps 2d, compare observed counts on (1e8,1e9] with ORW99 (2-8) and with Cramer-parity x C(d)/2.
import json, math, numpy as np, mpmath as mp
D = json.load(open("gaps_1e+09.json"))
obs = np.array(D["checkpoints"]["1000000000"][0]) - np.array(D["checkpoints"]["100000000"][0])
X0, X1 = 1e8, 1e9
C2 = 0.6601618158
def Cd(d):
    c = 2 * C2; m = d
    q = 3
    while m > 1 and q <= d:
        if m % q == 0:
            c *= (q - 1) / (q - 2)
            while m % q == 0: m //= q
        q += 2
    return c
print(" 2d     obs    ORW2-8  obs/ORW   CramP*C/2  obs/that")
for g in [2,6,12,18,30,42,60,90,120,150,180,210,240,270,300]:
    d = g // 2
    B = Cd(d) * float(mp.quad(lambda t: mp.exp(-2*d/mp.log(t))/mp.log(t)**2, [X0, X1]))
    A = Cd(d)/2 * float(mp.quad(lambda t: 2/mp.log(t)**2*(1-2/mp.log(t))**(d-1), [X0, X1]))
    o = int(obs[g])
    print(f"{g:3d} {o:8d} {B:9.0f} {o/B:7.3f}  {A:9.0f}  {o/A:7.3f}")
# fitted log-linear decay of obs/C(d) for 2d in 60..240, vs 2/log x scale
gs = np.arange(60, 242, 2); y = np.log(np.maximum(obs[gs],1) / np.array([Cd(g//2) for g in gs]))
slope = np.polyfit(gs, y, 1)[0]
print("fitted decay per unit gap (60..240):", slope, " -> effective log t =", -1/slope)
print("log of 1e8, 1e9, geometric-ish mid:", math.log(1e8), math.log(1e9), math.log(3.16e8))
