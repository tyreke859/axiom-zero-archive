#!/usr/bin/env python3
"""Analyze Fourier spectrum of 3-adic (5n+r)/3 stopping-time profile vs matched i.i.d. Markov walk."""
import csv, math
import numpy as np

log3_5 = math.log(5.0) / math.log(3.0)
drift = (1.0/3.0)*(-1.0) + (2.0/3.0)*(log3_5 - 1.0)
print(f"log_3(5) = {log3_5:.10f}, drift in log_3 per step = {drift:.8f} (expected steps per log3 unit = {-1/drift:.4f})")

# Continued fraction convergents of log_3(5)
x = log3_5
cf = []
p0, p1 = 0, 1
q0, q1 = 1, 0
convs = []
for _ in range(10):
    a = int(math.floor(x))
    cf.append(a)
    p0, p1 = p1, a*p1 + p0
    q0, q1 = q1, a*q1 + q0
    convs.append((p1, q1, abs(log3_5 - p1/q1)))
    rem = x - a
    if rem < 1e-12: break
    x = 1.0 / rem
print("CF of log_3(5):", cf)
print("Convergents (p/q, err):", [(f"{p}/{q}", f"{e:.2e}") for p, q, e in convs[:8]])

def analyze_csv(path, label):
    u, ms, mu, ncap = [], [], [], []
    with open(path) as f:
        for line in f:
            if line.startswith("#") or line.startswith("bin"): continue
            parts = line.strip().split(",")
            u.append(float(parts[1]))
            ms.append(float(parts[2]))
            mu.append(float(parts[3]))
            ncap.append(int(parts[4]))
    u = np.array(u)
    ms = np.array(ms)
    mu = np.array(mu)
    # Remove linear trend in u (expected slope = -1/drift = 42.84 steps per unit u)
    slope, intercept = np.polyfit(u, ms, 1)
    resid = ms - (slope * u + intercept)
    # Also remove exact theoretical linear trend (-1/drift)*u
    resid_th = ms - (-1.0/drift)*u
    resid_th -= resid_th.mean()

    # Real FFT amplitudes: 2 * |fft| / N for k >= 1
    N = len(resid)
    fft_vals = np.fft.rfft(resid_th)
    amps = 2.0 * np.abs(fft_vals) / N
    amps[0] = 0.0
    # Top 10 harmonics k >= 2
    order = np.argsort(amps[2:])[::-1] + 2
    noise_floor = np.median(amps[2:])
    print(f"\n=== {label} (N_bins={N}, max_cap={max(ncap)}) ===")
    print(f"Linear slope in u: {slope:.3f} (theory {-1.0/drift:.3f}); resid std={resid_th.std():.3f}, peak-to-peak={resid_th.max()-resid_th.min():.3f}")
    print(f"Median harmonic amp (k>=2) = {noise_floor:.4f}")
    print("Top 10 harmonics (k, amp, amp/median):")
    for k in order[:10]:
        print(f"  k={k:3d}: amp={amps[k]:.4f} ({amps[k]/noise_floor:.2f}x median)")
    return amps, u, ms

amps24, _, _ = analyze_csv("/workspace/axiom-zero/notes/cycle120/ls2_p24.csv", "3-adic 5-map at 3^24..3^25")
amps32, _, _ = analyze_csv("/workspace/axiom-zero/notes/cycle120/ls2_p32.csv", "3-adic 5-map at 3^32..3^33")

# Matched i.i.d. Markov random walk on log_3(x): start at P + u, stop when x <= log_3(100)
# Step: -1 with p=1/3, +(log_3(5)-1) with p=2/3
rng = np.random.default_rng(7)
stop_thresh = math.log(100.0) / math.log(3.0)
step_up = log3_5 - 1.0
for P_exp in [24, 32]:
    n_bins = 512
    per_bin = 400
    u = (np.arange(n_bins) + 0.5) / n_bins
    # Vectorized simulation per bin
    ms = np.zeros(n_bins)
    for b in range(n_bins):
        x = np.full(per_bin, P_exp + u[b], dtype=np.float64)
        steps = np.zeros(per_bin, dtype=np.int32)
        alive = np.ones(per_bin, dtype=bool)
        while np.any(alive):
            n_al = int(alive.sum())
            r = rng.random(n_al)
            dx = np.where(r < (1.0/3.0), -1.0, step_up)
            x[alive] += dx
            steps[alive] += 1
            alive[alive] = (x[alive] > stop_thresh) & (steps[alive] < 200000)
        ms[b] = steps.mean()
    resid_th = ms - (-1.0/drift)*u
    resid_th -= resid_th.mean()
    amps = 2.0 * np.abs(np.fft.rfft(resid_th)) / n_bins
    amps[0] = 0.0
    order = np.argsort(amps[2:])[::-1] + 2
    nf = np.median(amps[2:])
    print(f"\n=== Matched i.i.d. Markov walk at 3^{P_exp}..3^{P_exp+1} ===")
    print(f"resid std={resid_th.std():.3f}, median amp={nf:.4f}")
    print("Top 8 harmonics (k, amp, amp/median):")
    for k in order[:8]:
        print(f"  k={k:3d}: amp={amps[k]:.4f} ({amps[k]/nf:.2f}x median)")
    # Compare convergent harmonics specifically
    real_amps = amps24 if P_exp == 24 else amps32
    print("Convergent harmonic comparison (real vs Markov):")
    for k in [2, 13, 15, 28, 71]:
        print(f"  k={k:3d}: real={real_amps[k]:.4f}, Markov={amps[k]:.4f}, ratio={real_amps[k]/max(amps[k],1e-9):.2f}x")
