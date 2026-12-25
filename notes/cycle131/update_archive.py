from pathlib import Path

root = Path("/workspace/axiom-zero")
j_path = root / "journal.md"
k_path = root / "notes/knowledge-index.md"
e_text = (root / "notes/cycle131/entry.md").read_text()

j = j_path.read_text()
idx_row = (
    "| E169 | 2026-12-25 | Cycle 131: Three cross-domain law tests — "
    "(LS-1 / H45.11b) Proline dipeptide arrow collapses 85.4% at spacer k=1 (I 99.6%, C 96.3%, H 96.1%; G flips sign to G·P/G··P), obeys pairwise tripeptide additivity (r=0.844, slope 1.014; KPY outlier = human GEKPY zinc fingers), cis-Pro rank test borderline (p=0.0556), and CP>PC is 3–10× stronger in Cys-rich proteins across all 3 domains including anaerobic M. jannaschii (−1.805 vs −0.183); "
    "(LS-2 / L-SUPER) Superposition-Erasure Scaling Law across 5 domains (α_r orders rigid GUE 2.94 > MMPP 2.17 > Hawkes 0.95 > ComCat earthquakes 0.12; random-tie Bach SATB collapses A_3 9×; 3-gap χ²_3 erases into noise at smaller K than |Δr|), plus IBTrACS <r>=0.4112 exposed as 100% 6h quantization while its 3-gap arrow SURVIVES de-quantization & DOY-Poisson null (H45.13 SURVIVOR: χ²_3=18.79, p=0.004, replicated in NH/SH & both 22-yr halves); "
    "(LS-3 / L-ARRIVAL) Rare-symbol inter-arrival Δr exposes prose syntax-vs-topic dichotomy (function +24.5..+46.5σ vs content 6/6 negative), prime mod-10 repulsion (+14.6..+22.8σ), and unexpected 3-domain protein spacing law (H45.14 SURVIVOR: K/R/H cluster 7/7; I/L/N repel 7/7; Proline repels 6/7, falsifying P-3b clustering prediction) "
    "| T45, T08, T10, T13, T28, T35, T38, T41 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E169 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T05 × T10 × T13 × T08 × T24 × T38 × T39 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility "
            "| active (**L-SUPER** & **L-ARRIVAL** cross-domain law candidates; **H45.13** & **H45.14 SURVIVORS** needing full follow-up; H45.11b narrowed E169; H45.12 opened E168) | 2026-12-25 (E160–E169) | "
            "**Cycle 131 (E169, notes/cycle131/):** (1) H45.11b narrowed: 85.4% collapse at k=1, pairwise tripeptide additivity r=0.844 slope 1.014, CP>PC 3–10× stronger in Cys-rich proteins across 3 domains; PE>EP (+0.604) remains open core. (2) **L-SUPER** supported across 4 domains (α_r: GUE 2.94 > MMPP 2.17 > Hawkes 0.95 > ComCat 0.12; Bach SATB random-tie 9× collapse). (3) **H45.13 SURVIVOR (needs full follow-up):** IBTrACS global def=usa 3-gap arrow (χ²_3=18.79 de-quantized, p=0.004 vs DOY Poisson, replicated in NH/SH & both 22-yr halves; test MJO 30–60d envelope & usa vs any gap). (4) **H45.14 SURVIVOR (needs full follow-up):** 3-domain protein inter-arrival spacing law (K/R/H cluster 7/7; I/L/N repel 7/7; P/G/D repel 6/7; test g>=2 PP-exclusion & repeat masking). |\n"
        )
    else:
        new_lines.append(l)
j = "".join(new_lines)

if "## E169 —" not in j:
    if not j.endswith("\n"):
        j += "\n"
    j += "\n" + e_text.strip() + "\n"
j_path.write_text(j)
print("journal.md updated. Total lines:", len(j.splitlines()))

k = k_path.read_text()
k_entry = """
### E169 (2026-12-25) — Cycle 131: Proline Pairwise Locality & Cys-Rich CP, Superposition-Erasure Scaling Law (L-SUPER), IBTrACS 3-Gap Survivor (H45.13), and 3-Domain Protein Inter-Arrival Law (H45.14)
- **Threads:** T45 (L-SUPER, L-ARRIVAL, H45.11b, **H45.13 SURVIVOR**, **H45.14 SURVIVOR**), T08, T10, T13, T28, T35, T38, T41
- **Core findings:**
  - **LS-1 (H45.11b narrowed, T08×T45):** Across 7 proteomes (3 domains), Proline dipeptide arrow collapses 85.4% at spacer k=1 (I 99.6%, C 96.3%, H 96.1%, W 90.8%; G flips sign from +0.487 to −0.153 at k=1, −0.211 at k=2) and obeys pairwise tripeptide additivity (171 XPY/YPX pairs: r=0.844, slope=1.014; KPY outlier = human GEKPY zinc fingers). Shen & Bax (2010) cis-Pro promoters vs disfavorers is borderline (Mann-Whitney p=0.0556). CP>PC is 3–10× stronger in Cys-rich (>=8 Cys) vs Cys-poor (<=2 Cys) proteins across all 3 domains including anaerobic M. jannaschii (−1.805 vs −0.183).
  - **LS-2 (L-SUPER & H45.13 SURVIVOR, T38×T41×T45×T13×T28×T35):** Superposition of K independent streams gives power-law static decay α_r ordering rigid GUE zeros (2.94) > cyclic-MMPP (2.17) > Hawkes (0.95) > ComCat earthquakes (0.12), while 3-gap χ²_3 erases into noise at strictly smaller K than |Δr| (Bach 370 SATB with random tie-breaking collapses A_3 9× from K=1 to K=4). IBTrACS <r>=0.4112 (+5.57σ) is 100% 6h timestamp quantization (de-quantized 0.3886), BUT its 3-gap ordinal arrow SURVIVES ±3h de-quantization (χ²_3=18.79), DOY-matched seasonal Poisson null (p=0.0040), hemisphere split (NH 12.07, SH 9.44, same 3-sign vector), and 22-yr split-half (10.14 & 10.31) → **H45.13 SURVIVOR (needs full follow-up)**.
  - **LS-3 (L-ARRIVAL & H45.14 SURVIVOR, T08×T10×T13×T45):** Rare-symbol inter-arrival Δr = <r>_obs − <r>_perm separates syntax-repelled symbols (prose function words +24.5..+46.5σ; primes mod 10 +14.6..+22.8σ with 3,7 50% stronger than 1,9) from topic-clustered symbols (prose content words 6/6 negative, −2.8..−6.3σ). Across 7 proteomes, P-3b Proline-clustering prediction FAILED: Proline repels in 6/7 species (mean z=+3.01), revealing **H45.14 SURVIVOR (needs full follow-up)**: basic residues K/R/H cluster in 7/7 species while I/L/N (7/7) and P/G/D (6/7) repel.
- **Structures:** PAIRWISE PROLINE LOCALITY & CYS-RICH METAL-BINDING CP (T08×T45); SUPERPOSITION-ERASURE SCALING LAW L-SUPER (T38×T41×T28×T13×T45); NON-SEASONAL TC 3-GAP BURST-RELAXATION ARROW H45.13 (T35×T45); RARE-SYMBOL INTER-ARRIVAL REPULSION-VS-CLUSTERING LAW L-ARRIVAL / H45.14 (T08×T10×T13×T45)
- **Methods / data on box:** notes/cycle131/: prereg.md, ls1_proline_mechanism.py, ls2_superposition_law.py, ls3_symbol_interarrival.py, diag_tc_bach.py, verify_checks.py, entry.md, update_archive.py
- **Open / unexplained:** H45.13 full follow-up (MJO 30–60d envelope null & usa 19.46 vs any 5.95 gap); H45.14 full follow-up (g>=2 PP-exclusion check & human collagen/zinc-finger repeat masking); PE>EP (+0.604) mechanism in H45.11b.
- **Related:** E168, E167, E166, E163, E161
"""

k_lines = k.splitlines(keepends=True)
cur_entry = None
out_k = []
targets = {"E168", "E167", "E166", "E163", "E161"}
for l in k_lines:
    if l.startswith("### E"):
        cur_entry = l.split()[1]
    if cur_entry in targets and l.startswith("- **Related:**") and "E169" not in l:
        l = l.rstrip("\n") + ", E169\n"
    out_k.append(l)
k = "".join(out_k)

if "### E169 " not in k:
    if not k.endswith("\n"):
        k += "\n"
    k += k_entry.lstrip("\n")
k_path.write_text(k)
print("knowledge-index.md updated. Total lines:", len(k.splitlines()))
