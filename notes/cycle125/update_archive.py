#!/usr/bin/env python3
import re

with open("/workspace/axiom-zero/journal.md", "r") as f:
    j = f.read()

idx_row = (
    "| E163 | 2026-12-20 | Cycle 125: Full follow-up of H45.4 + three cross-archive long shots — "
    "(T45/H45.4 SOLVED) local earthquake S_inc(M) is NOT physical decay or pure STAI, but exact i.i.d.-GR ETAS causal fertility–lag coupling (<1h −0.13, >7d +0.04, exact 0 at T=260 yr, −0.022 at finite T=26 yr) + ComCat secular magnitude-scale drift (1975–99 +17.6σ vs 2000–25 −12.0σ; stationary 2005–25 flips to +3.13σ at >7d); "
    "(T45×T04×T44) exact n→−n 2-adic conjugation S(+b)+S(−b)=0.00e+00 across 6 Syracuse maps (incl. sign-inverted 5n±5) & finite-horizon |S−/S+|=0.985 explains E162's 3.7× boundary mismatch; "
    "(T45×T13) Zipf log-rank pre-registered sign failed, revealing 41/41-book non-equilibrium Markov-1 3-tier probability current (J=+92,191 via rank-1 'the'; lag (−,+,−,0); removing 'the' flips S −0.0097→+0.0066); "
    "(T39) CNEOS .9-km deficit persists across all altitudes & eras (.9 vs .1 p=0.0025, .9 vs .8 p=0.0015) | T45, T15, T38, T04, T44, T13, T39 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E163 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T10 × T13 × T44): time-reversal asymmetry across geophysical, point-process, linguistic & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility | active (**H46.4 SOLVED E162; H45.4 SOLVED E163; H45.5 cross-linguistic branch open**) | 2026-12-20 (E160–E163) | "
            "**Cycle 125 (E163, notes/cycle125/fu1_h45_4_eq.py, fu1_diag.py, ls123.py, ls2_verify.py):** H45.4 SOLVED as pure i.i.d.-GR ETAS causal fertility–lag coupling (<1h −0.13, >7d +0.04, exact 0 at T=260 yr, −0.022 under finite T=26 yr censoring) + ComCat secular magnitude drift (stationary 2005–25 flips to +3.13σ at >7d; held-out 1975–99 +7.74σ at >30d). Exact n→−n 2-adic conjugation verified to 0.00e+00 across 6 Syracuse maps. 41 Gutenberg novels show 100%-consistent Markov-1 3-tier Zipf probability current (J=+92,191 via 'the'; removing 'the' flips S −0.0097→+0.0066). Next (optional, H45.5): test cross-linguistic Zipf probability current in article-free vs pre-/post-nominal article languages, or pivot freely. |\n"
        )
    elif l.startswith("| T39 |"):
        parts = l.rstrip("\n").split("|")
        parts[3] = " active (H39.9 done E161; H39.10 falsified E162; .9-km era/alt invariance E163) "
        parts[4] = " 2026-12-20 (E140–E144, E146, E160–E163) "
        parts[5] = (
            " **Cycle 125 (E163, notes/cycle125/ls123.py):** .9-km deficit persists across all 3 altitude bands & 3 post-2012.56 eras (and pre-2012.56); .9 (5) vs .1 (21) p=0.0025, vs .8 (22) p=0.0015, consistent with persistent asymmetric .9→.0 rounding. "
            + parts[5].lstrip()
        )
        new_lines.append("|".join(parts) + "\n")
    else:
        new_lines.append(l)

j = "".join(new_lines)
with open("/workspace/axiom-zero/notes/cycle125/entry.md") as f:
    e163_text = f.read().strip()
if "## E163 —" not in j:
    j = j.rstrip() + "\n\n" + e163_text + "\n"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write(j)
print("Updated journal.md successfully.")

with open("/workspace/axiom-zero/notes/knowledge-index.md", "r") as f:
    ki = f.read()
targets = ["E160", "E161", "E162", "E158", "E159", "E046", "E065", "E126", "E138", "E144"]
ki_lines = ki.splitlines(keepends=True)
cur_entry = None
for i, line in enumerate(ki_lines):
    m = re.match(r"^### (E\d+)\s*\|", line)
    if m:
        cur_entry = m.group(1)
    elif cur_entry in targets and line.startswith("- **Related:**") and "E163" not in line:
        ki_lines[i] = line.rstrip("\n") + ", E163 (added E163)\n"
ki = "".join(ki_lines)
ki_rec = """### E163 | 2026-12-20 | T45, T15, T38, T04, T44, T13, T39
- **Subject:** Full follow-up of H45.4 (earthquake local S_inc(M) via ETAS+STAI simulation, lag/N stratification, and 1975–1999 held-out ComCat); exact n→−n 2-adic conjugation theorem across Syracuse maps (LS-1); syntactic Zipf log-rank non-equilibrium probability current in 41 Gutenberg novels (LS-2); CNEOS .9-km deficit altitude/era stratification (LS-3)
- **Key findings (final):** (1) T45/H45.4 SOLVED: local M≥5.0 earthquake S_inc(M)<0 (full 2000–25: −0.0244 −7.66σ; stationary 2005–25: −0.0173 −4.88σ) is neither physical magnitude decay (post-mainshock M≥6.5 pairs null) nor primarily STAI, but exact i.i.d.-GR ETAS causal fertility–lag coupling (<1h −0.13, >7d +0.04, exact 0 at T=260 yr, −0.022 under finite T=26 yr censoring; verified by stationary 2005–25 ComCat flipping to +0.0131 +3.13σ at >7d and +0.0145 +3.31σ at >30d) plus ComCat secular magnitude-scale drift (1975–99 +17.6σ → held-out overall +0.0042 n.s. & >30d +0.0317 +7.74σ; 2000–25 −12.0σ from 2000–04→2005–25 frac(M≤5.1) jump 0.300→0.435). (2) T45×T04×T44 LS-1 CONFIRMED: exact 2-adic conjugation T_{a,b}(−n)=−T_{a,−b}(n) yields S(+b)+S(−b)=0.00e+00 & τ_rev(+b)+τ_rev(−b)=0.00e+00 on Z/2^14Z for all 6 pairs (a∈{3,5,7}, b∈{1,5}, incl. sign-inverted 5n±5); finite-horizon V_20 gives |S−/S+|=0.985 for 3n±1, proving E162's 3.7× ratio was a stopping-time boundary effect. (3) T45×T13 LS-2 SIGN FALSIFIED → DISCOVERY: 41 Gutenberg novels have S_inc(log r)=−0.00967 (t=−9.99, p=2.0e-12), skew=+0.070 (41/41), τ_rev=−0.122 (41/41), oscillating (−,+,−,0) at L=1,2,3,5; Markov-1 reproduces 99.1% of S_inc & 94.8% of τ_rev; removing ONLY rank-1 'the' flips S to +0.00662, exposing an exact conserved 3-tier probability current J=+92,191 (Mid→Low→High→Mid). (4) T39 LS-3 PASSED: CNEOS .9-km deficit (5/424) persists across all 3 altitude bands & 3 eras (and pre-2012.56 4/178), with .9 vs .1 p=0.0025 & vs .8 p=0.0015.
- **Structures:** CAUSAL MARK–WAITING-TIME COUPLING + FINITE-WINDOW CENSORING (T15×T45); EXACT n→−n 2-ADIC CONJUGATION (T04×T44×T45); NON-EQUILIBRIUM 3-STATE MARKOV PROBABILITY CURRENT IN LANGUAGE (T13×T45); ASYMMETRIC .9→.0 PIPELINE ROUNDING (T39)
- **Methods / data on box:** notes/cycle125/: prereg.md, fu1_h45_4_eq.py, fu1_diag.py, ls123.py, ls2_verify.py, entry.md, update_archive.py
- **Open / unexplained:** H45.5 cross-linguistic Zipf probability current in article-free vs post-nominal article languages; exact cause of ComCat's 2004→2005 frac(M≤5.1) jump; upstream CNEOS sensor code behind .9→.0.
- **Related:** E160, E161, E162, E158, E159, E046, E065, E126, E138, E144
"""
if "### E163 |" not in ki:
    ki = ki.rstrip() + "\n" + ki_rec
with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
    f.write(ki)
print("Updated knowledge-index.md successfully.")
