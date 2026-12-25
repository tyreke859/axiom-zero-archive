import csv, glob, math
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np

R_POIS = 2.0 * math.log(2.0) - 1.0

def gap_metrics(gaps_list):
    r_vals = []
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    npos = nneg = 0
    for g in gaps_list:
        g = np.asarray(g, dtype=np.float64)
        g = g[g > 0]
        if len(g) < 3: continue
        g1, g2 = g[:-1], g[1:]
        r_vals.append(np.minimum(g1, g2) / np.maximum(g1, g2))
        d = g2 - g1
        npos += int(np.sum(d > 0)); nneg += int(np.sum(d < 0))
        s1, s2, s3 = g[:-2], g[1:-1], g[2:]
        c123 += int(np.sum((s1 < s2) & (s2 < s3)))
        c321 += int(np.sum((s1 > s2) & (s2 > s3)))
        c132 += int(np.sum((s1 < s3) & (s3 < s2)))
        c231 += int(np.sum((s3 < s1) & (s1 < s2)))
        c213 += int(np.sum((s2 < s1) & (s1 < s3)))
        c312 += int(np.sum((s2 < s3) & (s3 < s1)))
    if not r_vals:
        return 0, 0, math.nan, math.nan, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0
    rv = np.concatenate(r_vals)
    def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    n3 = c123 + c321 + c132 + c231 + c213 + c312
    a3 = math.sqrt(chi2 / n3) if n3 > 0 else 0.0
    s_inc = (npos - nneg) / (npos + nneg) if (npos + nneg) > 0 else 0.0
    return len(rv), n3, float(np.mean(rv)), float(np.std(rv, ddof=1) / math.sqrt(len(rv))), chi2, zm, zp, zt, a3, s_inc

rng = np.random.default_rng(13204)

# =========================================================================
# P-B1: Primes mod q (Inverse L-SUPER & Lemke Oliver-Soundararajan QR/QNR)
# =========================================================================
print("=== P-B1: Primes mod q (p in [1e5, 3e7]) — Inverse L-SUPER & QR vs QNR Bias ===")
N_LIM = 30_000_000
sv = np.ones(N_LIM + 1, dtype=bool)
sv[:2] = False
for i in range(2, int(N_LIM**0.5) + 1):
    if sv[i]:
        sv[i*i::i] = False
primes = np.flatnonzero(sv)
p_sub = primes[primes >= 100_000]
L_p = len(p_sub)
print(f"Loaded {L_p:,} primes in [1e5, 3e7]")

phi_summary = []
for q in [3, 4, 6, 8, 10, 12, 30]:
    coprimes = [a for a in range(1, q) if math.gcd(a, q) == 1]
    phi_q = len(coprimes)
    qrs = set((x * x) % q for x in coprimes)
    # Also check QR mod odd part of q (for q=10, odd part is 5: 1,9 are QR mod 5; 3,7 are QNR mod 5)
    q_odd = q
    while q_odd % 2 == 0: q_odd //= 2
    qrs_odd = set((x * x) % q_odd for x in range(1, q_odd) if math.gcd(x, q_odd) == 1) if q_odd > 1 else {1}

    drs, c2s = [], []
    qr_drs, qnr_drs = [], []
    print(f"\n  --- q={q:2d}, phi(q)={phi_q} | QR mod q={sorted(qrs)} | QR mod {q_odd}={sorted(qrs_odd)} ---")
    # Compute exact permutation null once per phi_q (since all classes have ~L_p/phi_q primes)
    n_typ = L_p // phi_q
    npos = np.sort(rng.choice(L_p, size=n_typ, replace=False))
    _, _, rp, sep, _, _, _, _, _, _ = gap_metrics([np.diff(npos)])
    for a in coprimes:
        pos = np.flatnonzero((p_sub % q) == a)
        g = np.diff(pos)
        nr, n3, ro, seo, c2, zm, zp, zt, a3, si = gap_metrics([g])
        dr = ro - rp
        zdr = dr / math.sqrt(seo**2 + sep**2)
        # Same-residue consecutive prime ratio O/E(g=1) = P(g=1) / (1/phi_q)
        p_g1 = float(np.mean(g == 1))
        oe_g1 = p_g1 * phi_q
        is_qr = (a in qrs)
        is_qr_odd = ((a % q_odd) in qrs_odd) if q_odd > 1 else is_qr
        drs.append(dr); c2s.append(c2)
        if is_qr: qr_drs.append((a, dr, oe_g1))
        else: qnr_drs.append((a, dr, oe_g1))
        if q <= 12 or a in (1, 7, 11, 13, 17, 19, 23, 29):
            print(f"    a={a:2d} ({'QR ' if is_qr else 'QNR'}|odd:{'QR ' if is_qr_odd else 'QNR'}) | N={len(pos):6d} | O/E(g=1)={oe_g1:.4f} | dr={dr:+.5f} (z={zdr:+6.2f}) | chi2_3={c2:5.2f} S_inc={si:+.5f}")
    mean_dr = float(np.mean(drs))
    mean_c2 = float(np.mean(c2s))
    phi_summary.append((q, phi_q, mean_dr, float(np.std(drs)), mean_c2,
                        float(np.mean([x[1] for x in qr_drs])) if qr_drs else math.nan,
                        float(np.mean([x[1] for x in qnr_drs])) if qnr_drs else math.nan,
                        float(np.mean([x[2] for x in qr_drs])) if qr_drs else math.nan,
                        float(np.mean([x[2] for x in qnr_drs])) if qnr_drs else math.nan))

print("\n  === P-B1 Summary: Delta r vs phi(q) & QR vs QNR ===")
for q, phi_q, mdr, sdr, mc2, qr_dr, qnr_dr, qr_oe, qnr_oe in phi_summary:
    print(f"    q={q:2d} phi={phi_q:2d} | mean_dr={mdr:+.5f} (±{sdr:.5f}) | QR_dr={qr_dr:+.5f} (g1={qr_oe:.4f}) vs QNR_dr={qnr_dr:+.5f} (g1={qnr_oe:.4f}) | mean_chi2_3={mc2:5.2f}")

# Fit log(mean_dr) vs log(phi_q)
xs = np.log([x[1] for x in phi_summary])
ys = np.log([x[2] for x in phi_summary])
slope, intercept = np.polyfit(xs, ys, 1)
r_corr = float(np.corrcoef(xs, ys)[0, 1])
print(f"  Power-law fit mean_dr ~ phi(q)^beta: beta = {slope:+.3f} (r = {r_corr:+.4f})")

# =========================================================================
# P-B2: ComCat Spatial L-SUPER Scaling (0.5 deg -> Global)
# =========================================================================
print("\n=== P-B2: ComCat M>=4.5 Spatial L-SUPER Scaling ===")

def load_comcat(paths):
    evs = []
    t0 = datetime(2000, 1, 1, tzinfo=timezone.utc)
    for fp in sorted(paths):
        with open(fp) as f:
            for r in csv.DictReader(f):
                try:
                    ts = r["time"].replace("Z", "+00:00")
                    dt = datetime.fromisoformat(ts)
                    t_days = (dt - t0).total_seconds() / 86400.0
                    lat = float(r["latitude"]); lon = float(r["longitude"])
                    evs.append((t_days, lat, lon))
                except Exception:
                    continue
    evs.sort(key=lambda x: x[0])
    return evs

def run_spatial_lsuper(evs, label):
    print(f"\n  --- {label} (N={len(evs):,}) ---")
    # Count active 0.5-deg base cells (>=5 events) for K_eff calculation
    base_cells = defaultdict(int)
    for _, lat, lon in evs:
        base_cells[(math.floor(lat / 0.5), math.floor(lon / 0.5))] += 1
    active_base = {k for k, v in base_cells.items() if v >= 5}

    print(f"  {'Scale L':>8} | {'Cells':>5} {'K_eff':>6} {'N_3':>6} | {'<r>':>7} {'|dr|':>7} | {'chi2_3':>7} {'A3':>7} {'S_inc':>7} | {'FixN2k chi2':>11} {'FixN2k A3':>9}")
    scales = [0.5, 1.0, 2.0, 5.0, 10.0, 30.0, 60.0, 360.0]
    rows_out = []
    for L in scales:
        cells = defaultdict(list)
        sub_count = defaultdict(set)
        for t, lat, lon in evs:
            if L >= 360.0:
                cid = (0, 0)
            else:
                cid = (math.floor((lat + 90.0) / L), math.floor((lon + 180.0) / L))
            cells[cid].append(t)
            bc = (math.floor(lat / 0.5), math.floor(lon / 0.5))
            if bc in active_base:
                sub_count[cid].add(bc)
        gaps_list = []
        keffs = []
        for cid, ts in cells.items():
            if len(ts) >= 10:
                ts_arr = np.sort(np.array(ts))
                g = np.diff(ts_arr)
                g = g[g > 0]
                if len(g) >= 3:
                    gaps_list.append(g)
                    keffs.append(max(1, len(sub_count[cid])))
        nr, n3, ro, seo, c2, zm, zp, zt, a3, si = gap_metrics(gaps_list)
        dr_abs = abs(ro - R_POIS)
        mean_k = float(np.mean(keffs)) if keffs else 0.0

        # Fixed-N matched control: subsample 2000 triplets (or min(2000, n3)) across cells, 50 reps
        # Pool all triplet motif labels (0..5)
        all_m = []
        for g in gaps_list:
            s1, s2, s3 = g[:-2], g[1:-1], g[2:]
            m = np.full(len(s1), -1, dtype=np.int8)
            m[(s1 < s2) & (s2 < s3)] = 0
            m[(s1 > s2) & (s2 > s3)] = 1
            m[(s1 < s3) & (s3 < s2)] = 2
            m[(s3 < s1) & (s1 < s2)] = 3
            m[(s2 < s1) & (s1 < s3)] = 4
            m[(s2 < s3) & (s3 < s1)] = 5
            all_m.append(m[m >= 0])
        all_m = np.concatenate(all_m)
        fc2s, fa3s = [], []
        ntarget = min(2000, len(all_m))
        for _ in range(50):
            sub = rng.choice(all_m, size=ntarget, replace=False)
            cnt = np.bincount(sub, minlength=6)
            def pz(a, b): return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
            fc2 = pz(cnt[0], cnt[1])**2 + pz(cnt[2], cnt[3])**2 + pz(cnt[4], cnt[5])**2
            fc2s.append(fc2); fa3s.append(math.sqrt(fc2 / ntarget))
        lbl = "GLOBAL" if L >= 360.0 else f"{L:g} deg"
        print(f"  {lbl:>8} | {len(gaps_list):5d} {mean_k:6.1f} {n3:6d} | {ro:7.5f} {dr_abs:7.5f} | {c2:7.2f} {a3:7.4f} {si:+7.4f} | {np.mean(fc2s):11.2f} {np.mean(fa3s):9.4f}")
        rows_out.append((L, mean_k, dr_abs, a3, float(np.mean(fc2s))))
    # Power-law decay slopes vs K_eff (for scales with K_eff > 1 and L <= 60)
    fit_rows = [r for r in rows_out if r[0] <= 60.0 and r[1] >= 1.0 and r[2] > 0 and r[3] > 0]
    if len(fit_rows) >= 3:
        lk = np.log([r[1] for r in fit_rows])
        ldr = np.log([r[2] for r in fit_rows])
        la3 = np.log([r[3] for r in fit_rows])
        b_dr = -float(np.polyfit(lk, ldr, 1)[0])
        b_a3 = -float(np.polyfit(lk, la3, 1)[0])
        print(f"  Spatial L-SUPER exponents (vs K_eff, 0.5..60 deg): alpha_|dr| = {b_dr:.3f}, alpha_A3 = {b_a3:.3f}")

evs_2025 = load_comcat(["/workspace/axiom-zero/notes/cycle100/glob_2025.csv"])
run_spatial_lsuper(evs_2025, "ComCat 2025 (single year)")

all_glob = sorted(glob.glob("/workspace/axiom-zero/notes/cycle100/glob_*.csv"))
evs_6yr = load_comcat(all_glob)
run_spatial_lsuper(evs_6yr, f"ComCat Pooled {len(all_glob)} Years")
