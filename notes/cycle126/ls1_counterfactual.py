#!/usr/bin/env python3
"""LS-1 Counterfactual: Collapse gendered articles in es/fr/de -> <ART>, and split English 'the' -> 4 forms!"""
import glob, math, os, re
from collections import Counter
import numpy as np

WORD_RE = re.compile(r"[^\W\d_]+", re.UNICODE)

def strip_gutenberg(txt):
    m1 = re.search(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG.*?\*\*\*", txt, re.I)
    m2 = re.search(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG.*?\*\*\*", txt, re.I)
    return txt[(m1.end() if m1 else 0):(m2.start() if m2 else len(txt))]

def metrics(tokens):
    cnt = Counter(tokens)
    ranked = sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))
    rmap = {w: i+1 for i, (w, _) in enumerate(ranked)}
    r = np.array([rmap[w] for w in tokens], dtype=np.int64)
    lr = np.log(r.astype(np.float64))
    dx = np.diff(lr)
    pos = int((dx > 0).sum()); neg = int((dx < 0).sum()); nz = pos + neg
    S = (pos - neg) / (2.0 * nz)
    tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
    tau = float(tr.mean())
    dx2 = lr[2:] - lr[:-2]
    S2 = (int((dx2 > 0).sum()) - int((dx2 < 0).sum())) / (2.0 * int((dx2 != 0).sum()))
    tier = np.where(r <= 3, 0, np.where(r <= 50, 1, 2))
    T = np.zeros((3, 3), dtype=np.int64)
    np.add.at(T, (tier[:-1], tier[1:]), 1)
    Jn = int(T[1,0] - T[0,1]) / (len(r) - 1)
    return S, S2, tau, Jn, [w for w, _ in ranked[:4]]

def run_collapse(pattern, arts, label):
    files = sorted(glob.glob(pattern))
    raw_S, cf_S, raw_J, cf_J, raw_t, cf_t, raw_S2, cf_S2 = [], [], [], [], [], [], [], []
    top_cf = None
    for fn in files:
        toks = [w.lower() for w in WORD_RE.findall(strip_gutenberg(open(fn, encoding="utf-8", errors="ignore").read()))]
        if len(toks) < 5000: continue
        S0, S20, t0, J0, _ = metrics(toks)
        toks_cf = ["<ART>" if w in arts else w for w in toks]
        S1, S21, t1, J1, top1 = metrics(toks_cf)
        raw_S.append(S0); cf_S.append(S1); raw_J.append(J0); cf_J.append(J1)
        raw_t.append(t0); cf_t.append(t1); raw_S2.append(S20); cf_S2.append(S21)
        top_cf = top1
    print(f"[{label}] (n={len(raw_S)}, collapsed {sorted(arts)} -> <ART>, new top4={top_cf})")
    print(f"  RAW: S={np.mean(raw_S):+.5f} (<0: {sum(x<0 for x in raw_S)}/{len(raw_S)}) | S2={np.mean(raw_S2):+.5f} | tau={np.mean(raw_t):+.5f} | J/N={np.mean(raw_J):+.5f}")
    print(f"  CF : S={np.mean(cf_S):+.5f} (<0: {sum(x<0 for x in cf_S)}/{len(cf_S)}) | S2={np.mean(cf_S2):+.5f} | tau={np.mean(cf_t):+.5f} | J/N={np.mean(cf_J):+.5f}")

print("=== LS-1 COUNTERFACTUAL 1: COLLAPSE INFLECTED DEFINITE ARTICLES -> <ART> ===")
run_collapse("/workspace/axiom-zero/notes/cycle126/data/books/es_*.txt", {"el","la","los","las"}, "Spanish")
run_collapse("/workspace/axiom-zero/notes/cycle126/data/books/fr_*.txt", {"le","la","les","l"}, "French")
run_collapse("/workspace/axiom-zero/notes/cycle126/data/books/de_*.txt", {"der","die","das","den","dem","des"}, "German")

print("\n=== LS-1 COUNTERFACTUAL 2: SPLIT ENGLISH 'the' INTO 4 EQUAL FORMS ===")
rng = np.random.default_rng(42)
en_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt"))
raw_S, cf_S, raw_J, cf_J, raw_t, cf_t, raw_S2, cf_S2 = [], [], [], [], [], [], [], []
top_cf = None
for fn in en_files:
    toks = [w.lower() for w in WORD_RE.findall(strip_gutenberg(open(fn, encoding="utf-8", errors="ignore").read()))]
    if len(toks) < 5000: continue
    S0, S20, t0, J0, _ = metrics(toks)
    toks_cf = [f"the_{rng.integers(4)}" if w == "the" else w for w in toks]
    S1, S21, t1, J1, top1 = metrics(toks_cf)
    raw_S.append(S0); cf_S.append(S1); raw_J.append(J0); cf_J.append(J1)
    raw_t.append(t0); cf_t.append(t1); raw_S2.append(S20); cf_S2.append(S21)
    top_cf = top1
print(f"[English 4-split 'the'] (n={len(raw_S)}, new top4={top_cf})")
print(f"  RAW: S={np.mean(raw_S):+.5f} (<0: {sum(x<0 for x in raw_S)}/{len(raw_S)}) | S2={np.mean(raw_S2):+.5f} | tau={np.mean(raw_t):+.5f} | J/N={np.mean(raw_J):+.5f}")
print(f"  CF : S={np.mean(cf_S):+.5f} (<0: {sum(x<0 for x in cf_S)}/{len(cf_S)}) | S2={np.mean(cf_S2):+.5f} | tau={np.mean(cf_t):+.5f} | J/N={np.mean(cf_J):+.5f}")

# Clean Latin summary (excluding the 2 English-prefaced editions pg8738 and pg24967)
print("\n=== CLEAN LATIN SUMMARY (excluding English-prefaced pg8738, pg24967) ===")
for lbl, pat, excl in [("la_verse_clean", "/workspace/axiom-zero/notes/cycle126/data/books/la_pg*.txt", {"la_pg8738.txt"}),
                       ("la_prose_clean", "/workspace/axiom-zero/notes/cycle126/data/books/la_prose_*.txt", {"la_prose_pg24967.txt"})]:
    vals = []
    for fn in sorted(glob.glob(pat)):
        if os.path.basename(fn) in excl: continue
        toks = [w.lower() for w in WORD_RE.findall(strip_gutenberg(open(fn, encoding="utf-8", errors="ignore").read()))]
        vals.append(metrics(toks))
    print(f"  {lbl} (n={len(vals)}): mean S={np.mean([v[0] for v in vals]):+.5f} (>0: {sum(v[0]>0 for v in vals)}/{len(vals)}) | S2={np.mean([v[1] for v in vals]):+.5f} | tau={np.mean([v[2] for v in vals]):+.5f} | J/N={np.mean([v[3] for v in vals]):+.5f}")
