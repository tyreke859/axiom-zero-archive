from pathlib import Path

root = Path("/workspace/axiom-zero")
j_path = root / "journal.md"
k_path = root / "notes/knowledge-index.md"
e_text = (root / "notes/cycle134/entry.md").read_text()

j = j_path.read_text()
idx_row = (
    "| E172 | 2026-12-26 | Cycle 134: Four cross-domain follow-ups & long shots — "
    "(F1 / H45.13d) NOAA PSL OMI (1980–2025) shows IBTrACS SH Peak (Dec–Mar) 34-kt arrow is 8× concentrated in MJO-Active days (OMI>=1.0: USA χ²=22.54 vs 0.17 Quiet, p=0.004–0.009 under 1000-rep year-shuffle; replicated in independent WMO>=34kt: 17.82 vs 0.90), while L-RES thinning falsifies NH-Peak over-sampling (all seasons sit on left sparse branch), NH Peak inverts on OMI (10.60 Quiet vs 1.03 Active), and WMO_PRES<=1004mb is completely reversible even in SH Peak MJO-Active (0.50); "
    "(LS-1 / H45.19) Quantitative Gutenberg–Richter scaling under L-RES confirmed on 26-yr ComCat L=1°: p*(M) shifts 25× upward (0.02→0.10→0.50→1.00 for M>=4.5→6.0) keeping p*(M)*N(M) invariant (3,492–4,520); synthetic c* refined to 6–10 for isolated exp/Omori bursts; blind thinning finds clean nulls in Sunspot births (χ²<=0.16) & Wuthering Heights; "
    "(LS-2 / H45.20) 2D (Δr_marg, Δr_ord) phase plane across 7 domains separates GUE rigidity (Riemann zeros +0.249,-0.035), renewal (Gamma3/L), and bursty envelopes (ComCat/Sunspots/IBTrACS), exposing exact 1D r_obs cancellation in IBTrACS (-0.0127/+0.0132) & Sunspots (-0.0510/+0.0426), while mod-210 Cramér control proves 85.7% of Primes' Q4 Δr_ord (-0.0197) is small-prime congruence, not GUE rigidity; "
    "(LS-3 / H45.21) Falsifies prokaryotic Glycine TM-zipper hypothesis: soluble globular proteins equal or exceed TM proteins in Δr_ord across E. coli (+0.0095/+0.0118 vs +0.0070), B. subtilis (+0.0105 vs +0.0093), and M. jannaschii (+0.0087 vs +0.0124) "
    "| T45, T35, T38, T36, T24, T04, T08, T13 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E172 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T05 × T10 × T13 × T08 × T24 × T38 × T39 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility "
            "| active (**L-RES / L-SUPER**, **H45.14b**, **H45.15c**, **H45.17**, **H45.19**, **H45.20**, **H45.21** completed; **H45.13d** SH-Peak MJO wind lock vs pressure-genesis null & NH-Peak inversion open survivor; H45.11b PE>EP open) | 2026-12-26 (E160–E172) | "
            "**Cycle 134 (E172, notes/cycle134/):** (1) **H45.13d survivor:** NOAA PSL OMI (1980–2025) concentrates SH Peak (Dec–Mar) 34-kt arrow 8× into MJO-Active (OMI>=1.0: USA χ²=22.54 vs 0.17 Quiet, 1000-rep year-shuffle p=0.004–0.009; replicated in WMO>=34kt: 17.82 vs 0.90), while L-RES thinning collapses NH Peak/SH Peak/Global monotonically (left sparse branch), NH Peak inverts on OMI (10.60 Quiet vs 1.03 Active), and WMO_PRES<=1004mb is reversible even in SH Peak MJO-Active (0.50) → next: test pressure-drop anomaly ΔP / 24h deepening rate dP/dt & Kelvin-wave OLR filter. (2) **H45.19 established:** ComCat L=1° p*(M) scales 25× upward (0.02→0.10→0.50→1.00 across M>=4.5→6.0) with p*(M)*N(M) invariant (~3.5k–4.5k); synthetic c*≈6–10 for isolated exp/Omori bursts; blind thinning nulls in Sunspots & Wuthering Heights. (3) **H45.20 established:** 2D (Δr_marg, Δr_ord) phase plane separates GUE, renewal, and bursty domains & exposes 1D r_obs cancellation in IBTrACS & Sunspots; mod-210 Cramér explains 85.7% of Primes' Q4 Δr_ord. (4) **H45.21 falsified:** Prokaryotic Glycine local Δr_ord is stronger/equal in soluble vs TM proteins across 3 species. |\n"
        )
    else:
        new_lines.append(l)
j = "".join(new_lines)

if "## E172 —" not in j:
    if not j.endswith("\n"):
        j += "\n"
    j += "\n" + e_text.strip() + "\n"
j_path.write_text(j)
print("journal.md updated. Total lines:", len(j.splitlines()))

k = k_path.read_text()
k_entry = """
### E172 (2026-12-26) — Cycle 134: Austral-Summer MJO Concentration of IBTrACS 34-kt Arrow & Pressure Null (H45.13d), Gutenberg–Richter p*(M) Scaling Under L-RES (H45.19), 2D (Δr_marg, Δr_ord) Phase Plane & Mod-210 Prime Control (H45.20), and TM-Zipper Falsification (H45.21)
- **Threads:** T45 (**H45.13d**, **H45.19**, **H45.20**, **H45.21**), T35, T38, T36, T24, T04, T08, T13
- **Core findings:**
  - **F1 (H45.13d survivor, T35×T45):** Joining IBTrACS (1980–2025) to NOAA PSL OMI (1979–2026) & ROMI (1991–2026) shows SH Peak (Dec–Mar) 34-kt arrow concentrates 8× into MJO-Active (OMI>=1.0: USA χ²=22.54, A_3=0.1827, S_inc=+0.0709 vs Quiet 0.17, 0.0225, -0.0232; 1,000-rep year-shuffle p=0.004–0.009) and replicates independently in WMO>=34kt (17.82 vs 0.90). L-RES thinning collapses NH Peak, SH Peak, and Global monotonically (all on sparse left branch). Paradoxes: NH Peak inverts on OMI (10.60 Quiet vs 1.03 Active), and WMO_PRES<=1004mb is completely reversible even in SH Peak MJO-Active (0.50).
  - **LS-1 (H45.19 established, T45×T38×T36×T13):** ComCat 26-yr L=1° optimal thinning peak p*(M) scales 25× upward across M>=4.5→5.0→5.5→6.0 (p*=0.02→0.10→0.50→1.00), keeping p*(M)*N(M) nearly invariant (3,492–4,520) as predicted by Gutenberg–Richter + L-RES. Synthetic isolated exp/Omori bursts refine c* to 6–10. Blind thinning finds clean nulls in Sunspot group births (χ²_mc<=0.16) and Wuthering Heights content words.
  - **LS-2 (H45.20 established, T45×T24×T04×T08×T38×T36×T13):** 2D (Δr_marg, Δr_ord) phase plane separates GUE spectral rigidity (Riemann zeros +0.249, -0.035), renewal repulsion (Gamma3/L: +, 0), and bursty envelopes (ComCat -0.149/+0.090, Sunspots -0.051/+0.043, IBTrACS -0.013/+0.013), exposing near-exact 1D r_obs cancellation in IBTrACS & Sunspots. Mod-210 Cramér control proves 85.7% of Primes' Q4 Δr_ord (-0.0197) is small-prime congruence exclusion, not GUE rigidity.
  - **LS-3 (H45.21 falsified, T08×T45):** Prokaryotic Glycine local <25-aa Δr_ord is NOT driven primarily by TM GxxxG zippers: soluble proteins (KD19<1.6) equal or exceed TM proteins across E. coli (+0.0095 vs +0.0070; StrictSol +0.0118, (4,4) O/E 1.62), B. subtilis (+0.0105 vs +0.0093), and M. jannaschii (+0.0087 vs +0.0124).
- **Structures:** GUTENBERG–RICHTER p*(M)*N(M) INVARIANCE UNDER L-RES (H45.19); 2D (Δr_marg, Δr_ord) POINT-PROCESS PHASE PLANE & 1D CANCELLATION (H45.20); AUSTRAL-SUMMER MJO WIND LOCK VS PRESSURE NULL (H45.13d)
- **Methods / data on box:** notes/cycle134/: prereg.md, omi_7921.txt, omi_9126.txt, romi.txt, f1_h45_13c_ibtracs_mjo.py, ls1_h45_19_lres_scaling.py, ls2_h45_20_phase_plane.py, ls3_h45_21_glycine_tm.py, verify_cycle134.py, entry.md, update_archive.py
- **Open / unexplained:** Pressure-drop anomaly (ΔP / dP/dt) test of H45.13d; why NH Peak inverts on OMI (10.60 Quiet vs 1.03 Active); specific soluble-protein motif driving E. coli StrictSol Glycine (4,4) O/E=1.62.
- **Related:** E171, E170, E169, E161, E139, E137, E133
"""

k_lines = k.splitlines(keepends=True)
cur_entry = None
out_k = []
targets = {"E171", "E170", "E169", "E161"}
for l in k_lines:
    if l.startswith("### E"):
        cur_entry = l.split()[1]
    if cur_entry in targets and l.startswith("- **Related:**") and "E172" not in l:
        l = l.rstrip("\n") + ", E172\n"
    out_k.append(l)
k = "".join(out_k)

if "### E172 " not in k:
    if not k.endswith("\n"):
        k += "\n"
    k += k_entry.lstrip("\n")
k_path.write_text(k)
print("knowledge-index.md updated. Total lines:", len(k.splitlines()))
