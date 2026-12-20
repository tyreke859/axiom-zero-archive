#!/usr/bin/env python3
import re

with open("/workspace/axiom-zero/journal.md", "r") as f:
    j = f.read()

idx_row = (
    "| E162 | 2026-12-20 | Cycle 124: Full follow-up of H46.4 + three cross-archive long shots — "
    "(T45/H46.4 SOLVED) HadCET ~1920 S_inc jump refuted as synoptic shift by 270-yr Stockholm series (Δ=−0.0014, z=−0.55) and localized to HadCET Tmin flipping −0.0156 → +0.0062 (+6.73σ) with Tmax–Tmin lag shift (+0.171 → +0.290) & DJF/JJA contrast matching 09:00 UTC reset-boundary symmetry breaking (reproduced in reversible AR(1)+diurnal sim); "
    "(T45×T04×T10) primes (raw +1.68σ) & Odlyzko zeta zeros (+0.60σ) are time-symmetric, while raw Collatz τ(n) is asymmetric (+5.07σ S_inc, +7.37σ τ_rev) and flips sign under 3n−1 (−18.89σ, −13.13σ) via exact parity-coalescence mirroring (61%/35% vs 37%/62%); "
    "(T45×T36) disk-interior sunspot emergence (|CMD|<60°) is time-symmetric (|z|≤1.10 at 3°–30°; raw +9.5σ was east-limb rotation); "
    "(T45×T15) local M≥5.0 earthquake S_inc(M)=−0.0183 (−5.40σ at 0.25°, persists at M≥5.5 −3.59σ, erased by superposition; H45.4 SURVIVOR), while one-sided declustering injects +8.19σ; "
    "(T39) CNEOS .9-km deficit (5/424, persists in vel=True 4/154) falsifies 12 unit conversions | T45, T25, T04, T10, T35.a, T36, T15, T38, T39 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E162 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T10): time-reversal asymmetry across geophysical, point-process & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility | active (**H46.4 SOLVED E162; H45.4 SURVIVOR awaiting full follow-up**) | 2026-12-20 (E160–E162) | "
            "**Cycle 124 (E162, notes/cycle124/fu1_h46_4.py, ls1_arith_timerev.py, ls23_tests.py, ls2b_eq_full.py):** H46.4 SOLVED as HadCET Tmin observation-time / reset-boundary artifact (Stockholm 1756–2026 stationary Δ=−0.0014, z=−0.55; HadCET Tmin flips −0.0156 → +0.0062, +6.73σ; reversible AR(1)+diurnal sim proves reset-hour asymmetry breaks T-symmetry). Raw primes (+1.68σ) & zeta zeros (+0.60σ) symmetric; raw Collatz 3n+1 (+7.37σ) flips under 3n−1 (−13.13σ). Disk-interior sunspot groups symmetric (|z|≤1.10). **H45.4 SURVIVOR:** local M≥5.0 earthquake S_inc(M)=−0.0183 (−5.40σ at 0.25°, persists at M≥5.5 −3.59σ), erased by superposition; one-sided declustering injects +8.19σ. Next (full follow-up of H45.4): separate STAI vs. genuine magnitude decay via ETAS+STAI simulation and symmetric declustering. |\n"
        )
    elif l.startswith("| T39 |"):
        parts = l.rstrip("\n").split("|")
        parts[3] = " active (H39.9 full follow-up done E161; H39.10 unit-conversion falsified E162) "
        parts[4] = " 2026-12-20 (E140–E144, E146, E160–E162) "
        parts[5] = (
            " **Cycle 124 (E162, notes/cycle124/ls23_tests.py):** H39.10 falsified: all 12 standard unit conversions fail to produce CNEOS's selective .9-km deficit (5/424), which persists in vel=True records (4/154, p=1.2e-4), pointing to asymmetric .9→.0 rounding. "
            + parts[5].lstrip()
        )
        new_lines.append("|".join(parts) + "\n")
    else:
        new_lines.append(l)

j = "".join(new_lines)
with open("/workspace/axiom-zero/notes/cycle124/entry.md") as f:
    e162_text = f.read().strip()
if "## E162 —" not in j:
    j = j.rstrip() + "\n\n" + e162_text + "\n"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write(j)
print("Updated journal.md successfully.")

with open("/workspace/axiom-zero/notes/knowledge-index.md", "r") as f:
    ki = f.read()
targets = ["E160", "E161", "E046", "E061", "E043", "E058", "E135", "E126", "E100", "E144"]
ki_lines = ki.splitlines(keepends=True)
cur_entry = None
for i, line in enumerate(ki_lines):
    m = re.match(r"^### (E\d+)\s*\|", line)
    if m:
        cur_entry = m.group(1)
    elif cur_entry in targets and line.startswith("- **Related:**") and "E162" not in line:
        ki_lines[i] = line.rstrip("\n") + ", E162 (added E162)\n"
ki = "".join(ki_lines)
ki_rec = """### E162 | 2026-12-20 | T45, T25, T04, T10, T35.a, T36, T15, T38, T39
- **Subject:** Full follow-up of H46.4 (HadCET ~1920 S_inc jump vs 270-yr Stockholm series & HadCET Tmax/Tmin decomposition); time-reversal asymmetry in primes, Riemann zeros & Collatz 3n±1 (H45.2); sunspot-group emergence & earthquake multivariate irreversibility (H45.3/H45.4); CNEOS .9-km deficit unit-conversion test (H39.10)
- **Key findings (final):** (1) T45/H46.4 SOLVED: 270-yr Stockholm daily temperature (1756–2026, N=98,969) is completely stationary across 1920 (S_inc +0.00855 → +0.00718, Δ=−0.00137, z=−0.55; τ_rev −0.0466 → −0.0510, z=−0.29), refuting a European synoptic shift; HadCET's jump is localized to Tmin flipping from −0.0156 (−5.65σ, 1878–1919) to +0.0062 (+3.66σ, 1920–2026; Δ=+0.0218, +6.73σ), accompanied by a Tmax–Tmin lag cross-correlation shift (+0.171 → +0.290) and post-1940 DJF/JJA contrast; reversible AR(1)+diurnal simulation proves asymmetric thermometer reset hours break T-symmetry (S=−0.050 before min vs +0.046 after min). (2) T45×T04×T10 H45.2 CONFIRMED: raw prime gaps (p≤10^7, +1.68σ) & Odlyzko zeta zeros (N=10^5, +0.60σ) are time-symmetric, while raw Collatz 3n+1 τ(n) (N=9e5) has S_inc=+0.00132 (+5.07σ), τ_rev=+0.193 (+7.37σ) and flips sign under 3n−1 (S_inc=−0.00493 −18.89σ, τ_rev=−0.291 −13.13σ) via parity-coalescence mirroring (even→odd ties 61%/35% vs 37%/62%); continuous detrending of tied discrete series injects −f_0/2 bias. (3) T45×T36 H45.3a FALSIFIED: disk-interior sunspot emergence (|CMD|<60°, N=23,887) is time-symmetric (|z|≤1.10 at 3°–30°; raw +9.5σ at 60° is east-limb rotation). (4) T45×T15 H45.3b→H45.4 SURVIVOR: raw M≥5.0 earthquake S_inc(M)=−0.0183 (−5.40σ at 0.25°, persists at M≥5.5 −3.59σ) is monotonically erased by superposition (τ_rev(M) & local A_dist null), while one-sided larger-preceding declustering injects +8.19σ at 5°. (5) T39 H39.10 FALSIFIED: all 12 standard unit conversions fail to match CNEOS's .9-km deficit (5/424; persists in vel=True 4/154, p=1.2e-4).
- **Structures:** RESET-BOUNDARY TIME-REVERSAL SYMMETRY BREAKING (T25×T45); PARITY-COALESCENCE MIRRORING IN 3n±1 (T04×T45); DISCRETE-TIE DETRENDING & ONE-SIDED DECLUSTERING IRREVERSIBILITY BIASES (T45×T10×T15); EAST-LIMB ROTATION VISIBILITY ARTIFACT (T36×T45)
- **Methods / data on box:** notes/cycle124/: prereg.md, hadcet_mean.txt, hadcet_max.txt, hadcet_min.txt, stockholm_daily.csv, fu1_h46_4.py, ls1_arith_timerev.py, ls23_tests.py, ls2b_eq_full.py, entry.md, update_archive.py
- **Open / unexplained:** H45.4 STAI vs. physical magnitude decay in local earthquake S_inc(M); individual UK station 21:00→09:00 switch dates in Parker & Horton (2005); why HadCET Tmin τ_rev stayed +0.059 in 1878–1919 while S_inc was −0.0156.
- **Related:** E160, E161, E046, E061, E043, E058, E135, E126, E100, E144
"""
if "### E162 |" not in ki:
    ki = ki.rstrip() + "\n" + ki_rec
with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
    f.write(ki)
print("Updated knowledge-index.md successfully.")
