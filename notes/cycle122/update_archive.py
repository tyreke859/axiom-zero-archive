#!/usr/bin/env python3
"""Append E160 to journal.md and knowledge-index.md cleanly (append-only, no deletions)."""
from pathlib import Path

jpath = Path("/workspace/axiom-zero/journal.md")
jtext = jpath.read_text()

e159_marker = "| E159 | 2026-12-19 |"
e160_idx_row = "| E160 | 2026-12-19 | Cycle 122: Four cross-archive long shots — (LS-2/T44) exact discrete renewal eigenvalue (1−q)e^{−λ}+q e^{(L−1)λ+2πiδ̃_k}=1 solves E159's 4–15% shortfall (Rayleigh bias P2a failed) & matches 5-adic k=106 to 0.5% (0.1084 vs 0.1078 vs Gaussian 0.1534) & 2-adic k=106 to 1.6–3.7%, predicting sub-quadratic overtones 1:3.155:5.542 (H44.3 SURVIVOR); (LS-4/T39×T36) CNEOS heaped-altitude PM excess H39.9 replicates independently in both 2012.56–2017.99 (+1.82±0.62) & 2018+ (+0.72±0.38) while non-heaped altitudes have no PM excess (p=0.43; H39.9 SURVIVOR), and RGO→NOAA 1976 splice collapses corrected sunspot-area H10 from 3.30 to 0.13 bits (f05: 0.202→0.999); (LS-3/T25×T18×T13×T15) HadCET daily temps break time-reversibility at 5.5σ (S_inc=+0.0061, τ_rev z=−4.54), Earth LOD is reversible (z=+0.32), 41 Gutenberg novels nearly symmetric (+0.0023, p=0.032, P3c failed), global quakes fail globally (+0.00065) due to spatial superposition but recover +0.0177 (z=+6.43) within 2°×2° cells; (LS-1/T08×T13) proteome-frequency Model B gain (Δz=−0.84) is mostly codon-degeneracy correlation (r=0.71, perm p=0.125 unweighted / 0.041 FH98), and ±1 frameshift optimality (p=0.00024) is largely inherited from single-base layout (r=0.70, linear resid z=−0.73) | T44, T39, T08, T13, T15, T16, T18, T25, T36, T41 |"

t44_new_row = "| T44 | Cross-investigation (T04 × T05): does the Gaussian Diophantine phase-smearing law A_{mk}(P) ∝ exp(−2π²(mδ_k)²Var(b)) unify stopping-time convergent harmonics across p-adic Collatz-like maps and Benford lognormal damping, and what sets the small-n funnel prefactor A_k(0)? | active (**H44.1 CONFIRMED; H44.2 SOLVED; H44.3 SURVIVOR awaiting follow-up**) | 2026-12-19 (E158–E160) | **Cycle 122 (E160, notes/cycle122/):** H44.2 solved analytically: Rayleigh bias P2a failed, while exact discrete renewal eigenvalue (1−q)e^{−λ}+q e^{(L−1)λ+2πiδ̃_k}=1 reproduces 5-adic k=53 (0.891×), 5-adic k=106 to 0.5% (0.1078 vs 0.1084 obs vs 0.1534 Gauss), and 2-adic k=106 to 1.6–3.7%. Next (survivor H44.3): high-N unbinned test of sub-quadratic overtone ratios 1:3.155:5.542 (5-adic) & 1:3.644:7.249 (2-adic) and 3-adic k=42 residual (0.776 vs 0.981). Earlier E159: confirmed across 5 maps, convergent jumps, A_k(P0). |"

t39_marker = "| T39 |"

if "| E160 |" not in jtext:
    lines = jtext.splitlines()
    out = []
    inserted_idx = False
    updated_t44 = False
    updated_t39 = False
    for line in lines:
        if line.startswith("| T44 |"):
            out.append(t44_new_row)
            updated_t44 = True
            continue
        if line.startswith(t39_marker) and not updated_t39:
            # Append E160 H39.9 survivor note cleanly without deleting earlier notes
            parts = line.split("|")
            if len(parts) >= 6:
                parts[3] = " active (**H39.9 SURVIVOR awaiting full follow-up**; H39.1 revised E141) "
                parts[4] = " 2026-12-19 (E140–E144, E146, E160) "
                parts[5] = " **Cycle 122 (E160, notes/cycle122/):** H39.9 survived independent era split — integer-heaped altitudes carry the CNEOS PM excess in BOTH 2012.56–2017.99 (+1.82±0.62, p=0.0033) and 2018+ (+0.72±0.38, p=0.054), while non-heaped altitudes show no PM excess (+0.26±0.33, p=0.43; heaped frac rose 37.7%→46.2%, not a 2017 sensor proxy). Next (full follow-up of H39.9): test lat/lon rounding, energy, UT/weekday, and velocity precision vs altitude heaping. " + parts[5].strip() + " "
                line = "|".join(parts)
            updated_t39 = True
        out.append(line)
        if not inserted_idx and line.startswith(e159_marker):
            out.append(e160_idx_row)
            inserted_idx = True
    assert inserted_idx, "Failed to insert E160 index row"
    assert updated_t44, "Failed to update T44 row"
    entry_text = Path("/workspace/axiom-zero/notes/cycle122/entry.md").read_text()
    jpath.write_text("\n".join(out) + "\n\n" + entry_text)
    print("Updated journal.md with E160, T44, and T39.")
else:
    print("E160 already in journal.md")

kipath = Path("/workspace/axiom-zero/notes/knowledge-index.md")
kitext = kipath.read_text()

if "### E160 |" not in kitext:
    targets = {"E159", "E158", "E146", "E144", "E136", "E100", "E081", "E079", "E074", "E069", "E020"}
    klines = kitext.splitlines()
    cur_e = None
    for i, l in enumerate(klines):
        if l.startswith("### E"):
            cur_e = l.split()[1]
        elif cur_e in targets and l.startswith("- **Related:**") and "E160" not in l:
            klines[i] = l + ", E160 (added E160)"
    e160_ki = """
### E160 | 2026-12-19 | T44, T39, T08, T13, T15, T16, T18, T25, T36, T41
- **Subject:** Four cross-archive long shots: exact discrete renewal eigenvalue solving H44.2 & sub-quadratic overtones (T44); CNEOS heaped-altitude PM excess H39.9 across eras & RGO→NOAA 1976 sunspot-area rounding (T39×T36); time-reversal asymmetry across HadCET, LOD, 41 Gutenberg novels, and global earthquakes (T25×T18×T13×T15); genetic-code proteome-frequency & ±1 frameshift optimality (T08×T13)
- **Key findings (final):** LS-2 (T44): Rayleigh bias P2a failed, while exact discrete renewal eigenvalue (1−q)e^{−λ}+q e^{(L−1)λ+2πiδ̃_k}=1 solves E159's 4–15% shortfall with zero free parameters — matching 5-adic k=106 to 0.5% (0.1078 vs 0.1084 obs vs 0.1534 Gauss) & 2-adic k=106 to 1.6–3.7%, and predicting sub-quadratic overtone ratios 1:3.155:5.542 (5-adic) & 1:3.644:7.249 (2-adic) (H44.3 SURVIVOR). LS-4 (T39×T36): CNEOS heaped-altitude fraction rose slightly post-2017 (37.7%→46.2%, P4a-era failed), yet integer-heaped altitudes carry the PM velocity-solution excess in BOTH 2012.56–2017.99 (+1.82±0.62, p=0.0033) and 2018+ (+0.72±0.38, p=0.054), while non-heaped altitudes have no PM excess (+0.26±0.33, p=0.43; H39.9 SURVIVOR); RGO→NOAA 1976 splice collapses corrected sunspot-area H10 from 3.30 to 0.13 bits (f05: 0.202→0.999, 1997 null). LS-3 (T25×T18×T13×T15): HadCET daily temps break time-reversibility at 5.5σ (S_inc=+0.0061, τ_rev z=−4.54; falsifying Gaussian nulls), LOD is reversible (z=+0.32), 41 Gutenberg novels nearly symmetric (+0.0023, p=0.032, P3c failed), global quakes fail globally (+0.00065) due to spatial superposition but recover +0.0177 (z=+6.43) within 2°×2° cells. LS-1 (T08×T13): Swiss-Prot proteome-frequency Model B gain (Δz=−0.84) is mostly codon-degeneracy correlation (r=0.7135; AA-freq perm p=0.125 unweighted, 0.041 FH98); ±1 frameshift optimality (p=0.00024) is largely inherited from single-base layout (r=0.6977, linear resid z=−0.73).
- **Structures:** PERIOD SCALE SELECT NULL CLUSTER UNITS
- **Methods / data on box:** notes/cycle122/: prereg.md, ls1_genetic_freq.py, ls2_h44_2.py, ls3_time_rev.py, ls4_heaping.py, diag_posthoc.py, entry.md, update_archive.py; reuses notes/cycle2/gc_ms.py, cycle43/eopc04.txt, cycle62/cet_daily.txt, cycle97/g*.txt, cycle100/glob_*.csv, cycle102/fireball_all.json, cycle119/pg*.txt, cycle121/exp1a.out & exp1b.out.
- **Open / unexplained:** H44.3 high-N unbinned test of sub-quadratic overtone ratios (1:3.155:5.542 & 1:3.644:7.249) and 3-adic k=42 residual; H39.9 physical/pipeline origin of CNEOS integer-heaped altitudes (lat/lon rounding, energy, UT, velocity precision).
- **Related:** E159, E158, E146, E144, E136, E100, E081, E079, E074, E069, E020
"""
    kipath.write_text("\n".join(klines) + "\n" + e160_ki.lstrip())
    print("Updated knowledge-index.md with E160.")
else:
    print("E160 already in knowledge-index.md")
