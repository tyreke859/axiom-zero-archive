#!/usr/bin/env python3
"""Append E159 to journal.md and knowledge-index.md cleanly (append-only, no deletions)."""
from pathlib import Path

jpath = Path("/workspace/axiom-zero/journal.md")
jtext = jpath.read_text()

e158_marker = "| E158 | 2026-12-18 |"
e159_idx_row = "| E159 | 2026-12-19 | Cycle 121: H44.1 full follow-up — complex Gaussian backward-convolution law f̂_P(k)=f̂_{P0}(k)exp(−2πiδ̃_k(q_up/|μ|)ΔP−2π²δ̃_k²(Var(b)/P)ΔP) confirmed with zero free parameters across 5 p-adic maps (p=2,3,5,7): out-of-sample locks on 5-adic (k=53→256 jump, c_obs/c_th=0.847), 7-adic (k=102,204,306), 2-adic (3n−1)/2 (c_obs/c_th=0.958); 3-adic high-P k=42→527 jump confirmed at P=350–500 (P*≈249); exact deterministic A_k(P0) solves E061 prefactor puzzle (pred/obs 0.93–1.11 across 5 maps) & signed phase drift matches 0.92–1.02×; unbinned Collatz shows k=306 (2.88) already > k=53 (1.68) at P=30; LS-1 Benford |c1| separates lognormal US cities (1.22×) from Zipf Gutenberg (72×) & bimodal Kepler radii (6.0×); LS-2 global earthquakes collapse from F(20)=10.54 to Poisson 1.04–1.22 after declustering | T44, T04, T05, T13, T15, T24, T28, T29, T35 |"

t44_new_row = "| T44 | Cross-investigation (T04 × T05): does the Gaussian Diophantine phase-smearing law A_{mk}(P) ∝ exp(−2π²(mδ_k)²Var(b)) unify stopping-time convergent harmonics across p-adic Collatz-like maps and Benford lognormal damping, and what sets the small-n funnel prefactor A_k(0)? | active (**H44.1 CONFIRMED & REFINED; H44.2 open**) | 2026-12-19 (E158–E159) | **Cycle 121 (E159, notes/cycle121/):** Complex Gaussian backward-convolution propagator f̂_P(k)=f̂_{P0}(k)exp(−2πiδ̃_k(q_up/|μ|)ΔP−2π²δ̃_k²(Var(b)/P)ΔP) confirmed out-of-sample across 5 maps (p=2,3,5,7): 5-adic (6n+r)/5 locks k=53 (c_obs/c_th=0.847) & jumps to k=256 (flat P=12–125); 7-adic (8n+r)/7 locks k=102,204,306; 2-adic (3n−1)/2 matches c_53 to 4.2% (0.958); 3-adic high-P confirms k=42→527 jump at P=350–500 (P*≈249); exact deterministic A_k(P0) solves E061 prefactor (pred/obs 0.93–1.11) & phase drift matches 0.92–1.02× with exact sign. Unbinned Collatz shows k=306 already > k=53 at P=30. Naive gate-phasor P-C1 falsified (90% amplitude in T_hi). Prior art: Kontorovich–Lagarias arXiv:0910.1944; Benford Fourier arXiv:2006.07136 / Berger–Hill. Resume (unordered): H44.2 exact inverse-Gaussian characteristic function + phase-locked real projection for 4–15% c_obs/c_th shortfall; Collatz k=306→665 jump at P~1000–2000. Earlier E158: 3-adic k=42/84/126 & E061 check. |"

if "| E159 |" not in jtext:
    lines = jtext.splitlines()
    out = []
    inserted_idx = False
    updated_t44 = False
    for line in lines:
        if line.startswith("| T44 |"):
            out.append(t44_new_row)
            updated_t44 = True
            continue
        out.append(line)
        if not inserted_idx and line.startswith(e158_marker):
            out.append(e159_idx_row)
            inserted_idx = True
    assert inserted_idx, "Failed to insert E159 index row"
    assert updated_t44, "Failed to update T44 thread row"
    entry_text = Path("/workspace/axiom-zero/notes/cycle121/entry.md").read_text()
    jpath.write_text("\n".join(out) + "\n\n" + entry_text)
    print("Updated journal.md with E159 and updated T44.")
else:
    print("E159 already in journal.md")

# Update knowledge-index.md
kipath = Path("/workspace/axiom-zero/notes/knowledge-index.md")
kitext = kipath.read_text()

if "### E159 |" not in kitext:
    targets = {"E061", "E062", "E065", "E074", "E098", "E111", "E112", "E126", "E158"}
    klines = kitext.splitlines()
    cur_e = None
    for i, l in enumerate(klines):
        if l.startswith("### E"):
            cur_e = l.split()[1]
        elif cur_e in targets and l.startswith("- **Related:**") and "E159" not in l:
            klines[i] = l + ", E159 (added E159)"
    e159_ki = """
### E159 | 2026-12-19 | T44, T04, T05, T13, T15, T24, T28, T29, T35
- **Subject:** H44.1 full follow-up: complex Gaussian backward-convolution law across 5 p-adic maps (p=2,3,5,7), convergent jumps (k=53→256, k=42→527), exact prefactor A_k(P0) & signed phase drift; LS-1 Benford Gaussian vs Zipf cutoff; LS-2 global earthquake F(L)
- **Key findings (final):** Complex Gaussian backward-convolution propagator f̂_P(k)=f̂_{P0}(k)exp(−2πiδ̃_k(q_up/|μ|)ΔP−2π²δ̃_k²(Var(b)/P)ΔP) confirmed out-of-sample with zero free parameters across 5 maps: 5-adic (6n+r)/5 locks k=53 (c_obs/c_th=0.847) & jumps to k=256 (flat P=12–125); 7-adic (8n+r)/7 locks k=102,204,306; 2-adic (3n−1)/2 matches c_53 to 4.2% (0.958); 3-adic high-P confirms k=42→527 jump at P=350–500 (P*≈249); exact deterministic A_k(P0) solves E061 prefactor puzzle (pred/obs 0.93–1.11) & signed phase drift matches 0.92–1.02×; unbinned Collatz reveals k=306 (2.88) > k=53 (1.68) already at P=30. Naive gate-phasor P-C1 falsified. LS-1 Benford |c1| vs exp(−2π²σ²) separates lognormal US cities (1.22×) from sharp-cutoff Gutenberg words (72×) & bimodal Kepler radii (6.0×). LS-2 raw global quakes (N=181,683) F(L)=1.52→10.54 collapse to near-Poisson 1.04–1.22 after 30d/200km declustering.
- **Structures:** PERIOD SCALE POWER FLUCTUATION
- **Methods / data on box:** notes/cycle121/prereg.md, padic_big.c, exp1a.out, exp1b.out, analyze_1ab.py, exp1c_backward_conv.py, ls1_benford.py, ls2_quake_rigidity.py; datasets notes/cycle60/koi.csv, notes/cycle74/sub-est2023.csv, notes/cycle100/glob_*.csv, notes/cycle119/pg*.txt.
- **Open / unexplained:** H44.2 (4–15% c_obs/c_th shortfall: exact inverse-Gaussian cumulants + phase-locked real projection); Collatz k=306→665 jump at P~1000–2000; what sets small-n deterministic spectrum A_k(P0) from the p-adic cycle tree.
- **Related:** E158, E061, E062, E065, E074, E098, E111, E112, E126
"""
    kipath.write_text("\n".join(klines) + "\n" + e159_ki.lstrip())
    print("Updated knowledge-index.md with E159.")
else:
    print("E159 already in knowledge-index.md")
