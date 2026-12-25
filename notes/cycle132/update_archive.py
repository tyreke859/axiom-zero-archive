from pathlib import Path

root = Path("/workspace/axiom-zero")
j_path = root / "journal.md"
k_path = root / "notes/knowledge-index.md"
e_text = (root / "notes/cycle132/entry.md").read_text()

j = j_path.read_text()
idx_row = (
    "| E170 | 2026-12-25 | Cycle 132: Four cross-domain follow-ups & long shots — "
    "(F1 / H45.13b) IBTrACS 3-gap arrow (χ²_mc=17.74) survives σ=7..60d KDE nulls (p<=0.006) YET vanishes on first_fix of exact same 3,920 storms (0.86), vanishes in every single NH basin (0.40–2.00), and collapses under year-shuffled cross-basin superposition (18.35→2.65), revealing same-year cross-basin 34-kt coupling (anti-L-SUPER); "
    "(F2 / H45.14b) 3-domain proteome spacing decomposes into PP g=1 exclusion (Proline +3.46→+0.92), I/L α-helix g=3,4 periodicity, G/D broad repulsion (+5.52/+2.58 on g>=2; E halophile-reversed +5.1 in H. volcanii vs -7.8 in human), and K/R/H/C <25-aa micro-clustering surviving repeat-masking & block-shuffling (C g=3 CXXC O/E=3.79); "
    "(LS-1 / H45.15) Prose content words are time-reversible (pooled χ²_3=5.74), protein N-to-C arrows are N/C-terminal boundary effects, while Bach 370 Tonic/Dominant carry a massive interior (15–85%) burst-relaxation arrow (χ²_3=49.9/39.8, 6× stronger in A_3 than Josquin) vs reversible Leading Tone (+15.6σ, χ²_3=3.29); "
    "(LS-2 / H45.16) Primes mod q obey inverse L-SUPER in O/E(g=1) & Δr across φ(q)=2→4→8 (with φ=2 sign flip and q=10 mod-5 singular-series split, not generic QR/QNR; time-reversible), and 26-yr ComCat (N=181,683) obeys spatial L-SUPER with α_A3 = 2.0× α_|Δr| (χ²_3: 592.8→1.40) "
    "| T45, T35, T08, T10, T13, T38 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E170 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T05 × T10 × T13 × T08 × T24 × T38 × T39 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility "
            "| active (**L-SUPER** & **H45.14b** established; **H45.13b** cross-basin 34-kt puzzle & **H45.15b** Bach interior tonal-cadence survivor open; H45.11b PE>EP open) | 2026-12-25 (E160–E170) | "
            "**Cycle 132 (E170, notes/cycle132/):** (1) **H45.13b:** IBTrACS USA>=34kt arrow (17.74) survives σ=7..60d KDE null (p<=0.006) but vanishes on first_fix (0.86), single NH basins (0.40–2.00), and year-shuffled cross-basin (2.65) → test NHC-only (NA+EP) vs JTWC-only (WP+SI+SP) & objective satellite wind thresholds to separate fast MJO coupling from agency correlation. (2) **H45.14b established:** P repulsion is 73% g=1 PP exclusion; I/L is α-helix g=3,4; G/D repel broadly; K/R/H/C form <25-aa micro-clusters surviving repeat-masking & block-shuffling. (3) **H45.15b survivor:** Prose content words reversible (5.74), protein arrows terminal-boundary driven, Bach 370 Tonic/Dom interior (15–85%) arrow χ²_3=49.9/39.8 (6× Josquin A_3) vs reversible Leading Tone (+15.6σ). (4) **H45.16:** Primes mod q inverse L-SUPER across φ(q)=2→4→8 (q=10 mod-5 split, reversible); ComCat 26-yr (N=181,683) spatial L-SUPER α_A3=2.0×α_|Δr| (592.8→1.40). |\n"
        )
    else:
        new_lines.append(l)
j = "".join(new_lines)

if "## E170 —" not in j:
    if not j.endswith("\n"):
        j += "\n"
    j += "\n" + e_text.strip() + "\n"
j_path.write_text(j)
print("journal.md updated. Total lines:", len(j.splitlines()))

k = k_path.read_text()
k_entry = """
### E170 (2026-12-25) — Cycle 132: IBTrACS Cross-Basin 34-kt Coupling (H45.13b), 3-Domain Proteome Micro-Clustering vs α-Helix Periodicity (H45.14b), Bach Interior Tonal Cadence Arrow vs Reversible Prose (H45.15b), and Inverse L-SUPER in Primes mod q & 26-Yr ComCat Spatial Scaling (H45.16)
- **Threads:** T45 (L-SUPER, L-ARRIVAL, **H45.13b**, **H45.14b**, **H45.15b**, **H45.16**), T35, T08, T10, T13, T38
- **Core findings:**
  - **F1 (H45.13b transformed, T35×T45):** IBTrACS USA>=34kt 3-gap arrow (χ²_mc=17.74, pure burst-relaxation 012/120/201) survives σ=7..60d Gaussian KDE nulls (p<=0.006), YET vanishes completely on `first_fix` of the exact same 3,920 storms (0.86), drops 3× under WMO>=34kt (5.95), is absent in every single NH basin (WP 1.07, NA 0.40, EP 2.00, NI 1.17 → NH superposed 9.72), and collapses under year-shuffled cross-basin superposition (18.35→2.65). Cross-basin triplets carry χ²_3=16.61 → anti-L-SUPER from same-year cross-basin 34-kt coupling (fast <7d MJO/synoptic vs USA/JTWC operational assignment).
  - **F2 (H45.14b established, T08×T45):** Across 7 proteomes (3 domains), Proline repulsion collapses 73% on g>=2 (+3.46→+0.92, O/E(g=1)=0.940 PP exclusion); G/I/L/D survive g>=2 & repeat-masking (I/L show α-helix g=2 depleted 0.85–0.87, g=3,4 enriched 1.08–1.12); K/R/H/C survive g>=2, repeat-masking, AND 25/30-aa local-block shuffling (short-range <25-aa micro-clusters; C g=3 CXXC O/E=3.79), while M is erased by 25-aa shuffling (-2.11→+0.08). Acidic E diverges from helix-breaker D (E clusters -7.8 in human, -6.0 in M. jannaschii, yet repels +5.1 in halophile H. volcanii).
  - **LS-1 (H45.15, T13×T08×T45):** Prose topic-clustered content words are time-reversible (9/10 null, pooled top-100 χ²_3=5.74); protein N-to-C 3-gap arrows are N/C-terminal boundary effects (M/L collapse 78–80% on N-trim 50; K/R vanish on both-trim 50); Bach 370 Tonic (χ²_3=81.29, interior 15–85% 49.92) & Dominant (49.63, interior 39.83) carry a massive phrase-cadential burst-relaxation arrow (6× stronger in A_3 than modal Josquin), while Leading Tone repels (+15.6σ) and is reversible (3.29) → **H45.15b SURVIVOR**.
  - **LS-2 (H45.16, T10×T38×T45):** Primes mod q (1.85M primes) obey inverse L-SUPER monotonically in O/E(g=1) (0.87→0.68→0.32) & Δr (-0.005→+0.021→+0.048) across φ(q)=2→4→8; q=10 3,7 vs 1,9 split (+41%) is a mod-5 small-gap Hardy-Littlewood singular-series effect (absent at q=8,12), and single residue classes remain time-reversible (11 mod 12 outlier 21.30 drops to 7.52, p=0.057 on disjoint [3e7,6e7]). ComCat M>=4.5 26-yr pooled catalog (N=181,683) obeys spatial L-SUPER with α_A3 = 0.313 = 2.0× α_|Δr| = 0.157 (χ²_3: 592.84 at 0.5° → 1.40 global).
- **Structures:** COUPLED CROSS-BASIN ANTI-L-SUPER (T35×T45); 3-DOMAIN PROTEOME MICRO-CLUSTERING VS α-HELIX PERIODICITY (T08×T45); TONAL CADENTIAL INTER-ARRIVAL ARROW H45.15b (T13×T45); PRIME INVERSE L-SUPER & COMCAT 26-YR SPATIAL L-SUPER (T10×T38×T45)
- **Methods / data on box:** notes/cycle132/: prereg.md, f1_h45_13_ibtracs.py, f2_h45_14_proteomes.py, ls1_h45_15_symbol_arrows.py, ls2_h45_16_inverse_lsuper.py, verify_checks.py, entry.md, update_archive.py
- **Open / unexplained:** H45.13b NHC-only (NA+EP) vs JTWC-only (WP+SI+SP) & satellite-wind test; Glycine broad repulsion mechanism (g>=2, masked, BLK25 all >+5σ); H45.15b harmonic-cadence vs melodic-motif decomposition in Bach/Josquin.
- **Related:** E169, E168, E167, E166, E163, E161
"""

k_lines = k.splitlines(keepends=True)
cur_entry = None
out_k = []
targets = {"E169", "E168", "E167", "E166", "E163", "E161"}
for l in k_lines:
    if l.startswith("### E"):
        cur_entry = l.split()[1]
    if cur_entry in targets and l.startswith("- **Related:**") and "E170" not in l:
        l = l.rstrip("\n") + ", E170\n"
    out_k.append(l)
k = "".join(out_k)

if "### E170 " not in k:
    if not k.endswith("\n"):
        k += "\n"
    k += k_entry.lstrip("\n")
k_path.write_text(k)
print("knowledge-index.md updated. Total lines:", len(k.splitlines()))
