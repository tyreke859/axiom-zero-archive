#!/usr/bin/env python3
"""LS-3: Båth's-law top-gap ratio R = E[ln(X_1/X_2)] / E[ln(X_2/X_3)] across domains."""
import csv, glob, re
from collections import Counter, defaultdict
import numpy as np

rng = np.random.default_rng(123)

def eval_gaps(groups, label):
    """groups: list of arrays of values (each len >= 3)."""
    g12, g23 = [], []
    for arr in groups:
        a = np.sort(arr)[::-1]
        if len(a) >= 3 and a[2] > 0:
            g12.append(np.log(a[0] / a[1]))
            g23.append(np.log(a[1] / a[2]))
    g12 = np.array(g12)
    g23 = np.array(g23)
    R = g12.mean() / g23.mean()
    # Bootstrap CI on R
    n = len(g12)
    boots = []
    for _ in range(5000):
        idx = rng.integers(0, n, size=n)
        boots.append(g12[idx].mean() / g23[idx].mean())
    ci = np.percentile(boots, [2.5, 97.5])
    # Also dimensionless fraction f = g12 / (g12 + g23) where g12+g23>0
    mask = (g12 + g23) > 0
    frac = g12[mask] / (g12[mask] + g23[mask])
    print(f"{label:38s} | N={n:4d} | E[G12]={g12.mean():.4f} | E[G23]={g23.mean():.4f} | R={R:.3f} [{ci[0]:.3f}, {ci[1]:.3f}] | mean(G12/(G12+G23))={frac.mean():.3f}")

# 0. Exact theoretical baselines (Pareto and Lognormal)
for alpha in [1.0, 2.0]:
    grps = [rng.pareto(alpha, size=100) + 1.0 for _ in range(2000)]
    eval_gaps(grps, f"Synthetic i.i.d. Pareto(a={alpha}, N=100)")
for N_sz in [4, 20, 100]:
    grps = [np.exp(rng.normal(0, 1, size=N_sz)) for _ in range(2000)]
    eval_gaps(grps, f"Synthetic i.i.d. Lognorm(0,1, N={N_sz})")

# 1. Kepler 3+ planet radii
systems = defaultdict(list)
with open("/workspace/axiom-zero/notes/cycle60/koi.csv") as f:
    reader = csv.DictReader(row for row in f if not row.startswith("#"))
    for r in reader:
        if r["koi_disposition"] == "FALSE POSITIVE": continue
        try:
            rad = float(r["koi_prad"])
            if rad > 0: systems[r["kepid"]].append(rad)
        except: pass
kepler_grps = [v for v in systems.values() if len(v) >= 3]
eval_gaps(kepler_grps, "Kepler 3+ systems (planet radii)")
kepler_4p = [v for v in systems.values() if len(v) >= 4]
eval_gaps(kepler_4p, "Kepler 4+ systems (planet radii)")

# 2. English books (40 Gutenberg texts in cycle119)
STOPWORDS = {
    "the","of","and","to","a","in","that","is","was","he","for","it","with","as","his",
    "on","be","at","by","i","this","had","not","are","but","from","or","have","an","they",
    "which","one","you","were","her","all","she","there","would","their","we","him","been",
    "has","when","who","will","more","no","if","out","so","said","what","up","its","about",
    "into","than","them","can","only","other","new","some","could","time","these","two","may",
    "then","do","first","any","my","now","such","like","our","over","man","me","even","most",
    "made","after","also","did","many","before","must","through","back","years","where","much",
    "your","way","well","down","should","because","each","just","those","people","mr","how",
    "too","little","state","good","very","make","world","still","own","see","men","work","long",
    "get","here","between","both","life","being","under","never","day","same","another","know",
    "while","last","might","us","great","old","year","off","come","since","against","go","came",
    "right","used","take","three","himself","without","upon","again","s","t","d","ll","ve","re"
}
book_raw, book_content = [], []
for path in sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt")):
    with open(path, errors="ignore") as f:
        txt = f.read().lower()
    words = re.findall(r"[a-z]+", txt)
    c = Counter(words)
    top = [cnt for _, cnt in c.most_common(10)]
    if len(top) >= 3:
        book_raw.append(top)
    c_cont = [cnt for w, cnt in c.most_common(200) if w not in STOPWORDS]
    if len(c_cont) >= 3:
        book_content.append(c_cont[:10])
eval_gaps(book_raw, "Gutenberg 40 books (raw top words)")
eval_gaps(book_content, "Gutenberg 40 books (content words)")

# 3. US states' incorporated places (SUMLEV=162, POPESTIMATE2023)
state_places = defaultdict(list)
with open("/workspace/axiom-zero/notes/cycle74/sub-est2023.csv", encoding="latin-1") as f:
    reader = csv.DictReader(f)
    for r in reader:
        if r["SUMLEV"] == "162":
            try:
                pop = int(r["POPESTIMATE2023"])
                if pop > 0:
                    state_places[r["STNAME"]].append(pop)
            except: pass
us_grps = [v for v in state_places.values() if len(v) >= 3]
eval_gaps(us_grps, "US states (incorporated places, 2023)")
