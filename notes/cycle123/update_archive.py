#!/usr/bin/env python3
import re

with open("/workspace/axiom-zero/journal.md", "r") as f:
    j = f.read()

idx_row = (
    "| E161 | 2026-12-19 | Cycle 123: Full follow-ups of H44.3 & H39.9 + two time-irreversibility long shots — "
    "(T44 concluded) exact discrete renewal eigenvalue confirmed across 12/12 complex overtone modes on 4 p-adic maps (N=2e6/P; all 12 c_k within 1.6σ, |ω_k| within 0.1–4.2%, Gaussian rejected 4–19.5σ; 3-adic k=42 E160 anomaly resolved as MC noise); "
    "(T39) CNEOS H39.9 PM excess survives UT/energy/lat/weekend controls (+0.988±0.321, p=0.0021) & extends to .5-km heaping (+23.5 pp vs +3.4 pp; .9 depleted 5/424), though pooled interaction stays underpowered (p=0.10); "
    "(T45/T25) HadCET daily S_inc is zero for 1772–1919 (−0.00022) and jumps to +0.015 after ~1920 (+7.7σ) while τ_rev stays stationary at −0.025 (H46.4 SURVIVOR; seasonal contrast null p=0.62); "
    "(T15×T35) spatial superposition monotonically erases earthquake Omori A_gap from +0.0415 (+11.9σ at 0.25°) to +0.0044 (+1.89σ global; declustered |z|≤0.62 at all scales), while tropical cyclones are time-symmetric at every scale | T44, T39, T45, T25, T15, T35, T36, T38, T41 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E161 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
t45_added = any(l.startswith("| T45 |") for l in lines)
for l in lines:
    if l.startswith("| T44 |"):
        new_lines.append(
            "| T44 | Cross-investigation (T04 × T05): does the Gaussian Diophantine phase-smearing law A_{mk}(P) ∝ exp(−2π²(mδ_k)²Var(b)) unify stopping-time convergent harmonics across p-adic Collatz-like maps and Benford lognormal damping, and what sets the small-n funnel prefactor? | concluded | 2026-12-19 (E158–E161) | "
            "**Concluded (E161, notes/cycle123/fu1_h44_3.py):** Solved with zero free parameters. The exact discrete renewal transfer-operator eigenvalue $(1-q_{\\text{up}})e^{-\\lambda} + q_{\\text{up}}e^{(L-1)\\lambda+2\\pi i\\tilde{\\delta}_k}=1$ (with deterministic small-$n$ prefactor $A_k(P_0)$ from E159) quantitatively predicts convergent locking, convergent jumps, sub-quadratic overtone decay ratios ($1:3.155:5.542$ on 5-adic, $1:3.644:7.249$ on 2-adic, $1:3.798:7.927$ on 3-adic), and sub-linear phase drifts across all 4 tested maps and 12/12 complex modes ($N=2\\times 10^6$/P; all 12 $c_k$ within $1.6\\sigma$, $|\\omega_k|$ within $0.1\\%$–$4.2\\%$, Gaussian rejected $4$–$19.5\\sigma$). E160\x27s 3-adic $k=42$ anomaly resolved as MC noise. Minor remaining unknown: whether 3-adic $k=42$\x27s $0.904\\times$ ($-1.6\\sigma$) vanishes at $P>160$. |\n"
        )
        if not t45_added:
            new_lines.append(
                "| T45 | Cross-investigation (T25 × T15 × T35 × T18): time-reversal asymmetry across geophysical & point-process systems, spatial superposition erasing, and HadCET\x27s post-1920 S_inc jump (H46.4) | active (**H46.4 SURVIVOR awaiting full follow-up**) | 2026-12-19 (E160–E161) | "
                "**Cycle 123 (E161, notes/cycle123/ls3_timerev_scale.py, ls4_superpos.py, diag_posthoc.py):** Spatial superposition monotonically erases earthquake Omori $A_{\\text{gap}}$ from $+0.0415$ ($+11.9\\sigma$ at $0.25^\\circ$) to $+0.0044$ ($+1.89\\sigma$ global; declustered $|z|\\le 0.62$ everywhere), while TC genesis is time-symmetric ($|z|\\le 1.63$). HadCET daily $S_{\\text{inc}}$ is zero for 1772–1919 ($-0.00022$) and jumps to $+0.015$ in 1920–2026 ($+7.7\\sigma$) while $\\tau_{\\text{rev}}$ stays stationary at $-0.025$ (unchanged by year-demeaning or rounding). Next (full follow-up of H46.4): check Parker, Legg & Folland (1992) HadCET observation-time / station-homogenization history around 1920–1974 and test an independent long European daily temperature series (De Bilt / Potsdam / Stockholm). |\n"
            )
            t45_added = True
    elif l.startswith("| T39 |"):
        parts = l.rstrip("\n").split("|")
        parts[3] = " active (H39.9 full follow-up done E161; H39.1 revised E141) "
        parts[4] = " 2026-12-19 (E140–E144, E146, E160–E161) "
        parts[5] = (
            " **Cycle 123 (E161, notes/cycle123/fu2_h39_9.py, diag_posthoc.py; live CNEOS 2026-12-19 N=602):** "
            "H39.9 full follow-up: heaped-altitude PM excess survives UT, energy, lat, alt & weekend controls ($\\beta_{\\text{PM}}=+0.988\\pm 0.321, p=0.0021$; continuous $\\sin\\text{LT}$ $p=0.0085$), extends to .5-km heaping (alt%0.5==0 $N=238$: vel 58%, PM−AM +23.5 pp vs non-0.5-heaped $N=186$: vel 83%, PM−AM +3.4 pp, $p=0.70$; .9 depleted 5/424), though pooled interaction stays $p=0.10$ at $N=424$. Next: out-of-sample check on future 2026–2027 CNEOS events, or test unit-conversion/rounding origin of .9 deficit. "
            + parts[5].lstrip()
        )
        new_lines.append("|".join(parts) + "\n")
    else:
        new_lines.append(l)

j = "".join(new_lines)
with open("/workspace/axiom-zero/notes/cycle123/entry.md") as f:
    e161_text = f.read().strip()
if "## E161 —" not in j:
    j = j.rstrip() + "\n\n" + e161_text + "\n"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write(j)
print("Updated journal.md successfully.")

with open("/workspace/axiom-zero/notes/knowledge-index.md", "r") as f:
    ki = f.read()
targets = ["E158", "E159", "E160", "E144", "E146", "E100", "E074", "E126"]
ki_lines = ki.splitlines(keepends=True)
cur_entry = None
for i, line in enumerate(ki_lines):
    m = re.match(r"^### (E\d+)\s*\|", line)
    if m:
        cur_entry = m.group(1)
    elif cur_entry in targets and line.startswith("- **Related:**") and "E161" not in line:
        ki_lines[i] = line.rstrip("\n") + ", E161 (added E161)\n"
ki = "".join(ki_lines)
ki_rec = """### E161 | 2026-12-19 | T44, T39, T45, T25, T15, T35, T36, T38, T41
- **Subject:** Full follow-ups of H44.3 (exact discrete renewal eigenvalue across 4 p-adic maps) & H39.9 (CNEOS heaped-altitude PM excess); scale/seasonal time-irreversibility across HadCET & geophysical oscillators (H46.2/H46.4); spatial superposition erasing of earthquake vs TC time-irreversibility (H46.3)
- **Key findings (final):** (1) T44 CONCLUDED: exact discrete renewal eigenvalue (1−q)e^{−λ}+q e^{(L−1)λ+2πiδ̃_k}=1 confirmed across 12/12 complex overtone modes on 5-adic, 2-adic (3n±1)/2, and 3-adic (4n±1)/3 (N=2e6/P): all 12 c_k within 1.6σ of exact, all 12 |ω_k| within 0.1–4.2% of exact, Gaussian rejected 4–19.5σ (5-adic c_159/c_53=5.645±0.339 vs exact 5.542 vs Gaussian 9.000; 2-adic 7.330/7.216 vs exact 7.249); 3-adic k=42 E160 anomaly resolved as MC noise (0.904× exact, −1.6σ). (2) T39 H39.9: CNEOS heaped-altitude PM excess survives UT, energy, lat, alt & weekend controls (β_PM=+0.988±0.321, p=0.0021; sin_LT p=0.0085), extends to .5-km heaping (alt%0.5==0 N=238: vel 58%, PM−AM +23.5 pp vs non-0.5-heaped N=186: vel 83%, +3.4 pp, p=0.70; .9 depleted 5/424), pooled interaction underpowered p=0.10. (3) T45/T25 H46.4 SURVIVOR: HadCET daily S_inc peaks at 1d (+5.3σ), shows no seasonal DJF−JJA contrast (p=0.62), and is ZERO in 1772–1919 (−0.00022) before jumping to +0.015 in 1920–2026 (+7.7σ), while τ_rev stays stationary (−0.025) across all 254 years (not warming or rounding); monthly sunspots (−1.83σ S_inc, −2.90σ τ_rev) & Niño 3.4 (+2.85σ τ_rev) miss |z|>3. (4) T15×T35 H46.3: spatial superposition monotonically erases global M≥5.0 earthquake Omori A_gap from +0.0415 (+11.9σ at 0.25°) to +0.0044 (+1.89σ global; declustered |z|≤0.62 at all 9 scales), while Atlantic/NE Pacific TC genesis is strictly time-symmetric (|z|≤1.63).
- **Structures:** DISCRETE RENEWAL TRANSFER-OPERATOR EIGENVALUE (T44); HALF-INTEGER HEAPING & PRECISION FINGERPRINT (T39×T36); NON-STATIONARY S_INC vs STATIONARY TAU_REV SPLIT (T25×T45); SPATIAL SUPERPOSITION ERASING OF EXCITATORY vs REPULSIVE POINT-PROCESS IRREVERSIBILITY (T15×T35)
- **Methods / data on box:** notes/cycle123/: prereg.md, fireball_live_20261219.json, fu1_h44_3.py, fu1_raw.out, fu2_h39_9.py, ls3_timerev_scale.py, ls4_superpos.py, diag_posthoc.py, entry.md, update_archive.py
- **Open / unexplained:** H46.4 cause of HadCET ~1920 S_inc jump (Time-of-Observation Bias vs 20th-century synoptic shift); CNEOS .9 altitude deficit (5/424) & sensor metadata; minor 3-adic k=42 −1.6σ offset at P>160.
- **Related:** E158, E159, E160, E144, E146, E100, E074, E126, E138, E061
"""
if "### E161 |" not in ki:
    ki = ki.rstrip() + "\n" + ki_rec
with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
    f.write(ki)
print("Updated knowledge-index.md successfully.")