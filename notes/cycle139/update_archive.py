import re

with open("/workspace/axiom-zero/notes/cycle139/entry.md") as f:
    entry = f.read().strip()

with open("/workspace/axiom-zero/journal.md") as f:
    j = f.read()

if "## E177 —" not in j:
    j = j.rstrip() + "\n\n" + entry + "\n"

new_t45_status = (
    "active (H45.19/H45.20/H45.24/H45.27b/H45.30b/H45.32b established; "
    "H45.32b hourly Kyoto Dst confirms intra-storm arrow vs inter-storm reversibility & non-monotonic sawtooth-noise resonance unifying ap/Dst/VIX/USGS rivers; "
    "H45.34 6 USGS rivers confirm dissipative-reservoir law; "
    "H45.35 SURVIVOR signed tripartite M1 axis: pulsar glitches M1=-4.30σ [-3.60σ excl J0537, survives >=100e-9 & dt>90d] vs FRBs ~0 vs ComCat +7.7σ — needs non-astrophysical recharge follow-up; "
    "H45.36 SS<=5 persistence generalizes to English prose R²=0.65–0.72, E. coli 'M' chi2=22.25 driven by start codon)"
)
new_t45_next = (
    "**Cycle 139 (E177, notes/cycle139/):** "
    "(1) **F-1 (H45.32b ESTABLISHED):** NASA OMNI2 hourly Kyoto Dst (1963–2025, N=552,264 h) confirms massive continuous sawtooth (z_down=+51.82, |dDst|>=10 z_rise=+40.09), intra-storm arrow at Dst<=-50 (chi2=26.71, zm=+3.44, M1=+5.86, M2=+23.53; replicates 1963–1993 & 1994–2025; CME M2=+19.14/2.97x vs CIR +8.39/1.81x), and strictly reversible inter-storm peaks (chi2=0.39–4.74) & onsets. Synthetic sawtooth+noise sweep proves non-monotonic resonance in unmarked chi2 (0.18 -> 327.30 -> 19.64), unifying ap/Dst vs VIX/rivers. "
    "(2) **LS-1 (H45.34):** 6 USGS rivers confirm 6/6 continuous sawtooth (+6 to +70σ), strong M1/M2 in flashy rain rivers (+15–18σ) vs weak/zero continental/snowmelt, 0/6 unmarked chi2, and reversible inter-flood peaks. "
    "(3) **LS-2 (H45.35 SURVIVOR):** Jodrell Bank pulsar glitches (734 glitches, 226 psrs) establish the M1<0 reservoir-recharge branch (all N>=5 M1=-4.30σ, z_rat=+5.53; excl J0537 -3.60σ; excl top 3 -3.05σ; survives dF/F>=100e-9 & dt>90d; unmarked chi2=1.64), separating neutron-star glitches (-) from repeating FRBs (0) and earthquakes (+). GOES >=M1.0 dt>6h collapses to -0.65 within-AR |lon|<=45° (n=38). → **next: full follow-up of H45.35 tripartite M1 law on non-astrophysical recharge systems (e.g., Old Faithful geyser) & bimodal/Vela vs scale-free pulsar glitchers**. "
    "(4) **LS-3 (H45.36):** Moby-Dick 26 letters are L->R reversible (0/26 chi2>15, P1 falsified) and Q2 (20/26), with SS<=5 explaining R²=0.652–0.718 of dord (generalizing 20-AA); E. coli's sole N->C arrow ('M' chi2=22.25) collapses to 9.63 when excluding the start codon."
)

lines = j.splitlines()
updated = False
for i, line in enumerate(lines):
    if line.startswith("| T45 |"):
        parts = line.split("|")
        if len(parts) >= 7:
            parts[3] = " " + new_t45_status + " "
            parts[4] = " 2026-12-27 (E160–E177) "
            parts[5] = " " + new_t45_next + " "
            lines[i] = "|".join(parts)
            updated = True
            break
assert updated, "Failed to find | T45 | row in journal.md"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write("\n".join(lines) + "\n")

with open("/workspace/axiom-zero/notes/knowledge-index.md") as f:
    ki = f.read()

ki_entry = """### E177 (2026-12-27 PT, Cycle 139) — T45 (cross-cutting T36, T38, T08, Hydrology, Astrophysics, Linguistics)
- **Subject:** Full follow-up of H45.32 on hourly Kyoto WDC Dst (OMNI2 1963–2025) + sawtooth-noise resonance law (H45.32b); cross-domain dissipative-reservoir test on 6 USGS river hydrographs (H45.34); signed tripartite M1 arrow in Jodrell Bank pulsar glitches & GOES within-AR check (H45.35); 1D symbolic sequence spatial reversibility & SS<=5 universality in E. coli 20-AA vs Moby-Dick (H45.36).
- **Key findings:**
  - **F-1 (H45.32b ESTABLISHED):** OMNI2 hourly Kyoto Dst (N=552,264 h) shows massive continuous sawtooth (z_down=+51.82, |dDst|>=10 z_rise=+40.09), intra-storm arrow at Dst<=-50 (chi2=26.71, zm=+3.44, M1=+5.86, M2=+23.53; replicates 1963–1993 & 1994–2025; CME M2=+19.14/2.97x vs CIR +8.39/1.81x), and strictly reversible inter-storm peaks (chi2=0.39–4.74) & rapid onsets. Synthetic sawtooth+noise sweep proves non-monotonic resonance of unmarked chi2 (0.18 at sigma=0 -> 327.30 at sigma=0.40 -> 19.64 at sigma=1.50), unifying ap/Dst vs VIX/rivers.
  - **LS-1 (H45.34):** 6 USGS rivers (1930–2025) show 6/6 continuous sawtooth (+6 to +70σ), strong marked intra-flood arrows in flashy rain rivers (Guadalupe M2=+17.62, French Broad M1=+8.83/M2=+15.48) vs weak/zero continental/snowmelt, 0/6 unmarked chi2 (tie suppression), and strictly reversible inter-flood peaks (chi2=0.06–5.90).
  - **LS-2 (H45.35 SURVIVOR):** Jodrell Bank pulsar glitches (734 glitches, 226 psrs) establish the M1<0 reservoir-recharge branch: all N>=5 M1_q80=-4.30 (z_rat=+5.53, rho_aft=+0.495 vs rho_bef=+0.028, unmarked chi2=1.64); survives excl J0537 (-3.60), excl top 3 (-3.05), dF/F>=100e-9 (-2.79, z_rat=+5.84), and dt>90 d (-3.88), separating neutron-star glitches (-) from repeating FRBs (0) and earthquakes (+). GOES >=M1.0 dt>6h collapses to -0.65 (17/21) within-AR |lon|<=45°.
  - **LS-3 (H45.36):** Moby-Dick 26 letters are L->R reversible (0/26 chi2>15, P1 falsified) and Q2 (20/26), with excess_adjacent_SS<=5 explaining R²=0.652–0.718 of dord (Markov-1 fails). E. coli's sole N->C arrow ('M' chi2=22.25) collapses to 9.63 when excluding position 0 (start codon).
- **Structures:** NON-MONOTONIC SAWTOOTH-NOISE ARROW RESONANCE (H45.32b); HYDROLOGIC DISSIPATIVE-RESERVOIR REGIME SPLIT (H45.34); SIGNED TRIPARTITE M1 AXIS (+ AFTERSHOCK / 0 ENVELOPE / - RECHARGE, H45.35); HIERARCHICAL SYMBOLIC SS<=5 UNIVERSALITY (H45.36)
- **Methods / data on box:** notes/cycle139/: prereg.md, f1_h45_32b_omni_dst.py, ls1_h45_34_usgs_rivers.py, ls2_h45_35_glitches_goes.py, ls2_glitch_controls.py, ls3_h45_36_symbolic_1d.py, verify_checks.py, omni/omni2_*.dat, usgs/*.rdb, glitches_jb.html, moby_dick.txt, entry.md, update_archive.py
- **Open / unexplained:** Full follow-up of H45.35 survivor on non-astrophysical recharge systems (Old Faithful geyser, volcanic repose) & why pulsar glitches >=500e-9 lose M1<0 (Vela-like characteristic vs scale-free); mild E. coli 'M' residual (chi2=7.13) after pos>=30.
- **Related:** E176, E175, E174, E172, E169
"""

if "### E177 (" not in ki:
    for target in ["### E176 ", "### E175 ", "### E174 ", "### E172 ", "### E169 "]:
        idx = ki.find(target)
        if idx != -1:
            next_h = ki.find("\n### E", idx + 5)
            block = ki[idx:next_h] if next_h != -1 else ki[idx:]
            if "E177" not in block:
                block_new = re.sub(r"(- \*\*Related:\*\* [^\n]+)", r"\1, E177", block, count=1)
                ki = ki[:idx] + block_new + (ki[next_h:] if next_h != -1 else "")
    ki = ki.rstrip() + "\n" + ki_entry.lstrip()
    with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
        f.write(ki)

print("Updated journal.md and knowledge-index.md with E177 cleanly!")
