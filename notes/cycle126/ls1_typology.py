#!/usr/bin/env python3
"""LS-1 (H45.5): Cross-linguistic Zipf log-rank non-equilibrium probability current + Python code control."""
import glob, math, os, re, tokenize, io
from collections import Counter
import numpy as np
from scipy import stats

def s_inc_tau(x):
    dx = np.diff(x)
    pos = int((dx > 0).sum()); neg = int((dx < 0).sum()); nz = pos + neg
    S = (pos - neg) / (2.0 * nz) if nz > 0 else 0.0
    zS = S / (0.5 / math.sqrt(nz)) if nz > 0 else 0.0
    tr = np.sign(dx[:-1]) * dx[1:] - dx[:-1] * np.sign(dx[1:])
    tau = float(tr.mean())
    se_tau = float(tr.std(ddof=1) / math.sqrt(len(tr))) if len(tr) > 1 else 1.0
    zT = tau / se_tau if se_tau > 0 else 0.0
    sk = float(stats.skew(dx)) if len(dx) > 2 else 0.0
    return S, zS, tau, zT, sk, nz

def s_lag(x, L):
    dx = x[L:] - x[:-L]
    pos = int((dx > 0).sum()); neg = int((dx < 0).sum()); nz = pos + neg
    return (pos - neg) / (2.0 * nz) if nz > 0 else 0.0

def strip_gutenberg(txt):
    m1 = re.search(r"\*\*\*\s*START OF (?:THE|THIS) PROJECT GUTENBERG.*?\*\*\*", txt, re.I)
    m2 = re.search(r"\*\*\*\s*END OF (?:THE|THIS) PROJECT GUTENBERG.*?\*\*\*", txt, re.I)
    s = m1.end() if m1 else 0
    e = m2.start() if m2 else len(txt)
    return txt[s:e]

WORD_RE = re.compile(r"[^\W\d_]+", re.UNICODE)

def analyze_tokens(tokens):
    cnt = Counter(tokens)
    # Assign 1-based Zipf rank (ties broken deterministically by word)
    ranked = sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0]))
    rank_map = {w: i + 1 for i, (w, _) in enumerate(ranked)}
    r = np.array([rank_map[w] for w in tokens], dtype=np.int64)
    lr = np.log(r.astype(np.float64))
    S, zS, tau, zT, sk, nz = s_inc_tau(lr)
    S2 = s_lag(lr, 2)
    S3 = s_lag(lr, 3)
    # 3-tier probability current: 0 = rank 1..3, 1 = rank 4..50, 2 = rank >50
    tier = np.where(r <= 3, 0, np.where(r <= 50, 1, 2))
    # Transition counts
    T = np.zeros((3, 3), dtype=np.int64)
    np.add.at(T, (tier[:-1], tier[1:]), 1)
    # Net current around 1 -> 0 -> 2 -> 1
    J10 = int(T[1, 0] - T[0, 1])
    J02 = int(T[0, 2] - T[2, 0])
    J21 = int(T[2, 1] - T[1, 2])
    J_norm = J10 / max(1, len(r) - 1)
    # Markov-1 surrogate (1 run with fixed seed for fast comparison, exact theoretical S_M1 from empirical bigram table!)
    # Exact Markov-1 expectation of S_inc: sum_{a,b} P(a,b) * sign(log r(b) - log r(a)) / (2 * (1 - sum_a P(a,a)))
    # Wait: empirical S_inc IS ALREADY a function ONLY of consecutive pairs (w_t, w_{t+1})!
    # So any Markov-1 model with exact empirical bigram distribution reproduces S_inc identically (up to finite-sample Monte Carlo variance)!
    # For tau_rev (which is a 3-word / trigram statistic!), we compute exact 1-step Markov expectation via simulation:
    # Also compute S_inc after removing rank-1 word
    w1 = ranked[0][0]
    tok_no1 = [w for w in tokens if w != w1]
    lr_no1 = np.log(np.array([rank_map[w] for w in tok_no1], dtype=np.float64))
    S_no1, _, _, _, _, _ = s_inc_tau(lr_no1)
    top5 = [w for w, _ in ranked[:5]]
    return dict(N=len(tokens), V=len(ranked), S=S, zS=zS, tau=tau, zT=zT, sk=sk, S2=S2, S3=S3,
                J10=J10, J02=J02, J21=J21, J_norm=J_norm, S_no1=S_no1, top5=top5)

groups = {
    "en (pre-art SVO)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle119/pg*.txt")),
    "fr (pre-art SVO)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/fr_*.txt")),
    "de (pre-art V2/SOV)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/de_*.txt")),
    "es (pre-art SVO)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/es_*.txt")),
    "sv (suff-art SVO)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/sv_*.txt")),
    "pl (no-art prep SVO)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/pl_*.txt")),
    "ru (no-art prep SVO)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/ru_*.txt")),
    "la_verse (no-art SOV)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/la_pg*.txt")),
    "la_prose (no-art SOV)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/la_prose_*.txt")),
    "fi (no-art postp agglut)": sorted(glob.glob("/workspace/axiom-zero/notes/cycle126/data/books/fi_*.txt")),
}

print("=== LS-1: CROSS-LINGUISTIC ZIPF LOG-RANK PROBABILITY CURRENT ===")
for gname, files in groups.items():
    res = []
    for fn in files:
        with open(fn, encoding="utf-8", errors="ignore") as f:
            body = strip_gutenberg(f.read())
        toks = [w.lower() for w in WORD_RE.findall(body)]
        if len(toks) < 5000:
            continue
        r = analyze_tokens(toks)
        r["file"] = os.path.basename(fn)
        res.append(r)
    if not res:
        continue
    Ss = np.array([r["S"] for r in res])
    S2s = np.array([r["S2"] for r in res])
    taus = np.array([r["tau"] for r in res])
    Jns = np.array([r["J_norm"] for r in res])
    Sno1s = np.array([r["S_no1"] for r in res])
    print(f"\n[{gname}] (n={len(res)} books)")
    print(f"  mean S_inc={Ss.mean():+.5f} (sd={Ss.std(ddof=1) if len(Ss)>1 else 0:.5f}, <0: {(Ss<0).sum()}/{len(Ss)})"
          f" | S_L2={S2s.mean():+.5f} (>0: {(S2s>0).sum()}/{len(S2s)})"
          f" | tau={taus.mean():+.5f} (<0: {(taus<0).sum()}/{len(taus)})"
          f" | J/N={Jns.mean():+.5f} (>0: {(Jns>0).sum()}/{len(Jns)})"
          f" | S_no1={Sno1s.mean():+.5f}")
    if not gname.startswith("en"):
        for r in res:
            print(f"    {r['file']:22s} N={r['N']:6d} S={r['S']:+.5f}(z={r['zS']:+5.1f}) S2={r['S2']:+.5f} tau={r['tau']:+.4f} J/N={r['J_norm']:+.5f} S_no1={r['S_no1']:+.5f} top5={r['top5']}")

# Non-linguistic control: Python source code from /workspace/axiom-zero/notes
py_files = sorted(glob.glob("/workspace/axiom-zero/notes/cycle*/*.py"))
py_toks = []
for fn in py_files:
    try:
        with open(fn, encoding="utf-8", errors="ignore") as f:
            src = f.read()
        for tok in tokenize.generate_tokens(io.StringIO(src).readline):
            if tok.type in (tokenize.NAME, tokenize.OP, tokenize.NUMBER, tokenize.STRING):
                py_toks.append(tok.string if tok.type in (tokenize.NAME, tokenize.OP) else f"<{tokenize.tok_name[tok.type]}>")
    except Exception:
        continue
r_py = analyze_tokens(py_toks)
print(f"\n[Python code control: {len(py_files)} scripts, N={r_py['N']} tokens, V={r_py['V']}]")
print(f"  S_inc={r_py['S']:+.5f} (z={r_py['zS']:+.2f}) | S_L2={r_py['S2']:+.5f} | S_L3={r_py['S3']:+.5f} | tau={r_py['tau']:+.5f} (z={r_py['zT']:+.2f}) | J/N={r_py['J_norm']:+.5f} (J10={r_py['J10']}, J02={r_py['J02']}, J21={r_py['J21']}) | S_no1={r_py['S_no1']:+.5f} | top5={r_py['top5']}")
