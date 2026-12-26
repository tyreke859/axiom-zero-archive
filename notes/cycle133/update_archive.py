from pathlib import Path

root = Path("/workspace/axiom-zero")
j_path = root / "journal.md"
k_path = root / "notes/knowledge-index.md"
e_text = (root / "notes/cycle133/entry.md").read_text()

j = j_path.read_text()
idx_row = (
    "| E171 | 2026-12-25 | Cycle 133: Four cross-domain follow-ups & long shots — "
    "(F1 / H45.13c) IBTrACS cross-basin burst-relaxation arrow peaks sharply at cyclogenesis USA>=34kt (χ²_mc=18.24–19.18, 25/30kt ~9.4, vanishes at >=45–50kt: 0.60/0.38; WMO>=34kt 5.87 matches USA>=40kt 5.76 via 10-min/1-min wind), replicates in both 23-yr eras (11.06 & 8.89), lives strictly within-year (global-year shuffle 20.52) across basins (indep-basin-year 2.11, cross-basin z=+4.01, C(6,K) monotonic 2.49→17.70) at mean gap 3–7d (z=+4.77, erased by ±3d jitter: 2.21), strongest in SH Peak Dec–Mar (15.07); "
    "(F2 / H45.15c) Corrects E170: Bach 370 Tonic arrow (49.92) was 87% 4-voice chord-doubling (collapses to 6.57 on chord-collapsed Δt_step), while Dominant (32.32) & Major 3rd (21.30) carry a genuine 100% polyphonic (single voices Dom <=2.75), fermata-cadence arrow (non-bridged fermata split collapses Dom from 19.51±6.46 random-split to 0.96 excl-fermata), absent in modal Josquin (2.12) & Dufay (2.07); "
    "(LS-1 / H45.17) Solves Glycine +6σ paradox across 7 proteomes (3 domains): exact Δr_tot = Δr_marg + Δr_ord shows 89% of Glycine Δr (+0.01208) is consecutive-gap correlation Δr_ord (+0.01080, 7/7 species, 83–106% local <25-aa in prokaryotes with (k,k) O/E 1.15–1.42), NOT marginal repulsion (+0.00128), contrasting with pure marginal α-helix repellers I (121% marg) & L (100% marg); "
    "(LS-2 / H45.18 L-RES) Unifies L-SUPER and Anti-L-SUPER into a single unimodal rate-resolution curve A_3(μ_B): verified in synthetic conditionally-independent inhomogeneous Poisson (K=1→8→80: A_3 0.041→0.086→0.017), IBTrACS C(6,K) sparse branch (K=1→6), and real 26-yr ComCat M>=4.5 thinning at L=1° (p=1.0→0.02→0.005: A_3_mc 0.0509→0.0981→0.0166, S_inc +0.0304→+0.0570→-0.0072) "
    "| T45, T35, T13, T08, T38 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E171 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T05 × T10 × T13 × T08 × T24 × T38 × T39 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility "
            "| active (**L-RES / L-SUPER**, **H45.14b**, **H45.15c**, **H45.17** established; **H45.13c** IBTrACS 3–7d Kelvin-wave/MJO cyclogenesis coupling survivor & H45.11b PE>EP open) | 2026-12-25 (E160–E171) | "
            "**Cycle 133 (E171, notes/cycle133/):** (1) **H45.13c survivor:** IBTrACS cross-basin arrow peaks at USA>=34kt (18.24–19.18; 25/30kt ~9.4; vanishes >=45–50kt 0.60/0.38; WMO>=34kt 5.87 matches USA>=40kt 5.76), replicates 1980–2002 (11.06) & 2003–2025 (8.89), lives at 3–7d cross-basin scale (z=+4.77, erased by ±3d jitter 2.21 & indep-basin-year 2.11, preserved by global-year 20.52), C(6,K) monotonic 2.49→17.70 → test against RMM MJO / Kelvin-wave OLR index & objective reanalysis tracks, plus thin NH Peak (Aug–Oct) under L-RES. (2) **H45.15c established:** Bach Tonic arrow corrected to 87% 4-voice doubling (6.57 collapsed); Dominant (32.32) & Maj3 (21.30) carry genuine 100% polyphonic fermata-cadence arrow (non-bridged fermata split 19.51→0.96), absent in Josquin (2.12) & Dufay (2.07). (3) **H45.17 established:** Glycine +6σ Δr is 89% consecutive-gap correlation Δr_ord (+0.01080, 83–106% local <25-aa in prokaryotes), not marginal repulsion (I 121%, L 100%). (4) **H45.18 / L-RES established:** Unimodal A_3(μ_B) bell curve unifies L-SUPER & Anti-L-SUPER across synthetic Poisson, IBTrACS C(6,K), and ComCat 26-yr thinning (p=1.0→0.02→0.005: A_3 0.0509→0.0981→0.0166). |\n"
        )
    else:
        new_lines.append(l)
j = "".join(new_lines)

if "## E171 —" not in j:
    if not j.endswith("\n"):
        j += "\n"
    j += "\n" + e_text.strip() + "\n"
j_path.write_text(j)
print("journal.md updated. Total lines:", len(j.splitlines()))

k = k_path.read_text()
k_entry = """
### E171 (2026-12-25) — Cycle 133: IBTrACS 3–7d Cyclogenesis Resonance (H45.13c), Bach Polyphonic Fermata-Cadence Arrow & Tonic Correction (H45.15c), Glycine Local Δr_ord Solved (H45.17), and Universal Rate-Resolution Law L-RES (H45.18)
- **Threads:** T45 (**L-RES**, L-SUPER, **H45.13c**, **H45.15c**, **H45.17**, **H45.18**), T35, T13, T08, T38
- **Core findings:**
  - **F1 (H45.13c survivor, T35×T45):** IBTrACS cross-basin burst-relaxation arrow peaks sharply at cyclogenesis USA>=34kt (χ²_mc=18.24–19.18; 25/30kt ~9.4; 40kt 5.76; vanishes >=45–50kt 0.60/0.38; WMO>=34kt 5.87 matches USA>=40kt 5.76 via 10-min/1-min wind), replicates in 1980–2002 (11.06) & 2003–2025 (8.89), lives strictly within-year (global-year 20.52) across basins (indep-basin-year 2.11, cross-basin z=+4.01, C(6,K) monotonic 2.49→17.70) at mean gap 3–7d (z=+4.77, erased by ±3d jitter: 2.21), strongest in SH Peak Dec–Mar (15.07), with no east/west ordering (|z|<=0.74). Matches Schreck (2015) 3d-before-inhibited / 3d-after-enhanced Kelvin-wave genesis asymmetry (hypothesis to test against OLR/reanalysis).
  - **F2 (H45.15c established + E170 correction, T13×T45):** Collapsing Bach 370 to unique PC time-steps (no 4-voice interleaving, ties excluded) collapses Tonic from 49.92 → 6.57 (87% chord-doubling artifact), while Dominant (32.32) and Major 3rd (21.30) survive as a 100% polyphonic (single voices Dom <=2.75) fermata-cadence arrow: non-bridged intra-phrase fermata splitting collapses Dom from 19.51±6.46 (matched random splits) to 4.01 (incl) / 0.96 (excl, 95% erasure). Modal Josquin (463 works, Dom 2.12) & Dufay (36 works, Dom 2.07) are completely reversible.
  - **LS-1 (H45.17 established + E169/E170 correction, T08×T45):** Exact decomposition Δr_tot = Δr_marg + Δr_ord across 7 proteomes (3 domains) proves 89% of Glycine +6σ Δr (+0.01208) is consecutive-gap correlation Δr_ord (+0.01080, 7/7 species, ρ_1=+0.084), NOT marginal repulsion (+0.00128, negative in 2/7 species). In Bacteria/Archaea, 83–106% of Glycine Δr_ord is ultra-local (<25 aa, enriched consecutive equal gaps (k,k) O/E 1.15–1.42 for k=1–5), contrasting cleanly with pure marginal α-helix repellers I (121% marg) & L (100% marg).
  - **LS-2 (H45.18 / L-RES established, T45×T35×T38):** Unifies L-SUPER (dense erasure) and Anti-L-SUPER (sparse coupled emergence) into a single unimodal rate-resolution curve A_3(μ_B): confirmed in synthetic conditionally-independent inhomogeneous Poisson (K=1→8→80: A_3 0.041→0.086→0.017), IBTrACS C(6,K) sparse branch (K=1→6), and real 26-yr ComCat M>=4.5 thinning at L=1° (p=1.0→0.02→0.005: A_3_mc 0.0509→0.0981→0.0166, S_inc +0.0304→+0.0570→-0.0072 — peak 1.93× higher at p=0.02!).
- **Structures:** UNIVERSAL RATE-RESOLUTION LAW L-RES (T45×T35×T38); 3–7D CROSS-BASIN CYCLOGENESIS RESONANCE H45.13c (T35×T45); POLYPHONIC FERMATA-CADENCE ARROW H45.15c (T13×T45); MARGINAL REPULSION VS LOCAL CONSECUTIVE-GAP CORRELATION Δr_ord H45.17 (T08×T45)
- **Methods / data on box:** notes/cycle133/: prereg.md, f1_h45_13b_ibtracs.py, f2_h45_15b_music.py, ls1_h45_17_glycine.py, ls2_h45_18_envelope_antilsuper.py, verify_checks.py, verify_deep.py, entry.md, update_archive.py
- **Open / unexplained:** H45.13c test against RMM MJO / Kelvin-wave OLR index & objective reanalysis tracks + L-RES thinning of NH Peak (Aug–Oct); structural split of prokaryotic Glycine local Δr_ord (TM GxxxG vs Rossmann vs β-turn); p* optimal thinning as non-parametric burst-multiplicity estimator.
- **Related:** E170, E169, E168, E167, E161
"""

k_lines = k.splitlines(keepends=True)
cur_entry = None
out_k = []
targets = {"E170", "E169", "E168", "E167", "E161"}
for l in k_lines:
    if l.startswith("### E"):
        cur_entry = l.split()[1]
    if cur_entry in targets and l.startswith("- **Related:**") and "E171" not in l:
        l = l.rstrip("\n") + ", E171\n"
    out_k.append(l)
k = "".join(out_k)

if "### E171 " not in k:
    if not k.endswith("\n"):
        k += "\n"
    k += k_entry.lstrip("\n")
k_path.write_text(k)
print("knowledge-index.md updated. Total lines:", len(k.splitlines()))
