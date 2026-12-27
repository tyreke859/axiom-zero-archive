import re

with open("/workspace/axiom-zero/notes/cycle137/entry.md") as f:
    entry = f.read().strip()

# 1. Append E175 to journal.md and update T45 row in Open threads
with open("/workspace/axiom-zero/journal.md") as f:
    j = f.read()

if "## E175 —" not in j:
    j = j.rstrip() + "\n\n" + entry + "\n"

new_t45_status = (
    "active (H45.19/H45.20/H45.24/H45.27b established; H45.13e SH-basin SI+SP MJO lock replicated; "
    "H45.23b tornado outbreak arrow RETIRED E174; H45.25 symplectic R-box reversibility verified; "
    "H45.27b Collatz 3n+1 vs 3n-1 15σ–16σ mirror arrow PROVEN via n->-n conjugacy; "
    "H45.28b GOES Within-AR arrow partly confounded by West-limb visibility loss, modest |lon|<=45° residual; "
    "H45.26b 20-AA Fano30+dyad mechanism FALSIFIED — hierarchy still unexplained; "
    "H45.29 d(n)/Mertens controls clean; H45.30 FAST FRB 20201124A strictly reversible like Solar Flares — needs FRB 121102 FAST / 20220912A replication)"
)
new_t45_next = (
    "**Cycle 137 (E175, notes/cycle137/):** "
    "(1) **F1 (H45.27b ESTABLISHED):** Collatz 3n+1 replicates out-of-sample on [10^6,10^7] (full χ²=250.49, zm=+12.26; block-flat χ²=371.42, zm=+15.15; odd +10.47) and 3n-1 INVERTS PERFECTLY (full χ²=367.85, zm=-14.99; block-flat χ²=407.04, zm=-16.18; odd -11.80) via exact n->-n conjugacy (left-dense clusters z=+10.83 vs right-dense z=-12.19). "
    "(2) **F2 (H45.28b REFINED):** GOES Within-AR East [-60,0] is flat (zm=-0.14) while West [0,+60] is +2.65 (>=C1.0); central |lon|<=45° retains modest residual (χ²=6.60–9.04, zm=+1.73..+1.98). "
    "(3) **F3 (H45.26b FALSIFIED):** Fano30+DyadEx explains only R²=0.32–0.52 (G has Fano30<1 yet max Δr_ord); gap<=5 C collapse fails in E. coli (12.5%) & M. jannaschii (-69.4%). "
    "(4) **LS-1 (H45.29):** d(n) top-2% is reversible (χ²=1.15–2.23); Mertens M(n)==0 Q4 Δr_ord=-0.0388 collapses to +0.0030 when removing μ(n)=0 gap=1 stalls. "
    "(5) **LS-2 (H45.30 SURVIVOR):** FAST FRB 20201124A (N=1,863, 89 sessions) is Q2 & strictly time-reversible (χ²=3.98 raw; SNR>=15/30 χ²=1.22/1.07; L-RES 2.00–3.26), matching Solar Flares rather than Omori crustquakes → next: replicate on FAST FRB 20121102A (Li+2021) / FRB 20220912A (Zhang+2023) & test new sequence mechanisms for H45.26."
)

lines = j.splitlines()
updated = False
for i, line in enumerate(lines):
    if line.startswith("| T45 |"):
        parts = line.split("|")
        if len(parts) >= 7:
            parts[3] = " " + new_t45_status + " "
            parts[4] = " 2026-12-27 (E160–E175) "
            parts[5] = " " + new_t45_next + " "
            lines[i] = "|".join(parts)
            updated = True
            break
assert updated, "Failed to find | T45 | row in journal.md"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write("\n".join(lines) + "\n")

# 2. Append E175 to knowledge-index.md & add E175 to Related of E174, E173, E172, E169
with open("/workspace/axiom-zero/notes/knowledge-index.md") as f:
    ki = f.read()

ki_entry = """### E175 (2026-12-27 PT, Cycle 137) — T45 (cross-cutting T04, T44, T36, T38, T08, T37)
- **Subject:** Collatz 3n+1 vs 3n-1 15σ–16σ mirror-image number-line arrow (H45.27b); GOES Within-AR East–West limb confound catch (H45.28b); 20-AA Δr_ord two-mechanism falsification (H45.26b); multiplicative d(n) & Mertens M(n) controls (H45.29); FAST FRB 20201124A strict reversibility vs Omori crustquakes (H45.30).
- **Key findings:**
  - **F1 (H45.27b ESTABLISHED):** Collatz 3n+1 replicates out-of-sample on [10^6,10^7] (detrended top-2% full χ²=250.49, zm=+12.26; flat-density block-quantile χ²=371.42, zm=+15.15; odd +10.47) and 3n-1 INVERTS PERFECTLY (full χ²=367.85, zm=-14.99; block-flat χ²=407.04, zm=-16.18; odd -11.80) via exact n->-n conjugacy (left-dense clusters z=+10.83 vs right-dense z=-12.19; σ(n) first-drop lands in Q4).
  - **F2 (H45.28b REFINED):** GOES Within-AR East [-60°,0°] is flat (χ²=0.93–0.95, zm=-0.14..+0.46) while West [0°,+60°] is positive (>=C1.0 χ²=8.75, zm=+2.65); symmetric central meridian |lon|<=45° retains modest residual (χ²=6.60–9.04, zm=+1.73..+1.98, med_g 3.68h→4.40h), proving E174's χ²=16.00 was a sum of West-limb visibility loss + modest intrinsic AR decay.
  - **F3 (H45.26b FALSIFIED):** 2-feature model (Fano30 + isolated gap<=5 dyad excess) explains only R²=0.378 (E. coli), 0.523 (B. subtilis), 0.322 (M. jannaschii); G has Fano30<1 yet max Δr_ord; gap<=5 C dyad collapse fails in E. coli (12.5%) and worsens M. jannaschii (-69.4%).
  - **LS-1 (H45.29):** Divisor function d(n) top-2% on [10^4,10^6] is strictly reversible (χ²=2.23 full, 1.15 odd; Q1/Q4 dmarg=+0.120). Mertens M(n)==0 [1,10^7] (N=12,546) raw Q4 Δr_ord=-0.0388 collapses 100% to +0.0030 (matching 1D random walk +0.0027) when removing μ(n)=0 gap=1 stalls.
  - **LS-2 (H45.30 SURVIVOR):** FAST FRB 20201124A (Xu+2022 Nature, N=1,863, 89 sessions) lands in Q2 (-0.070,+0.010) and is strictly time-reversible (raw χ²=3.98, zm=+1.05; published WaitingTime.txt χ²=4.05; SNR>=15/30 χ²=1.22/1.07, zm=-0.42/-0.69; L-RES p=0.50..0.10 mean χ²=2.00–3.26), matching GOES Solar Flares rather than ComCat Omori crustquakes. Arecibo FRB 121102 (N=144, small-N) also reversible (χ²=1.69–4.85).
- **Structures:** COLLATZ 3n+1 / 3n-1 n->-n MIRROR-ARROW CONJUGACY (H45.27b); SOLAR LIMB-FORESHORTENING PARTIAL CONFOUND (H45.28b); MERTENS μ(n)=0 GAP=1 STALL Q4 MECHANISM (H45.29); REPEATING FRB SOLAR-FLARE-CLASS REVERSIBILITY (H45.30)
- **Methods / data on box:** notes/cycle137/: prereg.md, f1_h45_27b_collatz.c/.py, f1_h45_27b_verify.py, f2_h45_28b_goes_lon.py, f3_h45_26b_aa20_mech.py, ls1_h45_29_arith.c/.py, ls2_h45_30_frb.py, extra_checks.py, verify_cycle137.py, frb121102_arecibo.csv, frb20201124a_fast_bursts.txt, frb20201124a_fast_wait.txt, entry.md, update_archive.py
- **Open / unexplained:** Replicate H45.30 FRB reversibility on FAST FRB 20121102A (Li+2021, 1,652 bursts) & FRB 20220912A (Zhang+2023, 1,076 bursts); find actual sequence/structural driver of 3.5-Gyr conserved 20-AA Δr_ord (H45.26); asymptotic scaling of Collatz left-dense cluster skewness as n->∞.
- **Related:** E174, E173, E172, E169, E161
"""

if "### E175 (" not in ki:
    for target in ["### E174 ", "### E173 ", "### E172 ", "### E169 "]:
        idx = ki.find(target)
        if idx != -1:
            next_h = ki.find("\n### E", idx + 5)
            block = ki[idx:next_h] if next_h != -1 else ki[idx:]
            if "E175" not in block:
                block_new = re.sub(r"(- \*\*Related:\*\* [^\n]+)", r"\1, E175", block, count=1)
                ki = ki[:idx] + block_new + (ki[next_h:] if next_h != -1 else "")
    ki = ki.rstrip() + "\n" + ki_entry.lstrip()
    with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
        f.write(ki)

print("Updated journal.md and knowledge-index.md cleanly!")
