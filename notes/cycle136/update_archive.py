import re

with open("/workspace/axiom-zero/notes/cycle136/entry.md") as f:
    entry = f.read().strip()

# 1. Append to journal.md and update T45 row in Open threads
with open("/workspace/axiom-zero/journal.md") as f:
    j = f.read()

if "## E174 —" not in j:
    j = j.rstrip() + "\n\n" + entry + "\n"

# Update T45 row in Open threads table
new_t45_status = (
    "active (H45.19/H45.20/H45.24 established; H45.13e SH-basin SI+SP MJO lock replicated; "
    "H45.23b tornado outbreak arrow RETIRED E174; H45.25 symplectic R-box reversibility verified; "
    "H45.26 3.5-Gyr conserved 20-AA Δr_ord spectrum open; "
    "H45.27 Collatz 3n+1 5.2σ number-line arrow = SURVIVOR needing 3n-1 follow-up; "
    "H45.28 GOES full-disk reversible vs Within-AR >=24h decay arrow needs |lon|<45° check)"
)
new_t45_next = (
    "**Cycle 136 (E174, notes/cycle136/):** "
    "(1) **F1 (H45.23b RETIRED):** SPC daily >=10 tornadoes/day fails 1980–2024 (χ²=3.18, p=0.253), 1990–2024 (4.74), EF>=1 >=5/day (3.58), year-detrended top-K (1.74–5.89), and SPC Hail (2.06–3.46). "
    "(2) **F2 (H45.25):** PM z=2.0 mid-laminar hits Q3 (-0.001, -0.103) with χ²=281.89; Standard Map Q3 is saddle-specific, and exact R-invariant box |p+0.5K sin θ|<0.35 collapses χ² from 12.7/12.3 to 0.36–2.10. "
    "(3) **LS-1 (H45.26):** Unfiltered 20-AA Δr_ord is deeply conserved across E. coli/B. subtilis/M. jannaschii (r=0.71–0.89; G,A,Q top; C,I,V,L bottom), unexplained by P_turn, |KD|, volume, or TOP-IDP → next: CxxC + low-complexity/repeat test. "
    "(4) **LS-2 (H45.27 SURVIVOR):** Detrended Collatz 3n+1 top-2% exceedances show Q2 (-0.075,+0.040) + 5.2σ number-line arrow (χ²=35.77, zm=+5.17), replicating in both halves & odd-only Syracuse (χ²=15.15, zm=+3.70) → next: 3n-1 sign-reversal test + [10^6,10^7]. "
    "(5) **LS-3 (H45.28):** GOES XRS 1996–2016 (N=36,534) full-disk is Q2 & L-RES-reversible (χ²=1.10–3.87), while Within-AR exposes L-SUPER-hidden >=24h decay arrow (χ²=16.00, zm=+3.58; <6h reversible 0.88; med_g 3.59h→4.46h) → next: |lon|<45° limb-foreshortening control."
)

lines = j.splitlines()
updated = False
for i, line in enumerate(lines):
    if line.startswith("| T45 |"):
        parts = line.split("|")
        # parts: ['', ' T45 ', ' Question ', ' Status ', ' Last touched ', ' Next step ', '']
        if len(parts) >= 7:
            parts[3] = " " + new_t45_status + " "
            parts[4] = " 2026-12-26 (E160–E174) "
            parts[5] = " " + new_t45_next + " "
            lines[i] = "|".join(parts)
            updated = True
            break
assert updated, "Failed to find | T45 | row in journal.md"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write("\n".join(lines) + "\n")

# 2. Update knowledge-index.md: append E174 & add E174 to Related of E173, E172, E169, E161
with open("/workspace/axiom-zero/notes/knowledge-index.md") as f:
    ki = f.read()

ki_entry = """### E174 (2026-12-26 PT, Cycle 136) — T45 (cross-cutting T37, T38, T08, T04, T44, T36)
- **Subject:** SPC tornado outbreak arrow retired (H45.23b); symplectic R-involution reversibility & Q3 target geometry (H45.25); 3.5-Gyr conserved 20-AA Δr_ord spectrum (H45.26); detrended Collatz 3n+1 5.2σ number-line arrow survivor (H45.27); GOES XRS solar flares full-disk reversibility vs Within-AR >=24h lifecycle arrow (H45.28).
- **Key findings:**
  - **F1 (H45.23b RETIRED):** SPC daily >=10 tornadoes/day fails 1980–2024 (χ²=3.18, p=0.253), 1990–2024 (4.74, p=0.113), EF>=1 >=5/day (3.58), year-detrended top-K/yr (1.74–5.89), and SPC Hail >=50/100/150/day (2.06–3.46).
  - **F2 (H45.25):** Pomeau–Manneville z=2.0 mid-laminar hits Q3 (-0.001, -0.103) with dissipative χ²=281.89; Standard Map Q3 is hyperbolic-saddle-specific; exact R-invariant box |p+0.5K sin θ|<0.35 collapses spurious unsymmetric-box χ² (12.73/12.26) to strictly reversible 0.36–2.10 across K=1.2..5.0.
  - **LS-1 (H45.26):** Unfiltered 20-AA Δr_ord is strongly conserved across E. coli, B. subtilis, M. jannaschii (r=+0.886, +0.825, +0.713; G,A,Q top; C,I,V,L bottom; C<25aa = -0.022..-0.045), unexplained by Chou–Fasman P_turn, |KD|, volume, or TOP-IDP.
  - **LS-2 (H45.27 SURVIVOR):** Detrended Collatz 3n+1 top-2% exceedances on [10^4,10^6] land in Q2 (-0.075,+0.040) with a 5.2σ positive number-line arrow (χ²=35.77, zm=+5.17, s_inc=+0.0108), replicating in [10^4,5e5] (27.89, +4.52), [5e5,10^6] (13.03, +2.89), and odd-only Syracuse (15.15, +3.70).
  - **LS-3 (H45.28):** NOAA GOES XRS 1996–2016 (N=36,534) full-disk flares are Q2 twins of ComCat/Tornadoes and strictly L-RES-reversible (χ²=1.10–3.87), while Within-AR exposes an L-SUPER-hidden >=24h decay arrow (χ²=16.00, zm=+3.58, s_inc=+0.0406; med_g 3.59h→4.46h; Cycles 23 & 24 same sign) with strictly reversible <6h pairs (χ²=0.88, ruling out short-scale Omori triggering).
- **Structures:** SYMPLECTIC R-INVOLUTION BOX REQUIREMENT (H45.25); 3.5-GYR CONSERVED 20-AA Δr_ord HIERARCHY (H45.26); COLLATZ 3n+1 DETRENDED NUMBER-LINE ARROW (H45.27); SOLAR FLARE FULL-DISK L-SUPER ERASURE OF WITHIN-AR LIFECYCLE DECAY (H45.28)
- **Methods / data on box:** notes/cycle136/: prereg.md, f1_h45_23b_tornado_followup.py, f2_h45_25_q3_chaos.py, ls1_h45_26_aa20_phase.py, ls2_h45_27_collatz_2d1d.py, ls3_h45_28_goes_flares.py, verify_cycle136.py, goes/goes-xrs-report_1996..2016.txt, entry.md, update_archive.py
- **Open / unexplained:** 3n-1 sign-reversal test & [10^6,10^7] check for H45.27; sequence mechanism (CxxC + low-complexity tracts) for H45.26 20-AA conservation; |lon|<45° limb-foreshortening control for H45.28 Within-AR >=24h arrow.
- **Related:** E173, E172, E169, E161, E139, E137
"""

if "### E174 (" not in ki:
    # Add E174 to Related of E173, E172, E169, E161
    for target in ["### E173 ", "### E172 ", "### E169 ", "### E161 "]:
        idx = ki.find(target)
        if idx != -1:
            next_h = ki.find("\n### E", idx + 5)
            block = ki[idx:next_h] if next_h != -1 else ki[idx:]
            if "E174" not in block:
                block_new = re.sub(r"(- \*\*Related:\*\* [^\n]+)", r"\1, E174", block, count=1)
                ki = ki[:idx] + block_new + (ki[next_h:] if next_h != -1 else "")
    ki = ki.rstrip() + "\n" + ki_entry.lstrip()
    with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
        f.write(ki)

print("Updated journal.md and knowledge-index.md cleanly!")
