import re, math, glob, numpy as np
from html.parser import HTMLParser

# --- Part A: Jodrell Bank Pulsar Glitch Catalog ---
class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.cur_row = None
        self.cur_cell = None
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

# Find header row and parse glitch rows: columns usually [Index, Name, J-name, Gl#, MJD, err, dF/F (1e-9), err, ...]
glitches = {} # psr -> list of (mjd, dff)
for row in tp.rows:
    if len(row) < 7: continue
    # Match rows where col 0 is integer index and col 4 is MJD float (40000..65000)
    if re.match(r"^\d+$", row[0]):
        jname = row[2] or row[1]
        try:
            mjd = float(row[4])
            dff = float(row[6])
        except ValueError:
            continue
        if 35000 <= mjd <= 70000 and dff > 0:
            glitches.setdefault(jname, []).append((mjd, dff))

# Sort each pulsar's glitches by MJD
for k in glitches:
    glitches[k].sort(key=lambda x: x[0])

counts = sorted([(len(v), k) for k, v in glitches.items()], reverse=True)
print(f"=== LS-2A (H45.35): Jodrell Bank Pulsar Glitch Catalog ===")
print(f"Parsed {sum(len(v) for v in glitches.values())} glitches across {len(glitches)} pulsars.")
print("Top 12 glitching pulsars:", [(k, n) for n, k in counts[:12]])

def m1_and_corr(events_list):
    # events_list: list of [(t, size), ...] per pulsar (never crossing pulsars)
    na = nb = 0 # M1: dt_after < dt_before (+) vs dt_after > dt_before (-) for top-50% & top-20%
    na50 = nb50 = 0
    # Also continuous rank correlation (Spearman) between glitch size and dt_after vs dt_before
    sizes, dt_bef, dt_aft = [], [], []
    # Unmarked 3-point motifs (pooled within pulsars)
    c123 = c321 = c132 = c231 = c213 = c312 = 0
    for ev in events_list:
        if len(ev) < 3: continue
        ts = np.array([x[0] for x in ev], dtype=np.float64)
        vs = np.array([x[1] for x in ev], dtype=np.float64)
        g = np.diff(ts)
        # Filter zero gaps if any
        if len(g) >= 3:
            s1, s2, s3 = g[:-2], g[1:-1], g[2:]
            c123 += int(np.sum((s1 < s2) & (s2 < s3))); c321 += int(np.sum((s1 > s2) & (s2 > s3)))
            c132 += int(np.sum((s1 < s3) & (s3 < s2))); c231 += int(np.sum((s3 < s1) & (s1 < s2)))
            c213 += int(np.sum((s2 < s1) & (s1 < s3))); c312 += int(np.sum((s2 < s3) & (s3 < s1)))
        q80 = np.quantile(vs, 0.80)
        q50 = np.quantile(vs, 0.50)
        for i in range(1, len(ts) - 1):
            # Normalize by pulsar median size/gap for pooled Spearman
            sizes.append(vs[i] / np.median(vs))
            dt_bef.append(g[i-1] / np.median(g))
            dt_aft.append(g[i] / np.median(g))
            if vs[i] >= q80:
                if g[i] < g[i-1]: na += 1
                elif g[i] > g[i-1]: nb += 1
            if vs[i] >= q50:
                if g[i] < g[i-1]: na50 += 1
                elif g[i] > g[i-1]: nb50 += 1
    pz = lambda a, b: (a - b) / math.sqrt(a + b) if (a + b) > 0 else 0.0
    m1_80 = pz(na, nb); m1_50 = pz(na50, nb50)
    zm, zp, zt = pz(c123, c321), pz(c132, c231), pz(c213, c312)
    chi2 = zm*zm + zp*zp + zt*zt
    # Spearman r(size, dt_after) and r(size, dt_before)
    def spearman(a, b):
        ra = np.argsort(np.argsort(a)).astype(np.float64)
        rb = np.argsort(np.argsort(b)).astype(np.float64)
        return float(np.corrcoef(ra, rb)[0, 1]) if len(a) > 3 else 0.0
    r_aft = spearman(sizes, dt_aft); r_bef = spearman(sizes, dt_bef)
    # Signed difference test: does large glitch predict (dt_after - dt_before) > 0?
    # Rank correlation between size and log(dt_after / dt_before)
    ratio = np.log(np.maximum(dt_aft, 1e-9) / np.maximum(dt_bef, 1e-9))
    r_rat = spearman(sizes, ratio)
    z_rat = r_rat * math.sqrt(max(len(sizes) - 1, 1))
    return dict(n_ev=len(sizes), m1_80=m1_80, n80=na+nb, m1_50=m1_50, n50=na50+nb50,
                r_aft=r_aft, r_bef=r_bef, r_rat=r_rat, z_rat=z_rat, chi2=chi2, zm=zm)

# 1. PSR J0537-6910 alone
j0537_key = [k for k in glitches if "0537" in k]
for k in j0537_key:
    res = m1_and_corr([glitches[k]])
    print(f"  {k} (N={len(glitches[k])}): M1_q80={res['m1_80']:+.2f} (n={res['n80']}), M1_q50={res['m1_50']:+.2f} (n={res['n50']}) | rho(size,dt_aft)={res['r_aft']:+.3f} rho(size,dt_bef)={res['r_bef']:+.3f} rho(size,log(aft/bef))={res['r_rat']:+.3f} (z={res['z_rat']:+.2f}) | unmarked chi2={res['chi2']:.2f} zm={res['zm']:+.2f}")

# 2. Pooled multi-glitch pulsars: N >= 10 (with and without J0537), N >= 5 (without J0537)
for label, pred in [
    ("ALL pulsars N>=10", lambda k, v: len(v) >= 10),
    ("N>=10 EXCL J0537", lambda k, v: len(v) >= 10 and "0537" not in k),
    ("ALL pulsars N>=5", lambda k, v: len(v) >= 5),
    ("N>=5 EXCL J0537", lambda k, v: len(v) >= 5 and "0537" not in k),
]:
    sub = [v for k, v in glitches.items() if pred(k, v)]
    res = m1_and_corr(sub)
    print(f"  {label:20s} ({len(sub):2d} psrs, n_triples={res['n_ev']:3d}): M1_q80={res['m1_80']:+.2f} (n={res['n80']}), M1_q50={res['m1_50']:+.2f} (n={res['n50']}) | rho_aft={res['r_aft']:+.3f} rho_bef={res['r_bef']:+.3f} rho_rat={res['r_rat']:+.3f} (z={res['z_rat']:+.2f}) | chi2={res['chi2']:.2f} zm={res['zm']:+.2f}")

# Print top 5 individual pulsars with N>=20
print("  Individual top pulsars (N>=20):")
for n, k in counts:
    if n < 20: break
    res = m1_and_corr([glitches[k]])
    print(f"    {k:12s} (N={n:2d}): M1_q50={res['m1_50']:+.2f} (n={res['n50']}) | rho_aft={res['r_aft']:+.3f} rho_bef={res['r_bef']:+.3f} rho_rat={res['r_rat']:+.3f}")

# --- Part B: GOES >= M1.0 dt > 6h within-AR central-meridian (|lon| <= 45 deg) ---
print("\n=== LS-2B (H45.35): GOES >= M1.0 dt > 6h Within-AR & Central-Meridian Test ===")
import datetime
flares = [] # (t_hr, flux, ar, lon)
for fn in sorted(glob.glob("/workspace/axiom-zero/notes/cycle136/goes/goes-xrs-report_*.txt")):
    with open(fn, errors="ignore") as f:
        for line in f:
            if len(line) < 70 or not line.startswith("31777"): continue
            try:
                yy = int(line[5:7]); mm = int(line[7:9]); dd = int(line[9:11])
                yr = 1900 + yy if yy >= 70 else 2000 + yy
                # Peak time (cols 18-22) or start time (cols 13-17)
                hhmm = line[18:22].strip()
                if len(hhmm) != 4 or not hhmm.isdigit(): hhmm = line[13:17].strip()
                hh, mi = int(hhmm[:2]), int(hhmm[2:])
                if hh >= 24: hh -= 24; extra_d = 1
                else: extra_d = 0
                dt = datetime.datetime(yr, mm, dd, hh, mi) + datetime.timedelta(days=extra_d)
                t_hr = (dt - datetime.datetime(1996, 1, 1)).total_seconds() / 3600.0
                # Class & flux
                m_cls = re.search(r"\b([ABCMX])(\d{2})\b", line[55:68])
                if not m_cls: continue
                cls_ch, num = m_cls.group(1), int(m_cls.group(2)) / 10.0
                scale = {'A':1e-8,'B':1e-7,'C':1e-6,'M':1e-5,'X':1e-4}[cls_ch]
                flux = scale * num
                # Location e.g. N12W34
                m_loc = re.search(r"([NS])(\d{2})([EW])(\d{2})", line[25:40])
                lon = None
                if m_loc:
                    lon = int(m_loc.group(4)) * (1 if m_loc.group(3) == 'W' else -1)
                # NOAA AR number (usually near col 80-86)
                m_ar = re.search(r"\b(\d{4,5})\b", line[75:92])
                ar = m_ar.group(1) if m_ar else None
                flares.append((t_hr, flux, ar, lon))
            except Exception:
                continue

flares.sort(key=lambda x: x[0])
m_flares = [x for x in flares if x[1] >= 1e-5]
print(f"Loaded {len(flares)} total GOES flares, {len(m_flares)} >= M1.0 (with AR: {sum(1 for x in m_flares if x[2])}, with |lon|<=45: {sum(1 for x in m_flares if x[3] is not None and abs(x[3])<=45)})")

def test_goes_m1(flist, min_dt_hr, q=0.80, label=""):
    if len(flist) < 5:
        print(f"  {label}: too few ({len(flist)})"); return
    ts = np.array([x[0] for x in flist]); vs = np.array([x[1] for x in flist])
    g = np.diff(ts)
    qthr = np.quantile(vs, q)
    na = nb = 0
    for i in range(1, len(ts)-1):
        if vs[i] >= qthr and g[i-1] > min_dt_hr and g[i] > min_dt_hr:
            if g[i] < g[i-1]: na += 1
            elif g[i] > g[i-1]: nb += 1
    z = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    print(f"  {label:38s}: N={len(flist):4d} | dt>{min_dt_hr:4.1f}h M1 z={z:+5.2f} (na={na}, nb={nb})")

# Full-disk >= M1.0
test_goes_m1(m_flares, 0.0, label="Full-disk >=M1.0 (all dt)")
test_goes_m1(m_flares, 6.0, label="Full-disk >=M1.0 (dt>6h)")
test_goes_m1(m_flares, 12.0, label="Full-disk >=M1.0 (dt>12h)")

# Within-AR pooled (never crossing ARs!)
by_ar = {}
for x in m_flares:
    if x[2]: by_ar.setdefault(x[2], []).append(x)

def test_within_ar(ar_dict, min_dt_hr, lon_max=None, q=0.80, label=""):
    all_vs = [x[1] for lst in ar_dict.values() for x in lst if (lon_max is None or (x[3] is not None and abs(x[3]) <= lon_max))]
    if len(all_vs) < 10:
        print(f"  {label}: too few"); return
    qthr = np.quantile(all_vs, q)
    na = nb = n_used = 0
    for ar, lst in ar_dict.items():
        sub = [x for x in lst if (lon_max is None or (x[3] is not None and abs(x[3]) <= lon_max))]
        if len(sub) < 3: continue
        sub.sort(key=lambda x: x[0])
        ts = np.array([x[0] for x in sub]); vs = np.array([x[1] for x in sub])
        g = np.diff(ts)
        n_used += len(sub)
        for i in range(1, len(ts)-1):
            if vs[i] >= qthr and g[i-1] > min_dt_hr and g[i] > min_dt_hr:
                if g[i] < g[i-1]: na += 1
                elif g[i] > g[i-1]: nb += 1
    z = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    print(f"  {label:38s}: N={n_used:4d} | dt>{min_dt_hr:4.1f}h M1 z={z:+5.2f} (na={na}, nb={nb})")

test_within_ar(by_ar, 0.0, lon_max=None, label="Within-AR >=M1.0 (all lon, all dt)")
test_within_ar(by_ar, 6.0, lon_max=None, label="Within-AR >=M1.0 (all lon, dt>6h)")
test_within_ar(by_ar, 6.0, lon_max=45,   label="Within-AR >=M1.0 (|lon|<=45, dt>6h)")
test_within_ar(by_ar, 12.0, lon_max=45,  label="Within-AR >=M1.0 (|lon|<=45, dt>12h)")
