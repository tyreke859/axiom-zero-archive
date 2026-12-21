#!/usr/bin/env python3
import re

with open("/workspace/axiom-zero/journal.md", "r") as f:
    j = f.read()

idx_row = (
    "| E164 | 2026-12-20 | Cycle 126: Three bold cross-archive long shots — "
    "(T45×T13 / H45.5 SOLVED) Morphological Rank-Inversion Law: English is the ONLY negative Zipf-current language among 9 tested (fr +0.013, es +0.030 z=+44.4, sv +0.007, pl +0.006, ru +0.006, clean Latin prose +0.013, fi +0.010, Python +0.020); collapsing gendered articles flips es/fr/de currents, 4-splitting English 'the' flips English (−0.0093→+0.0062, J/N +0.0161→−0.0157); "
    "(T45×T08×T13 / H45.6 SURVIVOR) E. coli K-12 bulk 5'→3' codon-rank probability current survives within-gene synonymous shuffle (+13.3σ full, +11.0σ interior, J10=−2866 z_syn=−12.7σ), lag-1 concentrated, 4.4× stronger in top-20% optimal-codon genes, driven by G|G & A|G depletion vs G|C +22% enrichment; "
    "(T45×T24×T15×T43) Kepler raw radial gap asymmetry (ΔS=+0.141) disconfirmed as monotone R(P) step-width artifact; within-system detrending (b_within=+0.211) recovers symmetric mutual-Hill exclusion (ρ=+0.183 vs +0.142) | T45, T13, T08, T24, T15, T35, T43 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E164 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T10 × T13 × T08 × T24 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility | active (**H46.4 SOLVED E162; H45.4 SOLVED E163; H45.5 SOLVED E164; H45.6 SURVIVOR needs full follow-up**) | 2026-12-20 (E160–E164) | "
            "**Cycle 126 (E164, notes/cycle126/ls1_typology.py, ls1_counterfactual.py, ls2_ecoli_codons.py, ls2_diag.py, ls3_kepler_radial.py, ls3_diag.py, ls3_within.py):** H45.5 SOLVED by Morphological Rank-Inversion Law (English is sole negative outlier among 9 languages; collapsing es/fr/de articles flips currents, 4-splitting 'the' flips English). **H45.6 SURVIVOR (NEEDS FULL FOLLOW-UP):** E. coli K-12 interior 5'→3' codon-rank probability current survives synonymous shuffle (z_syn=+10.98, J10 z_syn=−12.73), lag-1 concentrated, 4.4× stronger in top-20% optimal-codon genes. Kepler LS-3 raw gap ΔS=+0.141 disconfirmed as monotone R(P) step-width artifact (b_within=+0.211 → symmetric mutual-Hill exclusion). **Next (follow up H45.6 survivor first):** test 3–1 junction-dinucleotide-preserving synonymous shuffle + cross-kingdom genomes (B. subtilis, S. cerevisiae, H. sapiens, archaeon). |\n"
        )
    else:
        new_lines.append(l)

j = "".join(new_lines)
with open("/workspace/axiom-zero/notes/cycle126/entry.md") as f:
    e164_text = f.read().strip()
if "## E164 —" not in j:
    j = j.rstrip() + "\n\n" + e164_text + "\n"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write(j)
print("Updated journal.md successfully.")

with open("/workspace/axiom-zero/notes/knowledge-index.md", "r") as f:
    ki = f.read()
targets = ["E163", "E162", "E065", "E020", "E098", "E126", "E154"]
ki_lines = ki.splitlines(keepends=True)
cur_entry = None
for i, line in enumerate(ki_lines):
    m = re.match(r"^### (E\d+)\s*\|", line)
    if m:
        cur_entry = m.group(1)
    elif cur_entry in targets and line.startswith("- **Related:**") and "E164" not in line:
        ki_lines[i] = line.rstrip("\n") + ", E164 (added E164)\n"
ki = "".join(ki_lines)
ki_rec = """### E164 | 2026-12-20 | T45, T13, T08, T24, T15, T35, T43
- **Subject:** Three cross-archive long shots — (LS-1 / H45.5) cross-linguistic Zipf log-rank probability current across 9 language groups + Python code + morphological counterfactuals; (LS-2 / H45.6 SURVIVOR) 5'→3' codon-usage & amino-acid rank probability current in 4,156 E. coli K-12 RefSeq genes; (LS-3) spatial mirror of ETAS fertility–lag coupling in Kepler multi-planet radial radii & orbital gaps
- **Key findings (final):** (1) H45.5 SOLVED (Morphological Rank-Inversion Law): English (40 novels, S=−0.0093, J/N=+0.0161) is the ONLY negative-current language among 9 tested; fr (+0.0132), es (+0.0305, Don Quijote z=+44.4, J/N=−0.0390), sv (+0.0071), pl (+0.0064), ru (+0.0056), clean Latin prose (+0.0126) & verse (+0.0083), fi (+0.0097), and Python code (+0.0200, z=+25.9, J/N=−0.0156) are all positive; collapsing inflected articles→<ART> flips J/N & τ in es/fr/de (de 6/6<0, J/N=+0.0146; fr J/N=+0.0113), while 4-splitting English 'the' flips English across all 4 metrics (S −0.0093→+0.0062, J/N +0.0161→−0.0157). (2) H45.6 SURVIVOR (needs full follow-up): E. coli K-12 internal CDS (4,156 genes) have S_inc=+0.00324 (+7.35σ; gene t=+10.55, p=1.1e-25) & conserved 3-tier current J10=−3215, surviving within-gene synonymous shuffle at z_syn=+13.34 (full) and +10.98 / J10 z_syn=−12.73 (interior, stripping 30 N-term + 10 C-term codons); lag-1 concentrated (L=2 drops to +2.07), driven by G|G (0.930) & A|G (0.929) depletion vs G|C (+22.3%) enrichment, and 4.4× stronger in top-20% optimal-codon genes (+0.00477 vs +0.00108); Frame +1 null (−1.60σ). (3) LS-3 DISCONFIRMED: Kepler overall S_inc(R)=+0.174 (+11.5σ); raw wide-vs-tight ΔS=+0.141 (p=1.9e-4) collapses after within-system detrending (b_within=+0.211 vs b_pooled=+0.230), exposing symmetric mutual-Hill exclusion (Spearman(log P2/P1, r_tilde_1)=+0.183 vs r_tilde_2=+0.142; borderline residual ΔS=−0.073 p=0.074 CONF+CAND, −0.103 p=0.045 CONFIRMED).
- **Structures:** MORPHOLOGICAL RANK-INVERSION IN 3-STATE SYNTACTIC CURRENTS (T13×T45); RIBOSOMAL 5'→3' SYNONYMOUS CODON-PAIR PROBABILITY CURRENT (T08×T13×T45); MONOTONE-TREND STEP-WIDTH ARTIFACT & SYMMETRIC MUTUAL-HILL EXCLUSION (T24×T15×T35×T43×T45)
- **Methods / data on box:** notes/cycle126/: prereg.md, ls1_typology.py, ls1_counterfactual.py, ls2_ecoli_codons.py, ls2_diag.py, ls3_kepler_radial.py, ls3_diag.py, ls3_within.py, entry.md, update_archive.py, data/ecoli_cds.fna, data/books/
- **Open / unexplained:** H45.6 full follow-up — 3–1 junction-dinucleotide-preserving synonymous shuffle & cross-kingdom test (B. subtilis, S. cerevisiae, H. sapiens, archaeon); residual +0.0128 in collapsed Spanish; borderline detrended Kepler negative residual.
- **Related:** E163, E162, E065, E020, E098, E126, E154
"""
if "### E164 |" not in ki:
    ki = ki.rstrip() + "\n" + ki_rec
with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
    f.write(ki)
print("Updated knowledge-index.md successfully.")
