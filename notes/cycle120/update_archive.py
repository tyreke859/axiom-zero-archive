#!/usr/bin/env python3
"""Append E158 to journal.md and knowledge-index.md cleanly (append-only, no deletions)."""
from pathlib import Path

jpath = Path("/workspace/axiom-zero/journal.md")
jtext = jpath.read_text()

# 1. Insert E158 into Index table after E157
e157_marker = "| E157 | 2026-12-18 |"
e158_idx_row = "| E158 | 2026-12-18 | Cycle 120: Four cross-archive long shots — 3-adic (4n±1)/3 locks onto convergent k=42 (127× noise, overtones 84/126) & zero-parameter Gaussian phase-smearing law exp(−2π²(mδ_k)²Var(b)) unifies T04 Collatz decay (0.8518 vs E061 0.8528) with T05 Benford damping (H44.1 SURVIVOR); slow 3-adic 5-map washed out (LS-2a fail); Kepler super-GUE spacing r̃=0.657–0.688 is between-system scale, not within-system order (p=0.67); Båth top-gap R=1.21 in Kepler = small-N lognormal symmetry trap; TC Fano rises to 2.24 at L=20, solar F=0.035 matches RW null (p=0.58) | T44, T04, T05, T24, T27, T28, T15, T35 |"

if "| E158 |" not in jtext:
    lines = jtext.splitlines()
    out = []
    inserted_idx = False
    inserted_t44 = False
    for line in lines:
        out.append(line)
        if not inserted_idx and line.startswith(e157_marker):
            out.append(e158_idx_row)
            inserted_idx = True
        if not inserted_t44 and line.startswith("| T43 |"):
            t44_row = "| T44 | Cross-investigation (T04 × T05): does the Gaussian Diophantine phase-smearing law A_{mk}(P) ∝ exp(−2π²(mδ_k)²Var(b)) unify stopping-time convergent harmonics across p-adic Collatz-like maps and Benford lognormal damping, and what sets the small-n funnel prefactor A_k(0)? | active (**H44.1 SURVIVOR — needs full follow-up**) | 2026-12-18 (E158) | **Opened E158 (notes/cycle120/):** 3-adic (4n±1)/3 locks onto log_3(4) convergent k=42 (118–127× noise, overtones 84, 126); zero-parameter Gaussian phase-smearing matches 1:4:9 decay slopes within 4–11% (0.00352/0.01526/0.03227 vs 0.00396/0.01584/0.03564) and reproduces E061 Collatz 2^30→2^62 ratio to 0.12% (0.8518 vs 0.8528). Slow 3-adic (5n+r)/3 fails (Φ_k≫1). Resume: (1) out-of-sample test on a third convergent p-adic map (e.g. 5-adic (6n+r)/5 or 2-adic (3n−1)/2); (2) push 3-adic (4n±1)/3 to P=100–600 (GMP/bigints) to test k=42→527 jump; (3) model small-n funnel prefactor A_k(0). |"
            out.append(t44_row)
            inserted_t44 = True
    assert inserted_idx, "Failed to insert E158 index row"
    assert inserted_t44, "Failed to insert T44 thread row"
    entry_text = Path("/workspace/axiom-zero/notes/cycle120/entry.md").read_text()
    jpath.write_text("\n".join(out) + "\n\n" + entry_text)
    print("Updated journal.md with E158 and T44.")
else:
    print("E158 already in journal.md")

# 2. Update knowledge-index.md
kipath = Path("/workspace/axiom-zero/notes/knowledge-index.md")
kitext = kipath.read_text()

if "### E158 |" not in kitext:
    # Add E158 to Related lines of E061, E062, E098, E099, E106, E111, E126
    targets = {"E061", "E062", "E098", "E099", "E106", "E111", "E126"}
    klines = kitext.splitlines()
    cur_e = None
    for i, l in enumerate(klines):
        if l.startswith("### E"):
            cur_e = l.split()[1]
        elif cur_e in targets and l.startswith("- **Related:**") and "E158" not in l:
            klines[i] = l + ", E158 (added E158)"
    e158_ki = """
### E158 | 2026-12-18 | T44, T04, T05, T24, T27, T28, T15, T35
- **Subject:** Four cross-archive long shots: 3-adic Collatz-like convergent harmonic locking & Gaussian phase-smearing law (T04×T05), Kepler spacing repulsion (T24×T28), Båth top-gap ratio (T15×T24×T13×T29), and 1D spectral rigidity Fano factor (T28×T27×T35)
- **Findings:** LS-2a slow 3-adic (5n+r)/3 fails (Φ_k≫1 washes out harmonics). LS-2b 3-adic (4n±1)/3 locks onto log_3(4) convergent k=42 (amp 4.04–4.42, 118–127× noise; overtones k=84, 126; unique cycle [1], 100% entry via {5,7,9}; continuous-threshold Markov walk 0.0255 = 1× noise). Zero-parameter Gaussian phase-smearing law exp(−2π²(mδ_k)²Var(b)) matches 1:4:9 decay slopes across P=12..36 within 4–11% (0.00352/0.01526/0.03227 vs 0.00396/0.01584/0.03564) and reproduces E061 Collatz 2^30→2^62 ratio to 0.12% (0.8518 vs 0.8528) → **H44.1 SURVIVOR**. LS-1 Kepler 3+ ⟨r̃⟩=0.657 [0.629,0.684] (confirmed 0.688) > GUE & renewal null, but within-system 4+ lag-1 r=−0.392 matches permutation null −0.423 (p=0.674) and radius–spacing coupling vanishes controlling mean_s (p=0.287). LS-3 Kepler 3+ Båth R=1.214 [0.996,1.482] = small-N lognormal symmetry trap (N=3 symmetric R=1, N=4 lognormal 1.302); US states cities R=2.111 [1.452,3.190] matches Pareto 2.0. LS-4 Fano F(L): Riemann 0.551→0.020; Atlantic TC 0.950→2.235 (super-Poisson L≥5); solar minima 0.511→0.024 indistinguishable from i.i.d. RW null (p=0.53–0.61).
- **Structures:** GAUSSIAN MOD-1 CHARACTERISTIC-FUNCTION DAMPING exp(−2π²s²) (unifies T04 Collatz decay & T05 Benford); BETWEEN-VS-WITHIN-SYSTEM SCALE HETEROGENEITY (T24×T41/T43); SMALL-N ORDER-STATISTIC SYMMETRY TRAP; RENEWAL CV² FLOOR IN FANO FACTOR
- **Methods / data on box:** notes/cycle120/: prereg.md, ls1_kepler_spacing.py, ls1.out, ls2_3adic.c, ls2_analyze.py, ls2.out, ls2b_4map.c, ls2b_analyze.py, ls2b.out, ls2b_diag.py, ls2c_narrow.c, ls2c_analyze.py, ls3_bath_gaps.py, ls3.out, ls4_rigidity.py, ls4.out, entry.md
- **Open / unexplained:** H44.1 out-of-sample third p-adic map & k=42→527 (Collatz 53→306) convergent jump at high P; quantitative model of small-n funnel prefactor A_k(0).
- **Related:** E061, E062, E098, E099, E106, E107, E111, E126, E129, E074–E076, E065–E069, E112–E113, E146, E154–E157
"""
    kipath.write_text("\n".join(klines) + "\n" + e158_ki.strip() + "\n")
    print("Updated knowledge-index.md with E158 and back-links.")
else:
    print("E158 already in knowledge-index.md")
