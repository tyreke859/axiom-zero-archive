#!/usr/bin/env python3
import re

with open("/workspace/axiom-zero/journal.md", "r") as f:
    j = f.read()

idx_row = (
    "| E165 | 2026-12-21 | Cycle 127: H45.6 full follow-up across 6 organisms in all 3 domains — "
    "3–1 junction dinucleotide bias explains 93% of E. coli S_inc (z_31=+0.95) & 96% of human J10 (CpG O/E=0.357), yet genuine beyond-trinucleotide codon-pair irreversibility survives in Archaea (M. jannaschii z_S=-4.59, H. volcanii z_tau=-9.99) and prokaryotic Glu GAA→GAG (+31.5σ E. coli, +12.6σ M. jannaschii) avoids internal Shine-Dalgarno GAGG; "
    "LS-1 (Bach 370 chorales): pitch-height (upper voices -10σ, Bass 0σ) vs scale-degree (Bass S=-5.78σ, Soprano J10=+5.30σ) duality & octave-unfolding rank shift (p=2.2e-5); "
    "LS-2 (Kepler outer pairs P1>20d + mutual-SNR>=15): sub-Neptunes/SE flatten completely (med R2/R1=1.007, S=+0.13σ), outer +0.18 slope driven solely by outer gas giants (>4 Re); "
    "LS-3 (Gauss map): exact analytical S(x)=+0.03019 (+17.2σ) vs reversible digits a_n (z=-0.08), broken at +5.4σ/+11.1σ by eps=+0.05/+0.10 & trapped in period-2 involution for eps<0 | T45, T08, T13, T24, T43, T04, T44 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E165 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T10 × T13 × T08 × T24 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility | active (**H46.4 SOLVED E162; H45.4 SOLVED E163; H45.5 SOLVED E164; H45.6 RESOLVED/REFINED E165; H45.7 & H45.8 open**) | 2026-12-21 (E160–E165) | "
            "**Cycle 127 (E165, notes/cycle127/fu1_cross_kingdom.py, fu1_diag.py, ls1_bach.py, ls2_kepler_snr.py, ls3_gauss_map.py):** H45.6 full follow-up across 6 genomes (E. coli, B. subtilis, M. jannaschii, H. volcanii, S. cerevisiae, H. sapiens) resolves current into (1) dominant 3–1 junction dinucleotides (93% E. coli S, 96% human J10) + (2) genuine beyond-trinucleotide codon-pair irreversibility (up to -10σ in Archaea) & prokaryotic Glu GAA→GAG (+31.5σ) Shine-Dalgarno GAGG avoidance. LS-1: Bach 370 chorales show orthogonal pitch-height vs scale-degree voice duality & octave-unfolding rank shift. LS-2: Kepler sub-Neptunes flatten completely beyond 20d + mutual-SNR (med R2/R1=1.007). LS-3: Gauss map x_n (+17.2σ) vs reversible a_n (-0.08σ) breaks at eps=+0.05/+0.10 & traps at eps<0. **Next:** mask 4-mer SD motifs in prokaryotes to isolate pure translational kinetics, or explore new cross-archive long shots. |\n"
        )
    else:
        new_lines.append(l)

j = "".join(new_lines)
with open("/workspace/axiom-zero/notes/cycle127/entry.md") as f:
    e165_text = f.read().strip()
if "## E165 —" not in j:
    j = j.rstrip() + "\n\n" + e165_text + "\n"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write(j)
print("Updated journal.md successfully.")

with open("/workspace/axiom-zero/notes/knowledge-index.md", "r") as f:
    ki = f.read()
targets = ["E164", "E163", "E162", "E156", "E157"]
ki_lines = ki.splitlines(keepends=True)
cur_entry = None
for i, line in enumerate(ki_lines):
    m = re.match(r"^### (E\d+)\s*\|", line)
    if m:
        cur_entry = m.group(1)
    elif cur_entry in targets and line.startswith("- **Related:**") and "E165" not in line:
        ki_lines[i] = line.rstrip("\n") + ", E165 (added E165)\n"
ki = "".join(ki_lines)
ki_rec = """### E165 | 2026-12-21 | T45, T08, T13, T24, T43, T04, T44
- **Subject:** H45.6 full follow-up across 6 genomes in all 3 domains of life (exact 3–1 dinucleotide & 2–3–1/3–1–2 trinucleotide nulls) + three new bold long shots: (LS-1) J.S. Bach 370 chorales voice-leading currents & octave-unfolding rank shift; (LS-2) Kepler outer-pair (P1>20d) & mutual-SNR-safe within-system size-ordering; (LS-3) Gauss continued-fraction map reversible coarse-graining & perturbation phase transition
- **Key findings (final):** (1) H45.6 RESOLVED/REFINED: Exact 3–1 dinucleotide-preserving synonymous shuffle explains 93.3% of E. coli S_inc (z_31=+0.95) and 95.9% of human J10 (CpG O/E=0.357, S_31=+0.00735 overshoots obs +0.00652), yet genuine beyond-3–1 and beyond-trinucleotide codon-pair irreversibility survives across all 3 domains (M. jannaschii z_S_tri=-4.59, z_J_tri=+4.30; H. volcanii z_S_tri=-5.82, z_tau_tri=-9.99; E. coli z_J_31=-4.94); prokaryotic Same-AA homodipeptides have S=+0.057 (E. coli, Glu GAA→GAG 1814 vs 349, z=+31.50, avoiding internal Shine-Dalgarno GAGG) and +0.020 (M. jannaschii, +12.55σ) vs human -0.0058. (2) LS-1 (Bach 370 chorales): orthogonal voice duality — upper voices carry pitch-height asymmetry (S_pitch -9.0σ to -10.5σ, Bass -0.25σ), while key-transposed scale-degree rank shows Bass monotonic descent (S=-5.78σ, Soprano 0σ) vs Soprano cyclic circulation (J10=+5.30σ, tau=-4.78σ; Alto tau=-9.54σ); octave-unfolding PC→MIDI shifts Soprano S (Wilcoxon p=2.2e-5) & flips Bass tau (-2.66σ→+4.05σ); Major vs Minor null (p>0.2). (3) LS-2 (Kepler): beyond P1>20d + mutual-SNR>=15, small planets (R<=4 Re, n=58) flatten completely (med R2/R1=1.007, S=+0.13σ, b=+0.058 n.s.), while outer +0.18 slope is driven solely by outer gas giants (>4 Re, 21 inner-small/outer-giant vs 12 reversed). (4) LS-3 (Gauss map): exact analytical S(x)=+0.03019 matches 80k-step numerics (+0.03044, +17.2σ, +0.14σ diff) while digits a_n are exactly reversible (z=-0.08, J10 z=+0.03); T_eps={(1+eps)/x} breaks digit reversibility at eps=+0.05 (+5.4σ)/+0.10 (+11.1σ) and traps orbits in a period-2 involution band (c,1) for eps<0.
- **Structures:** TWO-COMPONENT CODON-PAIR IRREVERSIBILITY (3–1 DINUCLEOTIDES + BEYOND-TRINUCLEOTIDE / SHINE-DALGARNO AVOIDANCE) (T08×T13×T45); ORTHOGONAL PITCH-HEIGHT VS SCALE-DEGREE VOICE DUALITY & OCTAVE-UNFOLDING RANK SHIFT (T13×T45); PHOTOEVAPORATION/GIANT-PLANET REGIME SPLIT IN EXOPLANET SIZE-ORDERING (T24×T43×T45); CODIMENSION-1 REVERSIBLE COARSE-GRAINING & INVOLUTION PHASE TRANSITION IN GAUSS MAP (T04×T44×T45)
- **Methods / data on box:** notes/cycle127/: prereg.md, fu1_cross_kingdom.py, fu1_diag.py, ls1_bach.py, ls2_kepler_snr.py, ls3_gauss_map.py, ls12_diag.py, entry.md, update_archive.py, data/{bsubtilis_cds.fna, scerevisiae_cds.fna, mjannaschii_cds.fna, hvolcanii_cds.fna, hsapiens_ccds.fna, bach370/}
- **Open / unexplained:** 4-mer Shine-Dalgarno masking test in E. coli / M. jannaschii / H. volcanii to isolate pure translational codon-pair kinetics; TESS/RV test of flat outer sub-Neptunes; Palestrina/non-Western test of Bach voice duality.
- **Related:** E164, E163, E162, E156, E157
"""
if "### E165 |" not in ki:
    ki = ki.rstrip() + "\n" + ki_rec
with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
    f.write(ki)
print("Updated knowledge-index.md successfully.")
