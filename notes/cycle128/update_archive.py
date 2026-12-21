#!/usr/bin/env python3
import re

with open("/workspace/axiom-zero/journal.md", "r") as f:
    j = f.read()

idx_row = (
    "| E166 | 2026-12-21 | Cycle 128: H45.8 full follow-up — Nakada α-continued fractions reversible ONLY at α=1 (χ²=18.5, df=28) and strongly irreversible at every α<1 (up to J10=+91.4σ, χ²=13,401 with forbidden 1→8+ transitions; sign flip between α=0.5 & 0.618), while Lüroth matches exact analytical S(x)=-0.11897 to -0.06σ with i.i.d. reversible digits; "
    "H45.7 full follow-up — 300 pre-tonal JRP Renaissance 4-voice works show melodic Bass S_pitch=-12.57σ vs Bach harmonic Bass -0.23σ, while octave-unfolding rank shifts hold (p=7.8e-19); "
    "H45.6 closure corrects E165 Claim 2 — masking 4-mer SD cores strengthens prokaryotic Same-AA S>0 (E. coli +26.7σ, B. subtilis +36.9σ, M. jannaschii +9.3σ) and beyond-3-1 residuals (-11σ to +13σ); "
    "LS-2: raw prime gaps (N=5.22M) strictly reversible (χ²=24.45, df=45; g_n/ln p_n -66.4σ is tie-breaking artifact), yet mod-10 residues carry +190.8σ winding current decaying as (ln p)^-2.24 with composite-shield positive 3→7 (+20.7σ); "
    "LS-3: univariate S(dt) is blind to Omori aftershocks even in single-region Southern California (+0.25σ), while bivariate (M, dt) separates ComCat (p=8.9e-31) from CNEOS fireballs (z=0.00) | T45, T04, T05, T08, T13, T38, T39, T44 |\n"
)
assert "<!-- INDEX END -->" in j
if "| E166 |" not in j:
    j = j.replace("<!-- INDEX END -->", idx_row + "<!-- INDEX END -->", 1)

lines = j.splitlines(keepends=True)
new_lines = []
for l in lines:
    if l.startswith("| T45 |"):
        new_lines.append(
            "| T45 | Cross-investigation (T25 × T15 × T35 × T36 × T04 × T05 × T10 × T13 × T08 × T24 × T38 × T39 × T44): time-reversal asymmetry across geophysical, point-process, linguistic, biological, musical & arithmetic systems, spatial superposition erasing, and boundary-induced irreversibility | active (**H45.6 CORRECTED E166; H45.7 & H45.8 RESOLVED E166; H45.9 & H45.10 open**) | 2026-12-21 (E160–E166) | "
            "**Cycle 128 (E166, notes/cycle128/):** H45.8 full follow-up: Nakada α-CF digits reversible ONLY at α=1 (χ²=18.5) & broken at every α<1 (forbidden 1→8+ up to +91.4σ, sign flip 0.5↔0.618); Lüroth matches exact S(x)=-0.11897 (-0.06σ) with reversible a_n. H45.7 full follow-up: 300 JRP Renaissance 4-voice works show melodic Bass S_pitch=-12.57σ vs Bach harmonic Bass -0.23σ; octave-unfolding holds (p=7.8e-19). H45.6 closure corrects E165 Claim 2: 4-mer SD masking strengthens prokaryotic Same-AA S>0 (+26.7σ to +36.9σ). LS-2 (H45.9): prime gaps strictly reversible (χ²=24.45) while mod-10 residues carry +190.8σ winding current ~ (ln p)^-2.24. LS-3 (H45.10): univariate S(dt) blind to Omori even in single-region SoCal (+0.25σ), bivariate (M,dt) separates ComCat (p=8.9e-31) from CNEOS (z=0.00). **Next:** scan Nakada α∈[0.5,0.62], test GK declustering on bivariate ComCat (M,dt), or branch outside T45. |\n"
        )
    else:
        new_lines.append(l)

j = "".join(new_lines)
with open("/workspace/axiom-zero/notes/cycle128/entry.md") as f:
    e166_text = f.read().strip()
if "## E166 —" not in j:
    j = j.rstrip() + "\n\n" + e166_text + "\n"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write(j)
print("Updated journal.md successfully.")

with open("/workspace/axiom-zero/notes/knowledge-index.md", "r") as f:
    ki = f.read()

targets = ["E165", "E164", "E163", "E162"]
ki_lines = ki.splitlines(keepends=True)
cur_entry = None
for i, line in enumerate(ki_lines):
    m = re.match(r"^### (E\d+)\s*\|", line)
    if m:
        cur_entry = m.group(1)
    elif cur_entry in targets and line.startswith("- **Related:**") and "E166" not in line:
        ki_lines[i] = line.rstrip("\n") + ", E166 (added E166)\n"
ki = "".join(ki_lines)

ki_rec = """### E166 | 2026-12-21 | T45, T04, T05, T08, T13, T38, T39, T44
- **Subject:** Full follow-ups of H45.8 (Nakada α-continued fractions & Lüroth map) and H45.7 (300 pre-tonal JRP Renaissance 4-voice polyphonic works vs Bach 370 chorales), H45.6 Shine-Dalgarno closure (non-SD *B. thetaiotaomicron* & 4-mer SD masking), plus two new cross-archive long shots: (LS-2) prime gaps vs mod-q residue topological winding currents; (LS-3) CNEOS fireballs vs ComCat earthquakes univariate vs bivariate (M, Δt) arrow of time
- **Key findings:**
  - **FU-1 (H45.8 RESOLVED & GENERALIZED):** Nakada α-CF (N=100k, prec=650) digits a_n strictly reversible ONLY at α=1 (S=-0.00020, z=-0.14, χ²=18.5, df=28) and strongly irreversible at every α<1 (α=0.50: J10=-8.62σ; α=0.618: J10=+8.94σ sign flip; α=0.75: J10=+91.43σ, χ²=13,400.8, forbidden 1→8+ 0 vs 3,890; α=0.85: 0 vs 6,208; α=0.95: J10=+13.34σ). Lüroth map exact analytical S(x)=-0.11897272 matches observed -0.119058 (z=-75.22, z_vs_exact=-0.06) while i.i.d. digits a_n are reversible (z=+0.02, χ²=19.7).
  - **FU-2 (H45.7 RESOLVED & REFINED):** 300 4-voice JRP Renaissance works (Josquin+Dufay, N=83,249 Bass transitions) show melodic Bass S_pitch=-0.02050 (-12.57σ, matching upper voices -12.3σ to -24.1σ) vs Bach's flat harmonic Bass (-0.00076, -0.23σ), while octave-unfolding PC(12)→MIDI shifts persist (Soprano p=7.77e-19, Alto p=7.97e-07, Bass p=3.32e-05).
  - **LS-1 (H45.6 CORRECTED):** Non-SD *B. thetaiotaomicron* GAA→GAG drops 72% vs *E. coli* (1.47:1 vs 5.19:1), yet SD+ *B. subtilis* is even lower (1.28:1). Masking all 4-mer SD cores (GGAG/GAGG/AGGA/GGGA) INCREASES prokaryotic Same-AA S>0 (*E. coli* +26.7σ, *B. subtilis* +36.9σ, *M. jannaschii* +9.3σ) and strengthens beyond-3-1 residuals (*M. jannaschii* -11.3σ, *H. volcanii* -15.1σ, *B. thetaiotaomicron* +12.7σ), refuting SD avoidance as the primary driver.
  - **LS-2 (H45.9 OPEN):** First 5.22M primes (p≤9e7): raw gaps g_n strictly reversible (S=+0.000038, z=+0.17, χ²=24.45 df=45); naive g_n/ln(p_n) creates a spurious -66.39σ artifact solely from breaking 3.15% exact ties downward (excluding ties z=+0.35). Mod-q residues: q=4,6 exact zero; q=10 KL_EP=0.02829 nats/step, χ²=72,974.7 (9→1 +190.8σ; 3→7 POSITIVE +20.7σ via composite-shield p+2≡5 mod 10; diagonal g=6 bypasses 1→7 +83.3σ, 3→9 +82.3σ); q=30 KL_EP=0.3821, χ²=896,013; scaling KL_EP ~ (ln p)^-2.24.
  - **LS-3 (H45.10 OPEN):** CNEOS fireballs (N=1,074) reversible in Δt (+1.10σ), E (+0.58σ), and bivariate (E, Δt) (z=0.00, p=0.273). Univariate S(Δt) is blind to Omori aftershocks even in single-region Southern California (M≥2, N=20,251, z=+0.25) due to local Exp(λ) scatter; bivariate top-10% log10(Δt_after/Δt_before) cleanly detects ComCat irreversibility (SoCal z=+5.16 p=7.4e-15; Global 1975-99 z=+6.13 p=5.3e-14; Global 2023-25 z=+8.68 p=8.9e-31).
- **Structures:** NATURAL-EXTENSION SYMMETRY CRITERION FOR REVERSIBLE COARSE-GRAINING (T04×T44×T45); RENAISSANCE-TO-BAROQUE HARMONIC BASS PHASE TRANSITION (T13×T45); NON-SD PROKARYOTIC HOMODIPEPTIDE IRREVERSIBILITY (T08×T45); TOPOLOGICAL WINDING CURRENT ON Z/qZ & COMPOSITE-SHIELD CENSORING (T04×T05×T45); MONOTONIC DETRENDING TIE-BREAKING ARTIFACT; UNIVARIATE-BLIND VS BIVARIATE-VISIBLE POINT-PROCESS ARROWS (T38×T39×T45)
- **Methods / data on box:** notes/cycle128/: prereg.md, fu1_nakada_luroth.py, fu2_jrp.py, ls1_sd_mask.py, ls2_primes.py, ls3_geophys.py, entry.md, update_archive.py, data/{btheta_cds.fna, jrp/}
- **Open / unexplained:** Exact α*∈(0.5, 0.618) sign-flip point in Nakada J10; non-SD drivers of *B. subtilis* (+36.9σ) Same-AA S>0 & *B. thetaiotaomicron* (+12.7σ) beyond-3-1 residual; GK declustering test on ComCat bivariate (M, Δt).
- **Related:** E165, E164, E163, E162
"""

if "### E166 |" not in ki:
    ki = ki.rstrip() + "\n\n" + ki_rec
with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
    f.write(ki)
print("Updated knowledge-index.md successfully.")
