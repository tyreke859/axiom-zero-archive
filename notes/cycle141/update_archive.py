import re

with open("/workspace/axiom-zero/notes/cycle141/entry.md") as f:
    entry = f.read().strip()

with open("/workspace/axiom-zero/journal.md") as f:
    j = f.read()

if "## E179 —" not in j:
    j = j.rstrip() + "\n\n" + entry + "\n"

new_t45_status = (
    "active (H45.19/H45.20/H45.24/H45.27b/H45.30b/H45.32b/H45.35b/H45.37/H45.41/H45.43 established; "
    "**H45.41 SURVIVOR** needing full follow-up: 3.5-Gyr conserved proteome interior [30,L-30) cross-symbol N->C arrow Z_lag(A,B) in d=2..5 [r=+0.52..+0.79] & d>=6 [r=+0.24..+0.40], immune to global gradient/30-aa shuffle/trim80; "
    "H45.40 GVP volcanoes expose finite-duration onset-to-onset confound [rho_aft +0.173->+0.079 on true end-to-onset repose]; "
    "H45.42 Fantasia HRV falsifies tail-M1 & |z_dn| aging, 5/5 young z_dn>0 + 3-gap chi2 12.8-55.1; "
    "H45.43 Riemann zeros establish Type 0 (-0.349,-0.349) & primes expose discrete-tie detrending confound)"
)
new_t45_next = (
    "**Cycle 141 (E179, notes/cycle141/):** "
    "(1) **LS-1 (H45.40 — Finite-Duration Confound):** Smithsonian GVP Holocene Eruptions (N=1,866 matched, 80 vols, 1850–2026): onset-to-onset rho_aft=+0.1728 vs rho_bef=+0.0675 (looks Type I) collapses 100% on true end-to-onset repose (rho_bef=+0.0742, rho_aft=+0.0790, rho_lrat_c=+0.0032 p=0.89) due to rho(VEI,duration)=+0.2030; 1500–2026 confirms Castle reporting-completeness bias (z=-3.04). "
    "(2) **LS-2 (H45.41 — SURVIVOR, NEEDS FULL FOLLOW-UP):** Cross-symbol lag arrow Z_lag(A,B) breaks N->C detailed balance across ALL 7 three-domain proteome interiors [30,L-30) (500 protein-reversal null p=0.000 in all bands), with 3.5-Gyr conservation vs E. coli strongest at d=2..5 (r=+0.517..+0.789, p<1e-16; 7/7 universal helix N-cap/dipole/C-cap pairs G->T, N->P, T/S/P->E, A/L->G, G->P, E->K) AND surviving at d>=6 (r=+0.235..+0.396, p<1e-3), immune to global N->C gradient (R²<=0.008), 30-aa window shuffle (collapses to 1.00), and [80,L-80) trim; Moby-Dick letters/words calibrate Z_lag. "
    "(3) **LS-3 (H45.42):** PhysioNet Fantasia HRV (Y1–Y5 vs O1–O5) falsifies P3a/P3b (tail M1 null, |z_dn| U=10 p=0.73), but 5/5 Young share positive z_dn (+1.77..+2.70) and strong 3-gap chi2 (12.8–55.1). "
    "(4) **LS-4 (H45.43):** Primes mod 6/10 calibrate Z_lag (-48.92; cyclic 1->3->7->9->1) with reversible single residues (chi2 0.14–6.23); g_n/ln(p_n) exposes discrete-tie detrending confound (uncentered M1=+25.48 -> centered +1.20); Riemann zeros (N=2.0M) establish Type 0 (-,-) symmetric repulsion (-0.3490, -0.3490, chi2=5.59). → **next: FULL FOLLOW-UP of H45.41 survivor — lag-by-lag d=1..30 decomposition of 3.5-Gyr proteome N->C arrow, isolating the d>=6 mechanism (supersecondary beta-alpha-beta / domain-linker polarity vs helix length) and testing codon/DNA-level vs protein-level Z_lag.**"
)

lines = j.splitlines()
updated = False
for i, line in enumerate(lines):
    if line.startswith("| T45 |"):
        parts = line.split("|")
        if len(parts) >= 7:
            parts[3] = " " + new_t45_status + " "
            parts[4] = " 2026-12-28 (E160–E179) "
            parts[5] = " " + new_t45_next + " "
            lines[i] = "|".join(parts)
            updated = True
            break
assert updated, "Failed to find | T45 | row in journal.md"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write("\n".join(lines) + "\n")

with open("/workspace/axiom-zero/notes/knowledge-index.md") as f:
    ki = f.read()

ki_entry = """### E179 (2026-12-28 PT, Cycle 141) — T45 (cross-cutting T08, T10, T13, T28, T41, Volcanology, Molecular Biology, Linguistics, Cardiology, Number Theory)
- **Subject:** Smithsonian GVP volcanic repose & finite-duration onset-to-onset confound (H45.40); cross-symbol directed lag arrow Z_lag(A,B) in 7 three-domain proteome interiors [30,L-30) vs Moby-Dick (H45.41); PhysioNet Fantasia human cardiac RR intervals (H45.42); primes mod 6/10 calibration, discrete-tie detrending confound & Riemann zeros Type 0 symmetric repulsion (H45.43).
- **Key findings:**
  - **LS-1 (H45.40):** On matched Smithsonian GVP eruptions (1850–2026, N=1,866, 80 vols), onset-to-onset rho_aft=+0.1728 vs rho_bef=+0.0675 (spurious Type I) collapses 100% on true end-to-onset repose (rho_bef=+0.0742, rho_aft=+0.0790, rho_lrat_c=+0.0032 p=0.89) because rho(VEI,duration)=+0.2030 (p=3.6e-19); 1500–2026 confirms Castle reporting-completeness bias (P(da<db)=0.4794, z=-3.04); P1a compositional trap falsified.
  - **LS-2 (H45.41 SURVIVOR):** Cross-symbol Z_lag(A,B) exposes 3.5-Gyr conserved N->C detailed-balance breaking across all 7 proteome interiors [30,L-30) (500 protein-reversal null p=0.000 all bands): strongest in d=2..5 (E. coli vs 6 species r=+0.517..+0.789, p<1e-16; 7/7 universal helix N-cap/dipole/C-cap pairs G->T, N->P, T/S/P->E, A/L->G, G->P, E->K) and surviving at d>=6 (r=+0.235..+0.396, p<1e-3), with zero global N->C gradient explanation (R²<=0.008), total collapse on 30-aa window shuffle (rmsZ~1.00), and full survival at [80,L-80). Moby-Dick letters/words calibrate Z_lag.
  - **LS-3 (H45.42):** PhysioNet Fantasia HRV (5 young vs 5 elderly) falsifies P3a/P3b (raw tail M1 null, Young vs Old |z_dn| p=0.73), while 5/5 Young share positive z_dn (+1.77..+2.70) and strong beat-to-beat 3-gap chi2 (12.8–55.1).
  - **LS-4 (H45.43):** Primes mod 6/10 calibrate Z_lag (-48.92; cyclic 1->3->7->9->1) with strictly reversible single residues (chi2 0.14–6.23) and raw gaps (chi2=3.47, rho_bef=rho_aft=-0.0531). Detrending integer gaps by ln(p) creates a +25.48σ discrete-tie uncentered-M1 artifact neutralized by centering (M1_c=+1.20). Riemann zeros (N=2.0M) establish Type 0 (-,-) symmetric level repulsion (rho_bef=rho_aft=-0.3490, chi2=5.59).
- **Structures:** FINITE-DURATION ONSET-TO-ONSET CONFOUND (H45.40); 3.5-GYR CONSERVED PROTEOME INTERIOR CROSS-SYMBOL N->C ARROW (H45.41); DISCRETE-TIE MONOTONIC DETRENDING CONFOUND (H45.43); TYPE 0 (-,-) SYMMETRIC LEVEL-REPULSION QUADRANT (H45.43)
- **Methods / data on box:** notes/cycle141/: prereg.md, ls1_h45_40_volcanoes.py, zlag_fast.c, ls2_h45_41_cross_symbol.py, ls3_h45_42_fantasia_hrv.py, ls4_h45_43_primes_zeros.py, verify_discoveries.py, data/gvp_holocene_eruptions.csv, data/fantasia_Y1..O5.txt, entry.md, update_archive.py
- **Open / unexplained:** Full follow-up of H45.41 survivor (lag-by-lag d=1..30 decomposition, d>=6 supersecondary/cotranslational mechanism, DNA/codon vs protein Z_lag); larger-N validation of young vs elderly cardiac z_dn sign consistency.
- **Related:** E178, E177, E176, E170, E146, E129, E108, E065, E043
"""

if "### E179 (" not in ki:
    for target in ["### E178 ", "### E177 ", "### E176 ", "### E170 ", "### E146 ", "### E129 ", "### E108 ", "### E065 ", "### E043 "]:
        idx = ki.find(target)
        if idx != -1:
            next_h = ki.find("\n### E", idx + 5)
            block = ki[idx:next_h] if next_h != -1 else ki[idx:]
            if "E179" not in block:
                if "- **Related:**" in block:
                    block_new = re.sub(r"(- \*\*Related:\*\* [^\n]+)", r"\1, E179", block, count=1)
                elif "- **Related entries:**" in block:
                    block_new = re.sub(r"(- \*\*Related entries:\*\* [^\n]+)", r"\1, E179", block, count=1)
                else:
                    block_new = block
                ki = ki[:idx] + block_new + (ki[next_h:] if next_h != -1 else "")
    ki = ki.rstrip() + "\n" + ki_entry.lstrip()
    with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
        f.write(ki)

print("Updated journal.md and knowledge-index.md with E179 cleanly!")
