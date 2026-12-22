from pathlib import Path

root = Path("/workspace/axiom-zero")
j_path = root / "journal.md"
k_path = root / "notes/knowledge-index.md"
e_text = (root / "notes/cycle129/entry.md").read_text()

# 1. Update journal.md (Index row + Open threads T45 + append E167)
j = j_path.read_text()
idx_row = (
    "| E167 | 2026-12-21 | Cycle 129: Four cross-archive long shots — "
    "LS-1 (T10×T45): prime mod-8 is a near-exact zero-crossing modulus (χ²=2.8, df=6 vs 18,827× larger mod-12 and χ²=169k mod-16) where g=6 S(6)=2S(2) cancels g=10,18,42 to 0.15%, while mod-5/7/10/12 exceed conditional-coprime renewal by 1.17–1.51×; "
    "LS-2 (SURVIVOR H45.11, T08×T45): bulk protein interiors are reversible in hydropathy/charge yet carry a universal 3-domain Proline-dominated N→C dipeptide arrow surviving 3–1 DNA control (7/top 8 contain Pro: PE>EP −22.6σ/1.61×, PW>WP 1.72×, PG>GP −15.4σ, IP>PI +15.4σ, TP>PT +12.3σ); "
    "LS-3 (T31×T14): football crowd halftime comeback & team momentum cleanly falsified once B365 odds are controlled (crowd×trail p=0.87, lag-1 r=−0.0003); "
    "LS-4 (T28×8 domains): unfolding-free RMT gap-ratio (⟨r̃⟩, Δr̃) classifies 8 archive domains into 4 quadrants (Riemann −69.7σ, primes −56.4σ, ComCat +24.5σ, CNEOS Poisson +1.2σ, Kepler ≥4p super-GUE 0.670 with ZERO within-system Δr̃=+0.25σ) "
    "| T45, T10, T08, T31, T14, T28, T24, T29, T35, T38, T39, T13 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E167 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T05 × T10 × T13 × T08 × T24 × T38 × T39 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility "
            "| active (**H45.11 SURVIVOR opened E167 — needs full follow-up**; H45.9b refined E167; H45.7 & H45.8 RESOLVED E166; H45.6 CORRECTED E166; H45.10 open) | 2026-12-21 (E160–E167) | "
            "**Cycle 129 (E167, notes/cycle129/):** **SURVIVOR H45.11 (needs full follow-up):** bulk protein interiors across 7 proteomes (Bacteria, Archaea, Eukaryota) are reversible in hydropathy/charge yet carry a universal Proline-dominated N→C dipeptide arrow surviving 3–1 DNA control (7/top 8 contain Pro: PE>EP −22.6σ/1.61×, PW>WP 1.72×, PG>GP −15.4σ, IP>PI +15.4σ, TP>PT +12.3σ). **Next (priority follow-up):** test structural stereochemistry (PDB secondary structure vs IDRs) vs ribosomal translation stalling (expression/CAI stratification) for H45.11, and read CSBJ 2013 & PMC12856214. Also H45.9b: prime mod-8 is a near-exact zero-crossing (χ²=2.8 vs 18,827× larger mod-12); mod-5/7/10/12 exceed conditional-coprime renewal by 1.17–1.51×. |\n"
        )
    else:
        new_lines.append(l)
j = "".join(new_lines)

if "## E167 —" not in j:
    if not j.endswith("\n"):
        j += "\n"
    j += "\n" + e_text.strip() + "\n"
j_path.write_text(j)
print("journal.md updated successfully. Total lines:", len(j.splitlines()))

# 2. Update notes/knowledge-index.md (append E167 + add E167 to Related lines of E166, E165, E158, E118)
k = k_path.read_text()
k_entry = """
### E167 (2026-12-21) — Cycle 129: Prime mod-8 zero-crossing, Universal 3-Domain Proline Dipeptide Arrow (SURVIVOR H45.11), Football Crowd Momentum Null, and 8-Domain RMT Gap-Ratio Spectrum
- **Threads:** T45 (H45.11 SURVIVOR; H45.9b), T10, T08, T31, T14, T28, T24, T29, T35, T38, T39, T13
- **Core findings:**
  - **LS-1 (H45.9b):** Across 5.22M primes (p≤9e7), q=8 is a near-exact zero-crossing modulus (χ²=2.8 df=6, KL_EP=1.07e-6 vs 18,827× larger q=12 and χ²=169k q=16) where g=6 S(6)=2S(2) cancels g=10,18,42 to 0.15%; conditional-coprime renewal reproduces edge currents to r=0.9994–0.99997 yet observed KL_EP is 1.17–1.51× larger.
  - **LS-2 (H45.11 SURVIVOR — NEEDS FULL FOLLOW-UP):** Across 7 proteomes (Bacteria, Archaea, Eukaryota), bulk interiors (res[50:-50]) are reversible in hydropathy/charge yet carry 10 universal beyond-3-1-DNA asymmetric dipeptides (same sign 7/7, |z|≥3 in ≥6/7), 7 of top 8 containing Proline (PE>EP −22.6σ/1.61×, PW>WP 1.72×, PG>GP −15.4σ, IP>PI +15.4σ, TP>PT +12.3σ, HP>PH, CP>PC).
  - **LS-3 (H31.x FALSIFIED):** 35,006 European football matches: raw crowd halftime-comeback advantage vanishes when controlling for B365 odds (crowd×trail β=+0.0074 p=0.87, crowd main p=0.84); lag-1 residual GD autocorrelation is exact zero in crowd games (r=−0.0003, n=59,007).
  - **LS-4 (H28.w):** Unfolding-free RMT gap-ratio (⟨r̃⟩, Δr̃) classifies 8 archive domains into 4 quadrants: stationary repulsive (Riemann 0.611/Δ=−69.7σ, primes 0.452/Δ=−56.4σ), stationary Poisson (CNEOS 0.381/+1.2σ, rank-normalized Urban Areas 0.408/+1.8σ), locally Poisson non-stationary (ComCat 0.378/+24.5σ, TCs 0.411/+3.4σ), and super-Poisson heterogeneous (Gutenberg 'the' 0.465/+45.4σ, Kepler ≥4p 0.670 across=+6.0σ / within=+0.25σ ZERO).
- **Structures:** PRIME MOD-8 ACCIDENTAL ZERO-CROSSING & NON-RENEWAL EXCESS (T10×T45); UNIVERSAL 3-DOMAIN PROLINE DIPEPTIDE ARROW OF TIME (T08×T45, SURVIVOR H45.11); BETTING-ODDS PRICING OF CROWD HOME ADVANTAGE (T31×T14); UNFOLDING-FREE RMT GAP-RATIO 4-QUADRANT TAXONOMY (T28×8 DOMAINS)
- **Methods / data on box:** notes/cycle129/: prereg.md, ls1_primes_modq.py, ls2_proteomes.py, ls3_football.py, ls4_rmt_gap_ratio.py, verify_ls1_ls2_ls4.py, entry.md, update_archive.py
- **Open / unexplained:** H45.11 mechanism (3D structural stereochemistry vs ribosomal EF-P/eIF5A stalling; read CSBJ 2013 & PMC12856214); exact p* where prime mod-8 turns definitively negative at p~10^12–10^15.
- **Related:** E166, E165, E158, E118, E110
"""

# Add E167 to Related lines of E166, E165, E158
k_lines = k.splitlines(keepends=True)
cur_entry = None
out_k = []
targets = {"E166", "E165", "E158"}
for l in k_lines:
    if l.startswith("### E"):
        cur_entry = l.split()[1]
    if cur_entry in targets and l.startswith("- **Related:**") and "E167" not in l:
        l = l.rstrip("\n") + ", E167\n"
    out_k.append(l)
k = "".join(out_k)

if "### E167 " not in k:
    if not k.endswith("\n"):
        k += "\n"
    k += k_entry.lstrip("\n")
k_path.write_text(k)
print("knowledge-index.md updated successfully. Total lines:", len(k.splitlines()))
