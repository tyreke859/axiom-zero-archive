#!/usr/bin/env python3
import os, json, math, re, urllib.request, time
from html.parser import HTMLParser
import numpy as np
def rankdata_avg(x):
    x = np.asarray(x, dtype=np.float64)
    n = len(x)
    order = np.argsort(x, kind="mergesort")
    ranks = np.empty(n, dtype=np.float64)
    i = 0
    while i < n:
        j = i
        while j + 1 < n and x[order[j + 1]] == x[order[i]]:
            j += 1
        avg = 0.5 * (i + j) + 1.0
        ranks[order[i:j + 1]] = avg
        i = j + 1
    return ranks

class _SR:
    def __init__(self, s): self.statistic = s

def spearmanr(x, y):
    rx, ry = rankdata_avg(x), rankdata_avg(y)
    rx -= rx.mean(); ry -= ry.mean()
    denom = math.sqrt(float(np.dot(rx, rx) * np.dot(ry, ry)))
    return _SR(float(np.dot(rx, ry) / denom) if denom > 0 else 0.0)

DATA_DIR = "/workspace/axiom-zero/notes/cycle140/data"
os.makedirs(DATA_DIR, exist_ok=True)

GEYSERS = [
    (2, "Old_Faithful"),
    (4, "Daisy"),
    (5, "Castle"),
    (13, "Grand"),
    (7, "Riverside"),
    (3, "Plume"),
    (1, "Beehive"),
]

def fetch_geyser(gid, name):
    cache_path = os.path.join(DATA_DIR, f"gt_{gid}_{name}.json")
    if os.path.exists(cache_path) and os.path.getsize(cache_path) > 100:
        with open(cache_path) as f:
            return json.load(f)
    # Fetch 2016-2025 in 2-year chunks
    # Unix timestamps: 2016-01-01 = 1451606400, 2026-01-01 = 1767225600
    all_entries = []
    years = [2016, 2018, 2020, 2022, 2024, 2026]
    for i in range(len(years) - 1):
        t0 = int(time.mktime((years[i], 1, 1, 0, 0, 0, 0, 0, 0)))
        t1 = int(time.mktime((years[i+1], 1, 1, 0, 0, 0, 0, 0, 0)))
        url = f"https://geysertimes.org/api/v5/entries/{t0}/{t1}/{gid}"
        req = urllib.request.Request(url, headers={"User-Agent": "AXIOM-ZERO-Research/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=25) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if data.get("status") == "success":
                    all_entries.extend(data.get("entries", []))
        except Exception as e:
            print(f"  [warn] {name} {years[i]}-{years[i+1]}: {e}")
        time.sleep(0.2)
    with open(cache_path, "w") as f:
        json.dump(all_entries, f)
    return all_entries

def parse_duration_sec(e):
    ds = e.get("durationSec")
    if ds is not None and str(ds).strip() != "":
        try:
            v = float(ds)
            if v > 0:
                return v
        except ValueError:
            pass
    return None

def dedup_eruptions(entries):
    # Deduplicate by primaryID (multiple observer reports for same eruption)
    by_pid = {}
    for e in entries:
        pid = e.get("primaryID") or e.get("eruptionID")
        try:
            t = int(e["time"])
        except Exception:
            continue
        # Exclude questionable / non-eruption flags if q=='1'
        if str(e.get("q", "0")) == "1":
            continue
        dur = parse_duration_sec(e)
        exact = str(e.get("exact", "0")) == "1"
        has_sec = str(e.get("hasSeconds", "0")) == "1"
        rec = by_pid.get(pid)
        if rec is None:
            by_pid[pid] = {"t": t, "durs": [dur] if dur is not None else [], "exact": exact, "has_sec": has_sec}
        else:
            if dur is not None:
                rec["durs"].append(dur)
            if exact:
                rec["exact"] = True
            if has_sec:
                rec["has_sec"] = True
            # prefer earlier/primary time if exact
            if exact and not rec["exact"]:
                rec["t"] = t
    out = []
    for pid, r in by_pid.items():
        dur = float(np.median(r["durs"])) if r["durs"] else None
        out.append((r["t"], dur, r["exact"], r["has_sec"]))
    out.sort(key=lambda x: x[0])
    # Also collapse any near-duplicates within 5 minutes (300 s) without same primaryID
    merged = []
    for item in out:
        if merged and (item[0] - merged[-1][0]) < 300:
            # keep whichever has duration
            if merged[-1][1] is None and item[1] is not None:
                merged[-1] = item
        else:
            merged.append(item)
    return merged

def analyze_geyser(name, erups):
    ts = np.array([x[0] for x in erups], dtype=np.float64) / 60.0 # minutes
    durs = np.array([x[1] if x[1] is not None else np.nan for x in erups], dtype=np.float64)
    n_tot = len(ts)
    n_dur = int(np.sum(~np.isnan(durs)))
    if n_tot < 20:
        print(f"{name:14s}: too few eruptions ({n_tot})")
        return
    gaps = np.diff(ts)
    # Estimate typical single-cycle interval from the lower mode (e.g. 25th-50th percentile of gaps > 15 min)
    valid_g = gaps[gaps > 10.0]
    med_g = float(np.median(valid_g))
    # For consecutive-triple analysis, test 2.0x and 3.0x median interval as max-gap filter
    # (filters out unobserved overnight gaps)
    print(f"\n--- {name} (N_erup={n_tot}, N_with_dur={n_dur}, raw_med_gap={med_g:.1f} min) ---")
    for mult in [1.8, 2.5]:
        max_gap = mult * med_g
        min_gap = 0.25 * med_g
        # Unmarked 3-gap motifs on contiguous runs where all 3 gaps in [min_gap, max_gap]
        c123=c321=c132=c231=c213=c312=0
        if len(gaps) >= 3:
            s1, s2, s3 = gaps[:-2], gaps[1:-1], gaps[2:]
            ok = (s1>=min_gap)&(s1<=max_gap)&(s2>=min_gap)&(s2<=max_gap)&(s3>=min_gap)&(s3<=max_gap)
            s1, s2, s3 = s1[ok], s2[ok], s3[ok]
            c123 = int(np.sum((s1<s2)&(s2<s3))); c321 = int(np.sum((s1>s2)&(s2>s3)))
            c132 = int(np.sum((s1<s3)&(s3<s2))); c231 = int(np.sum((s3<s1)&(s1<s2)))
            c213 = int(np.sum((s2<s1)&(s1<s3))); c312 = int(np.sum((s2<s3)&(s3<s1)))
        def z_pair(a, b):
            return (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
        z1, z2, z3 = z_pair(c123, c321), z_pair(c132, c231), z_pair(c213, c312)
        chi2 = z1*z1 + z2*z2 + z3*z3
        zm = z1
        n_tri = c123+c321+c132+c231+c213+c312

        # Marked M1 on events i with valid dur[i] and both dt_bef, dt_aft in [min_gap, max_gap]
        idx_ok = []
        for i in range(1, n_tot - 1):
            if not np.isnan(durs[i]):
                db = ts[i] - ts[i-1]
                da = ts[i+1] - ts[i]
                if min_gap <= db <= max_gap and min_gap <= da <= max_gap:
                    idx_ok.append((durs[i], db, da))
        n_m = len(idx_ok)
        if n_m >= 20:
            arr_d = np.array([x[0] for x in idx_ok])
            arr_b = np.array([x[1] for x in idx_ok])
            arr_a = np.array([x[2] for x in idx_ok])
            q80 = np.quantile(arr_d, 0.80)
            q50 = np.quantile(arr_d, 0.50)
            # M1: dt_after < dt_before (+) vs dt_after > dt_before (-)
            m80 = arr_d >= q80
            na80 = int(np.sum(arr_a[m80] < arr_b[m80]))
            nb80 = int(np.sum(arr_a[m80] > arr_b[m80]))
            M1_80 = z_pair(na80, nb80)
            m50 = arr_d >= q50
            na50 = int(np.sum(arr_a[m50] < arr_b[m50]))
            nb50 = int(np.sum(arr_a[m50] > arr_b[m50]))
            M1_50 = z_pair(na50, nb50)
            rho_a = spearmanr(arr_d, arr_a).statistic
            rho_b = spearmanr(arr_d, arr_b).statistic
            rho_r = spearmanr(arr_d, np.log(arr_a / arr_b)).statistic
            z_rat = rho_r * math.sqrt(n_m - 2) / math.sqrt(max(1e-12, 1 - rho_r*rho_r))
            cv_d = float(np.std(arr_d) / np.mean(arr_d))
            print(f"  cut={mult:.1f}x [{min_gap:.0f},{max_gap:.0f}m]: n_tri={n_tri:5d} chi2={chi2:6.2f} zm={zm:+5.2f} | n_dur={n_m:5d} CV_d={cv_d:.2f} M1_q80={M1_80:+6.2f} ({na80}/{nb80}) M1_q50={M1_50:+6.2f} ({na50}/{nb50}) rho_aft={rho_a:+.3f} rho_bef={rho_b:+.3f} z_rat={z_rat:+6.2f}")
        else:
            print(f"  cut={mult:.1f}x [{min_gap:.0f},{max_gap:.0f}m]: n_tri={n_tri:5d} chi2={chi2:6.2f} zm={zm:+5.2f} | n_dur={n_m} (too few)")

print("=== PART 1: GEYSERTIMES PRIMARY CATALOG (2016-2025) ===")
for gid, name in GEYSERS:
    entries = fetch_geyser(gid, name)
    erups = dedup_eruptions(entries)
    analyze_geyser(name, erups)

# === PART 2: PULSAR GLITCH GIANT-GLITCH REGIME SPLIT (P1c) ===
print("\n=== PART 2: PULSAR GLITCHES PER-PULSAR DISPERSION & REGIME SPLIT (P1c) ===")
class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows, self.cur_row, self.cur_cell = [], None, None
    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t == "tr":
            if self.cur_row is not None: self.rows.append(self.cur_row)
            self.cur_row = []
        elif t in ("td", "th") and self.cur_row is not None:
            self.cur_cell = []
    def handle_endtag(self, tag):
        t = tag.lower()
        if t in ("td", "th") and self.cur_cell is not None:
            self.cur_row.append(" ".join("".join(self.cur_cell).split()))
            self.cur_cell = None
        elif t == "tr" and self.cur_row is not None:
            self.rows.append(self.cur_row)
            self.cur_row = None
    def handle_data(self, data):
        if self.cur_cell is not None:
            self.cur_cell.append(data)

with open("/workspace/axiom-zero/notes/cycle139/glitches_jb.html", errors="ignore") as f:
    tp = TableParser()
    tp.feed(f.read())

glitches = {}
for row in tp.rows:
    if len(row) < 7: continue
    if re.match(r"^\d+$", row[0]):
        jname = row[2] or row[1]
        try:
            mjd = float(row[4]); dff = float(row[6])
        except ValueError:
            continue
        if 35000 <= mjd <= 70000 and dff > 0:
            glitches.setdefault(jname, []).append((mjd, dff))
for k in glitches:
    glitches[k].sort(key=lambda x: x[0])

print(f"{'Pulsar':14s} {'N':>3s} {'med_dF':>8s} {'CV_dF':>6s} {'CV_dt':>6s} {'rho_aft':>8s} {'rho_bef':>8s} {'M1_q50':>8s} {'(na/nb)':>9s}")
per_psr = []
for jname, ev in sorted(glitches.items(), key=lambda kv: -len(kv[1])):
    if len(ev) < 10: continue
    ts = np.array([x[0] for x in ev])
    vs = np.array([x[1] for x in ev])
    g = np.diff(ts)
    cv_s = float(np.std(vs) / np.mean(vs))
    cv_t = float(np.std(g) / np.mean(g))
    s_mid = vs[1:-1]; db = g[:-1]; da = g[1:]
    ra = spearmanr(s_mid, da).statistic
    rb = spearmanr(s_mid, db).statistic
    q50 = np.median(vs)
    m50 = s_mid >= q50
    na = int(np.sum(da[m50] < db[m50])); nb = int(np.sum(da[m50] > db[m50]))
    m1 = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    print(f"{jname:14s} {len(ev):3d} {np.median(vs):8.1f} {cv_s:6.2f} {cv_t:6.2f} {ra:+8.3f} {rb:+8.3f} {m1:+8.2f} {f'({na}/{nb})':>9s}")
    per_psr.append((jname, len(ev), float(np.median(vs)), cv_s, cv_t, ra, rb, na, nb))

# Pool N>=5 pulsars split by CV_size < 0.7 (characteristic/narrow) vs CV_size >= 0.7 (broad/power-law)
for label, cond in [("Narrow/Characteristic (CV_dF < 0.7)", lambda cv: cv < 0.7),
                    ("Broad/Power-law (CV_dF >= 0.7)", lambda cv: cv >= 0.7)]:
    na80=nb80=na50=nb50=0
    n_psrs = 0
    s_all, db_all, da_all = [], [], []
    for jname, ev in glitches.items():
        if len(ev) < 5: continue
        ts = np.array([x[0] for x in ev]); vs = np.array([x[1] for x in ev])
        cv_s = float(np.std(vs) / np.mean(vs))
        if not cond(cv_s): continue
        n_psrs += 1
        g = np.diff(ts)
        s_mid, db, da = vs[1:-1], g[:-1], g[1:]
        q80, q50 = np.quantile(vs, 0.80), np.quantile(vs, 0.50)
        m80 = s_mid >= q80; na80 += int(np.sum(da[m80] < db[m80])); nb80 += int(np.sum(da[m80] > db[m80]))
        m50 = s_mid >= q50; na50 += int(np.sum(da[m50] < db[m50])); nb50 += int(np.sum(da[m50] > db[m50]))
        s_all.extend(s_mid / np.median(vs)); db_all.extend(db / np.median(g)); da_all.extend(da / np.median(g))
    s_all, db_all, da_all = np.array(s_all), np.array(db_all), np.array(da_all)
    m1_80 = (na80-nb80)/math.sqrt(na80+nb80) if (na80+nb80) else 0.0
    m1_50 = (na50-nb50)/math.sqrt(na50+nb50) if (na50+nb50) else 0.0
    ra = spearmanr(s_all, da_all).statistic; rb = spearmanr(s_all, db_all).statistic
    rr = spearmanr(s_all, np.log(da_all/db_all)).statistic
    zr = rr * math.sqrt(len(s_all)-2) / math.sqrt(max(1e-12, 1-rr*rr))
    print(f"POOLED {label}: {n_psrs} psrs, n={len(s_all)}, M1_q80={m1_80:+.2f} ({na80}/{nb80}), M1_q50={m1_50:+.2f} ({na50}/{nb50}), rho_aft={ra:+.3f}, rho_bef={rb:+.3f}, z_rat={zr:+.2f}")
