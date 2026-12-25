from pathlib import Path

root = Path("/workspace/axiom-zero")
j_path = root / "journal.md"
k_path = root / "notes/knowledge-index.md"
e_text = (root / "notes/cycle130/entry.md").read_text()

j = j_path.read_text()
idx_row = (
    "| E168 | 2026-12-24 | Cycle 130: Full follow-up of Survivor H45.11 (5 tests across 7 proteomes + Carugo 2013 & Lassak 2026 read in full) rules out GC-Simpson (28/28), polyproline PPX/XPP stalling (100.6–113.2% retained), CAI-graded translation selection (PP positive control drops 0.58–0.90× in 6/6 species while 5/7 PX/XP pairs weaken), globular-only 3D folding (5/7 pairs STRONGER in intrinsically disordered non-Proline flanks!), and simple α-helix N-capping (PE>EP stays +0.554 at C-cap) — narrowing to H45.11b (coil-active cis-Proline / local Ramachandran entropy vs uniform PTC kinetics); "
    "LS-2 (H45.12): irreversibility scale spectrum separates ultra-local prose (99.5% gone by l=3, sign-flip w=2, zero w≥4) & proteins (no l=3,4 helix resurgence) from multi-scale phrase-persistent Bach/Josquin polyphony (negative pitch S_inc out to w=32, −8.06σ / −4.15σ; Dufay lacks leapUp→stepDn gap-fill); "
    "LS-3 (H28.x): 3-gap ordinal motifs confirm exact time-reversal symmetry in 5.14M prime gaps (χ²=0.93) & 100k Riemann zeros (1.71), replicate E161 spatial-superposition Omori erasure (local 1° ComCat χ²=50.47, z_mono=+6.97 → global 1.37), and flag a TC 3-gap anomaly (χ²=19.46) "
    "| T45, T08, T10, T28, T38, T39, T35, T24, T13 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E168 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T05 × T10 × T13 × T08 × T24 × T38 × T39 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility "
            "| active (H45.11 FOLLOWED UP E168 → narrowed to **H45.11b**; **H45.12** opened E168; H45.9b refined E167; H45.7 & H45.8 RESOLVED E166) | 2026-12-24 (E160–E168) | "
            "**Cycle 130 (E168, notes/cycle130/):** Full 5-test follow-up of **H45.11** (+ Carugo 2013 & Lassak 2026 primary texts) ruled out GC-Simpson (28/28), PPX/XPP stalling (101–113% retained), CAI-graded selection (PP positive control passed 6/6), globular-only folding (5/7 pairs STRONGER in disordered non-Proline flanks!), and simple helix N-capping → narrowed to **H45.11b** (test 19-AA log2(PX/XP) vs Reimer 1998 unfolded X-Pro % cis / PDB cis-Proline propensity). Also **H45.12** (ultra-local prose/proteins vs multi-scale Bach/Josquin pitch arrow to w=32; Dufay lacks gap-fill) and 3-gap ordinal motifs (5.14M primes χ²=0.93; local 1° ComCat χ²=50.47 → global 1.37; TC χ²=19.46 anomaly). |\n"
        )
    else:
        new_lines.append(l)
j = "".join(new_lines)

if "## E168 —" not in j:
    if not j.endswith("\n"):
        j += "\n"
    j += "\n" + e_text.strip() + "\n"
j_path.write_text(j)
print("journal.md updated. Total lines:", len(j.splitlines()))

k = k_path.read_text()
k_entry = """
### E168 (2026-12-24) — Cycle 130: Full Follow-Up of H45.11 (Disordered-Flank Dominance & 5-Mechanism Falsification), Irreversibility Scale Spectra (Proteins/Music/Prose), and 3-Gap Ordinal Motif Symmetry
- **Threads:** T45 (H45.11→H45.11b; H45.12), T08, T10, T28, T38, T39, T35, T24, T13
- **Core findings:**
  - **H45.11 Full Follow-Up (T08×T45):** Read Carugo (2013, CSBJ; independently found top-5 non-Met pairs in 1,758 PDB structures, left unexplained) & Lassak et al. (2026, NAR). Five tests across 7 proteomes (3 domains) rule out: (1) GC-Simpson (28/28 quartiles; H. sapiens CCC codon flips 5/5 via 3–1 CpG/CpA); (2) polyproline PPX/XPP stalling (100.6–113.2% retained after excluding PP-adjacent sites); (3) CAI-graded translation selection (PP positive control drops 0.58–0.90× in high-CAI in 6/6 ribosomal-referenced species while 5/7 universal PX/XP pairs slightly weaken); (4) globular-only 3D folding (5/7 pairs are STRONGER in intrinsically disordered non-Proline flanks, e.g. PG/GP +0.549 vs +0.375, PC/CP −0.779 vs −0.404); (5) simple α-helix N-capping (PE>EP stays +0.554 at C-cap vs +0.673 at N-cap). Narrowed to H45.11b (coil-active X-Pro cis-isomerization / local Ramachandran entropy vs uniform PTC kinetics).
  - **LS-2 (H45.12):** Irreversibility scale spectrum separates ultra-local systems — Gutenberg word-length (99.5% of KL_EP gone by l=3; S_inc +28.0σ at w=1, sign-flip −10.0σ at w=2, exact zero w≥4) and 7 proteomes (no l=3,4 α-helix resurgence, l4/l2=0.56–0.83×) — from multi-scale phrase-persistent music: Bach 370 chorales (−16.7σ at w=2, −8.1σ at w=32) and Josquin 476 works (−41.4σ at w=2, −4.2σ at w=32), while Dufay lacks leapUp→stepDn gap-fill (z=−1.56 vs Josquin +29.10σ, Bach +10.13σ).
  - **LS-3 (H28.x):** Parameter-free 3-gap ordinal motif test (χ²_3, df=3) confirms exact time-reversal symmetry in 5.14M prime gaps [1M,90M] (χ²_3=0.93, p=0.82), 100k Riemann zeros (1.71), 106k Gutenberg 'the' gaps (1.75), CNEOS (4.01), and Kepler ≥4p (4.06); replicates E161 spatial-superposition Omori erasure (local 1° ComCat χ²_3=50.47, z_mono=+6.97 → global 1.37); flags TC genesis anomaly (χ²_3=19.46, p=2.2e-4).
- **Structures:** ELIMINATIVE NARROWING OF PROLINE DIPEPTIDE ARROW TO COIL-ACTIVE LOCAL MECHANISM (T08×T45); ULTRA-LOCAL VS MULTI-SCALE IRREVERSIBILITY SPECTRUM (T45×PROTEINS/PROSE/MUSIC); 3-GAP ORDINAL MOTIF SYMMETRY & SPATIAL-SUPERPOSITION ERASURE (T28×T10×T38)
- **Methods / data on box:** notes/cycle130/: prereg.md, followup_h45_11.py, ls2_scale_spectrum.py, ls3_signed_gap_motifs.py, entry.md, update_archive.py
- **Open / unexplained:** H45.11b test against Reimer et al. (1998) 19-AA X-Pro % cis table / PDB cis-Proline propensities; Dufay gap-fill absence; TC χ²_3=19.46 vs seasonal rate envelope.
- **Related:** E167, E166, E162, E161
"""

k_lines = k.splitlines(keepends=True)
cur_entry = None
out_k = []
targets = {"E167", "E166", "E162", "E161"}
for l in k_lines:
    if l.startswith("### E"):
        cur_entry = l.split()[1]
    if cur_entry in targets and l.startswith("- **Related:**") and "E168" not in l:
        l = l.rstrip("\n") + ", E168\n"
    out_k.append(l)
k = "".join(out_k)

if "### E168 " not in k:
    if not k.endswith("\n"):
        k += "\n"
    k += k_entry.lstrip("\n")
k_path.write_text(k)
print("knowledge-index.md updated. Total lines:", len(k.splitlines()))