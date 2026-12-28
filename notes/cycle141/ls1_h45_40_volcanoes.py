#!/usr/bin/env python3
import csv, math
from collections import defaultdict
import numpy as np

def rankdata(a):
    a = np.asarray(a, dtype=float)
    n = len(a)
    order = np.argsort(a, kind="mergesort")
    ranks = np.empty(n, dtype=float)
    s = a[order]
    i = 0
    while i < n:
        j = i
        while j + 1 < n and s[j + 1] == s[i]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        ranks[order[i:j + 1]] = avg
        i = j + 1
    return ranks

def pearsonr(x, y):
    x = np.asarray(x, dtype=float); y = np.asarray(y, dtype=float)
    x = x - np.mean(x); y = y - np.mean(y)
    den = math.sqrt(float(np.sum(x*x) * np.sum(y*y)))
    if den == 0: return 0.0, 1.0
    r = float(np.sum(x*y) / den)
    n = len(x)
    if n <= 2 or abs(r) >= 1.0: return r, 0.0
    t = r * math.sqrt((n - 2) / (1 - r*r))
    # normal approx for large n (or erfc)
    p = math.erfc(abs(t) / math.sqrt(2.0))
    return r, p

def spearmanr(x, y):
    return pearsonr(rankdata(x), rankdata(y))

def mannwhitneyu_greater(x, y):
    u = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in x for b in y)
    # exact permutation p-value for small n
    import itertools
    pool = list(x) + list(y)
    nx = len(x)
    ge = 0; tot = 0
    for comb in itertools.combinations(range(len(pool)), nx):
        tot += 1
        s_x = [pool[i] for i in comb]
        cset = set(comb)
        s_y = [pool[i] for i in range(len(pool)) if i not in cset]
        u2 = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in s_x for b in s_y)
        if u2 >= u - 1e-12: ge += 1
    return u, ge / tot


DATA = "/workspace/axiom-zero/notes/cycle141/data/gvp_holocene_eruptions.csv"

def parse_date(y_s, m_s, d_s):
    if not y_s: return None, False
    try:
        y = float(y_s)
    except ValueError:
        return None, False
    m = int(m_s) if m_s and m_s.isdigit() and int(m_s) > 0 else 0
    d = int(d_s) if d_s and d_s.isdigit() and int(d_s) > 0 else 0
    exact = (m > 0 and d > 0)
    if m > 0:
        day_val = d if d > 0 else 15
        frac = ((m - 1) * 30.4375 + (day_val - 1)) / 365.25
    else:
        frac = 0.5
    return y + frac, exact

rows = []
with open(DATA, newline="", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        if r.get("Activity_Type") != "Confirmed Eruption":
            continue
        t_start, exact = parse_date(r.get("StartDateYear"), r.get("StartDateMonth"), r.get("StartDateDay"))
        if t_start is None:
            continue
        t_end, end_exact = parse_date(r.get("EndDateYear"), r.get("EndDateMonth"), r.get("EndDateDay"))
        vei_s = r.get("ExplosivityIndexMax", "").strip()
        vei = int(float(vei_s)) if vei_s != "" else None
        rows.append({
            "vnum": r["Volcano_Number"],
            "vname": r["Volcano_Name"],
            "t_start": t_start,
            "exact": exact,
            "t_end": t_end,
            "vei": vei,
        })

print(f"Total confirmed eruptions with start year: {len(rows)}")
by_v = defaultdict(list)
for r in rows:
    by_v[r["vnum"]].append(r)
for v in by_v:
    by_v[v].sort(key=lambda x: x["t_start"])

def analyze_window(y_min, y_max=2027, exact_only=False, min_triples=10, use_repose=False, label=""):
    # Build triples (da, vei, db, vnum, vname)
    all_triples = []
    v_triples = defaultdict(list)
    unmarked_pairs = []  # (da, db) for ALL confirmed eruptions in window (even if VEI missing)
    v_unmarked = defaultdict(list)

    for vnum, evs in by_v.items():
        evs_w = [e for e in evs if y_min <= e["t_start"] <= y_max and (not exact_only or e["exact"])]
        if len(evs_w) < 3:
            continue
        for i in range(1, len(evs_w) - 1):
            if use_repose:
                # end-to-onset repose when t_end available, else skip
                t_prev_end = evs_w[i-1]["t_end"]
                t_cur_end = evs_w[i]["t_end"]
                if t_prev_end is None or t_cur_end is None:
                    continue
                da = evs_w[i]["t_start"] - t_prev_end
                db = evs_w[i+1]["t_start"] - t_cur_end
            else:
                da = evs_w[i]["t_start"] - evs_w[i-1]["t_start"]
                db = evs_w[i+1]["t_start"] - evs_w[i]["t_start"]
            if da <= 0 or db <= 0:
                continue
            unmarked_pairs.append((da, db))
            v_unmarked[vnum].append((da, db))
            if evs_w[i]["vei"] is not None:
                rec = (da, evs_w[i]["vei"], db, vnum, evs_w[i]["vname"])
                all_triples.append(rec)
                v_triples[vnum].append(rec)

    print(f"\n================ {label} (y>={y_min}, exact={exact_only}, repose={use_repose}) ================")
    # Unmarked baseline gap asymmetry (Castle check)
    u_da = np.array([x[0] for x in unmarked_pairs])
    u_db = np.array([x[1] for x in unmarked_pairs])
    neq = (u_da != u_db)
    k_less = int(np.sum(u_da[neq] < u_db[neq]))
    n_neq = int(np.sum(neq))
    p_less = k_less / n_neq if n_neq else 0.5
    z_unm = (k_less - 0.5 * n_neq) / math.sqrt(0.25 * n_neq) if n_neq else 0.0
    u_lrat = np.log(u_db / u_da)
    z_lrat_unm = np.mean(u_lrat) / (np.std(u_lrat, ddof=1) / math.sqrt(len(u_lrat))) if len(u_lrat) > 2 else 0.0
    print(f"Unmarked pairs: N={len(unmarked_pairs)}, P(da<db)={p_less:.4f} (z={z_unm:+.2f}), mean log(db/da)={np.mean(u_lrat):+.4f} (z={z_lrat_unm:+.2f})")

    # Pooled (T41 compositional test)
    da = np.array([x[0] for x in all_triples])
    vei = np.array([x[1] for x in all_triples], dtype=float)
    db = np.array([x[2] for x in all_triples])
    rho_bef_p, p_bef_p = spearmanr(vei, da)
    rho_aft_p, p_aft_p = spearmanr(vei, db)
    rho_rat_p, p_rat_p = spearmanr(vei, np.log(db / da))
    print(f"POOLED (N={len(all_triples)}, {len(v_triples)} vols): rho_bef={rho_bef_p:+.4f} (p={p_bef_p:.2e}), rho_aft={rho_aft_p:+.4f} (p={p_aft_p:.2e}), rho_log(db/da)={rho_rat_p:+.4f} (p={p_rat_p:.2e})")

    # Within-volcano (volcanoes with >= min_triples AND non-constant VEI)
    w_da_z, w_db_z, w_vei_z, w_lrat_c = [], [], [], []
    w_da_raw, w_db_raw, w_vei_raw = [], [], []
    w_da_gtmed, w_db_gtmed = [], []
    per_vol = []
    # Also compute volcano-centered binary da<db for large VEI vs all
    m1_raw_k, m1_raw_n = 0, 0
    m1_c_num, m1_c_var = 0.0, 0.0
    zrat_vals = []

    for vnum, trs in v_triples.items():
        if len(trs) < min_triples:
            continue
        vda = np.array([x[0] for x in trs])
        vvei = np.array([x[1] for x in trs], dtype=float)
        vdb = np.array([x[2] for x in trs])
        if np.std(vvei) == 0:
            continue
        vname = trs[0][4]
        rb, pb = spearmanr(vvei, vda)
        ra, pa = spearmanr(vvei, vdb)
        rr, pr = spearmanr(vvei, np.log(vdb / vda))
        per_vol.append((len(trs), vname, rb, ra, rr, np.mean(vvei), np.median(vda)))

        # Within-volcano rank-normalizing / z-scoring
        lda = np.log(vda); ldb = np.log(vdb)
        lrat = ldb - lda
        lrat_c = lrat - np.mean(lrat)
        w_da_z.extend((lda - np.mean(lda)) / np.std(lda, ddof=1))
        w_db_z.extend((ldb - np.mean(ldb)) / np.std(ldb, ddof=1))
        w_vei_z.extend((vvei - np.mean(vvei)) / np.std(vvei, ddof=1))
        w_lrat_c.extend(lrat_c)
        w_da_raw.extend(vda); w_db_raw.extend(vdb); w_vei_raw.extend(vvei)

        # Large VEI within volcano: VEI > median (or >= q75)
        thr = np.quantile(vvei, 0.75)
        mask = vvei >= thr
        if np.sum(mask) == len(vvei):
            mask = vvei > np.median(vvei)
        if np.sum(mask) >= 2:
            # baseline p0 for this volcano
            neq_all = (vda != vdb)
            p0 = np.mean(vda[neq_all] < vdb[neq_all]) if np.sum(neq_all) else 0.5
            neq_m = mask & neq_all
            nm = int(np.sum(neq_m))
            km = int(np.sum(vda[neq_m] < vdb[neq_m]))
            m1_raw_k += km; m1_raw_n += nm
            # Centered against volcano baseline p0
            m1_c_num += (km - nm * p0)
            m1_c_var += nm * p0 * (1 - p0)
            # Centered log ratio
            zrat_vals.extend(lrat_c[mask])

    w_da_z = np.array(w_da_z); w_db_z = np.array(w_db_z); w_vei_z = np.array(w_vei_z); w_lrat_c = np.array(w_lrat_c)
    rb_w, pb_w = spearmanr(w_vei_z, w_da_z)
    ra_w, pa_w = spearmanr(w_vei_z, w_db_z)
    rr_w, pr_w = spearmanr(w_vei_z, w_lrat_c)
    # Also Pearson on within-volcano z-scores
    prb_w, _ = pearsonr(w_vei_z, w_da_z)
    pra_w, _ = pearsonr(w_vei_z, w_db_z)
    print(f"WITHIN-VOLCANO (N={len(w_vei_z)}, {len(per_vol)} vols w/ N>={min_triples} & var(VEI)>0):")
    print(f"  Spearman: rho_bef={rb_w:+.4f} (p={pb_w:.2e}), rho_aft={ra_w:+.4f} (p={pa_w:.2e}), rho_lrat_c={rr_w:+.4f} (p={pr_w:.2e})")
    print(f"  Pearson:  r_bef  ={prb_w:+.4f}, r_aft  ={pra_w:+.4f}")
    if m1_raw_n > 0:
        m1_unc = (m1_raw_k - 0.5 * m1_raw_n) / math.sqrt(0.25 * m1_raw_n)
        # Note sign convention: in T45, M1 = z(da > db) = -z(da < db)!! WAIT: check E178 sign convention!
        # Let's print BOTH explicitly: z(da < db) and M1 = z(da > db) = -z(da < db)
        # In E178: forward recharge (da < db, longer AFTER) has M1 < 0 and z_rat = z(log(db/da)) > 0!
        m1_c = m1_c_num / math.sqrt(m1_c_var) if m1_c_var > 0 else 0.0
        zv = np.array(zrat_vals)
        z_rat = np.mean(zv) / (np.std(zv, ddof=1) / math.sqrt(len(zv))) if len(zv) > 2 else 0.0
        print(f"  Large-VEI (within-vol q75, n={m1_raw_n}): uncentered M1=z(da>db)={-m1_unc:+.2f} [z(da<db)={m1_unc:+.2f}], centered M1_c={-m1_c:+.2f}, centered z_rat=z(log db/da)={z_rat:+.2f}")

    # Fixed VEI>=3 within-volcano check
    v3_k, v3_n, v3_c_num, v3_c_var = 0, 0, 0.0, 0.0
    v3_lrat = []
    for vnum, trs in v_triples.items():
        if len(trs) < min_triples: continue
        vda = np.array([x[0] for x in trs]); vvei = np.array([x[1] for x in trs]); vdb = np.array([x[2] for x in trs])
        mask = vvei >= 3
        if np.sum(mask) == 0 or np.sum(mask) == len(vvei): continue
        neq_all = (vda != vdb)
        p0 = np.mean(vda[neq_all] < vdb[neq_all]) if np.sum(neq_all) else 0.5
        lrat_c = np.log(vdb / vda) - np.mean(np.log(vdb / vda))
        neq_m = mask & neq_all
        nm = int(np.sum(neq_m)); km = int(np.sum(vda[neq_m] < vdb[neq_m]))
        v3_k += km; v3_n += nm
        v3_c_num += (km - nm * p0); v3_c_var += nm * p0 * (1 - p0)
        v3_lrat.extend(lrat_c[mask])
    if v3_n > 5:
        m1_v3 = -(v3_k - 0.5*v3_n)/math.sqrt(0.25*v3_n)
        m1_v3c = -v3_c_num/math.sqrt(v3_c_var) if v3_c_var > 0 else 0.0
        zv3 = np.array(v3_lrat)
        z_v3 = np.mean(zv3)/(np.std(zv3, ddof=1)/math.sqrt(len(zv3)))
        print(f"  VEI>=3 within-vol (n={v3_n}): uncentered M1={m1_v3:+.2f}, centered M1_c={m1_v3c:+.2f}, centered z_rat={z_v3:+.2f}")

    # Per-volcano meta-summary
    per_vol.sort(reverse=True)
    rbs = [x[2] for x in per_vol]; ras = [x[3] for x in per_vol]
    print(f"  Per-volcano median: rho_bef={np.median(rbs):+.3f} ({sum(x>0 for x in rbs)}/{len(rbs)} >0), rho_aft={np.median(ras):+.3f} ({sum(x>0 for x in ras)}/{len(ras)} >0)")
    print("  Top 12 volcanoes:")
    for n_t, vn, rb, ra, rr, mvei, mdt in per_vol[:12]:
        print(f"    {vn:24s} N={n_t:3d} meanVEI={mvei:.2f} med_dt={mdt:5.2f}y | rho_bef={rb:+.3f} rho_aft={ra:+.3f} rho_rat={rr:+.3f}")

analyze_window(1850, label="PRIMARY 1850-2026")
analyze_window(1950, label="MODERN 1950-2026")
analyze_window(1500, label="HISTORICAL 1500-2026 (Castle check)")
analyze_window(1850, exact_only=True, label="EXACT-DATE 1850-2026")
analyze_window(1850, use_repose=True, label="END-TO-ONSET REPOSE 1850-2026")
