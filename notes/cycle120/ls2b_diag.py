#!/usr/bin/env python3
"""Diagnostic for LS-2b: why is k=42, 84, 126 so huge (127x median) in the 3-adic 4-map?"""
import math
from collections import Counter
import numpy as np

def step(n):
    r = n % 3
    if r == 0: return n // 3
    elif r == 1: return (4*n - 1) // 3
    else: return (4*n + 1) // 3

# 1. Find all cycles for starting n <= 5000
cycles = {}
for n0 in range(1, 5001):
    seen = {}
    n = n0
    t = 0
    while n not in seen and t < 5000:
        seen[n] = t
        n = step(n)
        t += 1
    if n in seen:
        cyc = []
        cur = n
        while True:
            cyc.append(cur)
            cur = step(cur)
            if cur == n: break
        key = min(cyc)
        cycles[key] = cyc
print("All cycles reached from n <= 5000:")
for k in sorted(cycles):
    print(f"  min={k}, len={len(cycles[k])}: {cycles[k][:15]}")

# 2. Check landing distribution (first n <= 10) for 5000 random starts near 3^20
rng = np.random.default_rng(1)
land_counts = Counter()
land_by_phase = []
log3_4 = math.log(4.0)/math.log(3.0)
for _ in range(5000):
    u = rng.random()
    n = int(3.0**(20.0 + u))
    s = 0
    while n > 10 and s < 10000:
        n = step(n)
        s += 1
    land_counts[n] += 1
    land_by_phase.append((u, n, s))
print("\nFirst landing integer n <= 10 from 3^20..3^21 (N=5000):")
for val, cnt in sorted(land_counts.items()):
    ph = (42.0 * math.log(val)/math.log(3.0)) % 1.0
    print(f"  n={val:2d}: count={cnt:4d} ({100*cnt/5000:5.1f}%), log3(n)={math.log(val)/math.log(3.0):.4f}, 42*log3(n) mod 1 = {ph:.4f}")

# 3. Check mean stopping time vs 42*u mod 1 (10 bins of phase)
arr = np.array(land_by_phase)
ph42 = (42.0 * arr[:,0]) % 1.0
print("\nMean stopping time & landing n by 42*u mod 1 (10 bins):")
for b in range(10):
    m = (ph42 >= b/10) & (ph42 < (b+1)/10)
    top_n = Counter(arr[m, 1].astype(int)).most_common(3)
    print(f"  phase [{b/10:.1f},{(b+1)/10:.1f}): mean_s={arr[m,2].mean():.2f}, top_land={top_n}")

# 4. Also check stopping at n == 1 (true total stopping time) vs n <= 10!
# Wait: does every n <= 10 reach 1?
for n0 in range(1, 11):
    n, s = n0, 0
    path = [n]
    while n != 1 and s < 50:
        n = step(n); s += 1; path.append(n)
    print(f"  path from {n0:2d}: steps_to_1={s}, path={path[:12]}")
