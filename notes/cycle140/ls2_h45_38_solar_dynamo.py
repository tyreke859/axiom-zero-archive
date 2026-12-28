#!/usr/bin/env python3
import math
import numpy as np

def z_pair(a, b):
    return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0

# Load SILSO daily SN_d_tot_V2.0.txt: cols: year, month, day, frac_year, sn, std, n_obs, prov
days_t, days_sn = [], []
with open("/workspace/axiom-zero/notes/cycle140/data/SN_d_tot_V2.0.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 5:
            sn = float(p[4])
            days_t.append(float(p[3]))
            days_sn.append(sn if sn >= 0 else np.nan)
days_sn = np.array(days_sn, dtype=np.float64)
# Use contiguous post-1850 daily record (almost zero missing days)
t_arr = np.array(days_t)
m1850 = t_arr >= 1850.0
sn = days_sn[m1850]
# Linearly interpolate rare NaNs (<1% post-1850)
nans = np.isnan(sn)
print(f"SILSO daily >=1850: N={len(sn)}, missing={int(np.sum(nans))} ({100*np.mean(nans):.3f}%)")
if np.any(nans):
    x = np.arange(len(sn))
    sn[nans] = np.interp(x[nans], x[~nans], sn[~nans])

print("\n=== LS-2A (H45.38): SILSO Daily SSN Sawtooth-Noise Resonance Bell Curve vs Smoothing Window W ===")
print(f"{'W(d)':>5s} {'pct':>4s} {'z_dn':>7s} {'tie1':>5s} {'N_ex':>5s} {'chi2':>8s} {'zm':>7s} {'M1':>7s} {'(na/nb)':>11s} {'M2_1d':>7s}")
for pct in [85.0, 90.0]:
    for W in [1, 3, 7, 14, 27, 60, 120, 365]:
        if W == 1:
            s = sn
        else:
            kernel = np.ones(W) / W
            s = np.convolve(sn, kernel, mode="valid")
        d = np.diff(s)
        z_dn = z_pair(int(np.sum(d < 0)), int(np.sum(d > 0)))
        thr = float(np.quantile(s, pct / 100.0))
        idx = np.where(s >= thr)[0]
        ev_v = s[idx]
        gaps = np.diff(idx)
        tie1 = float(np.mean(gaps == 1)) if len(gaps) else 0.0
        c123=c321=c132=c231=c213=c312=0
        if len(gaps) >= 3:
            s1, s2, s3 = gaps[:-2], gaps[1:-1], gaps[2:]
            c123 = int(np.sum((s1<s2)&(s2<s3))); c321 = int(np.sum((s1>s2)&(s2>s3)))
            c132 = int(np.sum((s1<s3)&(s3<s2))); c231 = int(np.sum((s3<s1)&(s1<s2)))
            c213 = int(np.sum((s2<s1)&(s1<s3))); c312 = int(np.sum((s2<s3)&(s3<s1)))
        z1, z2, z3 = z_pair(c123, c321), z_pair(c132, c231), z_pair(c213, c312)
        chi2 = z1*z1 + z2*z2 + z3*z3
        q80 = float(np.quantile(ev_v, 0.80))
        na = nb = 0
        for i in range(1, len(idx) - 1):
            if ev_v[i] >= q80:
                db = idx[i] - idx[i-1]; da = idx[i+1] - idx[i]
                if da < db: na += 1
                elif da > db: nb += 1
        m1 = z_pair(na, nb)
        adj = np.where(gaps == 1)[0]
        m2 = z_pair(int(np.sum(ev_v[adj+1] < ev_v[adj])), int(np.sum(ev_v[adj+1] > ev_v[adj])))
        print(f"{W:5d} {pct:4.0f} {z_dn:+7.2f} {tie1:5.3f} {len(idx):5d} {chi2:8.2f} {z1:+7.2f} {m1:+7.2f} {f'({na}/{nb})':>11s} {m2:+7.2f}")

# Load SILSO monthly SN_m_tot_V2.0.txt for Inter-Cycle M1 (Cycles 1-25, 1749-2026)
mt, msn = [], []
with open("/workspace/axiom-zero/notes/cycle140/data/SN_m_tot_V2.0.txt") as f:
    for line in f:
        p = line.split()
        if len(p) >= 4:
            mt.append(float(p[2])); msn.append(float(p[3]))
mt = np.array(mt); msn = np.array(msn)
# 13-month boxcar smooth (standard SILSO smoothed SSN)
sm = np.convolve(msn, np.ones(13)/13.0, mode="valid")
smt = mt[6:6+len(sm)]
# Find solar cycle maxima (local max within +/- 48 months, separated by >= 72 months)
peaks = []
for i in range(48, len(sm) - 48):
    if sm[i] == np.max(sm[i-48:i+49]) and sm[i] > 50:
        if not peaks or (smt[i] - peaks[-1][0]) >= 6.0:
            peaks.append((smt[i], sm[i]))
print(f"\n=== LS-2B (H45.38): SILSO Inter-Cycle Maxima (1749-2025, N={len(peaks)} cycles) ===")
pt = np.array([x[0] for x in peaks]); pv = np.array([x[1] for x in peaks])
g = np.diff(pt)
s_mid, db, da = pv[1:-1], g[:-1], g[1:]
def rankdata_avg(x):
    order = np.argsort(x, kind="mergesort")
    r = np.empty(len(x)); i = 0
    while i < len(x):
        j = i
        while j+1 < len(x) and x[order[j+1]] == x[order[i]]: j += 1
        r[order[i:j+1]] = 0.5*(i+j)+1.0; i = j+1
    return r
def sr(x, y):
    rx, ry = rankdata_avg(x), rankdata_avg(y)
    rx -= rx.mean(); ry -= ry.mean()
    return float(np.dot(rx, ry) / math.sqrt(np.dot(rx, rx)*np.dot(ry, ry)))
q50 = float(np.median(pv)); q80 = float(np.quantile(pv, 0.80))
m50 = s_mid >= q50; na50 = int(np.sum(da[m50] < db[m50])); nb50 = int(np.sum(da[m50] > db[m50]))
m80 = s_mid >= q80; na80 = int(np.sum(da[m80] < db[m80])); nb80 = int(np.sum(da[m80] > db[m80]))
print(f"Cycles found: {len(peaks)} (years {pt[0]:.1f} to {pt[-1]:.1f}), med_dt={np.median(g):.2f} yr")
print(f"M1_q50={z_pair(na50,nb50):+.2f} ({na50}/{nb50}), M1_q80={z_pair(na80,nb80):+.2f} ({na80}/{nb80})")
print(f"rho(peak, dt_aft)={sr(s_mid, da):+.3f}, rho(peak, dt_bef)={sr(s_mid, db):+.3f}, rho(peak, log(da/db))={sr(s_mid, np.log(da/db)):+.3f}")
