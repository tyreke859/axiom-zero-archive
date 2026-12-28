import re, math, numpy as np
from html.parser import HTMLParser

class TableParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.rows = []; self.cur_row = None; self.cur_cell = None
    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t == "tr":
            if self.cur_row is not None: self.rows.append(self.cur_row)
            self.cur_row = []
        elif t in ("td", "th") and self.cur_row is not None: self.cur_cell = []
    def handle_endtag(self, tag):
        t = tag.lower()
        if t in ("td", "th") and self.cur_cell is not None:
            self.cur_row.append(" ".join("".join(self.cur_cell).split())); self.cur_cell = None
        elif t == "tr" and self.cur_row is not None:
            self.rows.append(self.cur_row); self.cur_row = None
    def handle_data(self, data):
        if self.cur_cell is not None: self.cur_cell.append(data)

with open("/workspace/axiom-zero/notes/cycle139/glitches_jb.html", errors="ignore") as f:
    tp = TableParser(); tp.feed(f.read())

glitches = {}
for row in tp.rows:
    if len(row) < 7 or not re.match(r"^\d+$", row[0]): continue
    jname = row[2] or row[1]
    try: mjd, dff = float(row[4]), float(row[6])
    except ValueError: continue
    if 35000 <= mjd <= 70000 and dff > 0:
        glitches.setdefault(jname, []).append((mjd, dff))
for k in glitches: glitches[k].sort(key=lambda x: x[0])

def eval_subset(sub_dict, min_dff=0.0, min_dt=0.0, label=""):
    na = nb = 0; sizes = []; aft = []; bef = []; psr_used = 0
    for k, ev in sub_dict.items():
        ev2 = [(t, s) for t, s in ev if s >= min_dff]
        if len(ev2) < 5: continue
        ts = np.array([x[0] for x in ev2]); vs = np.array([x[1] for x in ev2])
        g = np.diff(ts)
        q80 = np.quantile(vs, 0.80)
        med_v = np.median(vs); med_g = np.median(g)
        used = False
        for i in range(1, len(ts)-1):
            if g[i-1] < min_dt or g[i] < min_dt: continue
            used = True
            sizes.append(vs[i] / med_v); bef.append(g[i-1] / med_g); aft.append(g[i] / med_g)
            if vs[i] >= q80:
                if g[i] < g[i-1]: na += 1
                elif g[i] > g[i-1]: nb += 1
        if used: psr_used += 1
    z = (na - nb) / math.sqrt(na + nb) if (na + nb) > 0 else 0.0
    def sp(a, b):
        ra = np.argsort(np.argsort(a)).astype(float); rb = np.argsort(np.argsort(b)).astype(float)
        return float(np.corrcoef(ra, rb)[0, 1]) if len(a) > 3 else 0.0
    ra = sp(sizes, aft); rb = sp(sizes, bef)
    rat = np.log(np.maximum(aft, 1e-9) / np.maximum(bef, 1e-9))
    rr = sp(sizes, rat); zr = rr * math.sqrt(max(len(sizes)-1, 1))
    print(f"  {label:40s} ({psr_used:2d} psrs, n={len(sizes):3d}) | M1_q80={z:+5.2f} ({na}/{nb}) | rho_aft={ra:+.3f} rho_bef={rb:+.3f} rho_rat={rr:+.3f} (z={zr:+5.2f})")

print("=== LS-2A Obscuration & Leave-Out Controls ===")
eval_subset(glitches, min_dff=0.0,   min_dt=0.0,  label="All N>=5 (baseline)")
eval_subset(glitches, min_dff=100.0, min_dt=0.0,  label="Large only dF/F >= 100e-9 (no tiny)")
eval_subset(glitches, min_dff=500.0, min_dt=0.0,  label="Huge only  dF/F >= 500e-9")
eval_subset(glitches, min_dff=0.0,   min_dt=30.0, label="All N>=5, dt > 30 d (post-rec deadtime)")
eval_subset(glitches, min_dff=0.0,   min_dt=90.0, label="All N>=5, dt > 90 d")
excl_top3 = {k: v for k, v in glitches.items() if k not in ("0537-6910", "1740-3015", "1341-6220")}
eval_subset(excl_top3, min_dff=0.0,  min_dt=0.0,  label="EXCL top 3 (J0537, J1740, J1341)")
eval_subset(excl_top3, min_dff=100.0,min_dt=0.0,  label="EXCL top 3 & dF/F >= 100e-9")
