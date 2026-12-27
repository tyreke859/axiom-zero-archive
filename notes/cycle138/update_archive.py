import re

with open("/workspace/axiom-zero/notes/cycle138/entry.md") as f:
    entry = f.read().strip()

with open("/workspace/axiom-zero/journal.md") as f:
    j = f.read()

if "## E176 —" not in j:
    j = j.rstrip() + "\n\n" + entry + "\n"

new_t45_status = (
    "active (H45.19/H45.20/H45.24/H45.27b/H45.30b established; "
    "H45.30b ALL 3 FAST repeating FRBs [N=4,591] strictly reversible in unmarked & marked energy cascades vs ComCat +7.7σ; "
    "GOES -11.2σ marked M1 resolved as X-ray decay-tail obscuration; "
    "H45.31 20-AA Δr_ord Markov-1 FALSIFIED, cracked 66–79% by SS<=5 persistence; "
    "H45.32 SURVIVOR GFZ ap>=48 intra-storm arrow χ²=34.79/zm=+5.03 replicating in both 47-yr halves while declustered inter-storm peaks are reversible — needs hourly Kyoto Dst follow-up; "
    "H45.33 daily NASDAQCOM waiting times strictly reversible despite Q2 clustering & 6.3σ VIX sawtooth)"
)
new_t45_next = (
    "**Cycle 138 (E176, notes/cycle138/):** "
    "(1) **F1 (H45.30b ESTABLISHED):** All 3 landmark FAST repeaters (FRB 20121102A Li+2021 N=1,652; FRB 20220912A Zhang+2023 N=1,076; FRB 20201124A Xu+2022 N=1,863; pooled N=4,591) are strictly reversible in unmarked 3-point motifs (pooled ms=1s n3=3,417 χ²=3.55, zm=+1.35) AND marked fluence cascades (pooled M1 top20/10% z=+0.31/+0.99; M2 -1.14), contrasting with ComCat global M>=4.5 (M1 +7.71, M2 +6.43). GOES raw M1 -11.16σ resolved as soft X-ray decay-tail obscuration (collapses to +0.53 at dt>6h; >=M1.0 mild -2.82 open). "
    "(2) **LS-1 (H45.31):** 20-AA Markov-1 dipeptide null FALSIFIED (r=-0.435/-0.197/-0.286); excess adjacent SS<=5 persistence alone explains R²=0.788 (E. coli), 0.709 (B. subtilis), 0.658 (M. jannaschii). "
    "(3) **LS-2 (H45.32 SURVIVOR):** GFZ 3-hourly ap (1932–2026, N=277,552) turns ON a strong intra-storm arrow at ap>=48 (χ²=34.79, zm=+5.03, M1=+3.36, M2=+3.90; replicates 1932–1978 χ²=26.27 & 1979–2026 χ²=10.62) while declustered inter-storm peaks (>=24–72h) collapse to reversible (χ²=0.41–2.99) → **next: full follow-up on hourly Kyoto WDC Dst (CME vs CIR storms)**. "
    "(4) **LS-3 (H45.33):** Daily NASDAQCOM extremes (1971–2026) are strictly reversible (all 14 thresholds χ²=0.46–5.33) despite strong Q2 clustering and 6.3σ continuous VIX sawtooth."
)

lines = j.splitlines()
updated = False
for i, line in enumerate(lines):
    if line.startswith("| T45 |"):
        parts = line.split("|")
        if len(parts) >= 7:
            parts[3] = " " + new_t45_status + " "
            parts[4] = " 2026-12-27 (E160–E176) "
            parts[5] = " " + new_t45_next + " "
            lines[i] = "|".join(parts)
            updated = True
            break
assert updated, "Failed to find | T45 | row in journal.md"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write("\n".join(lines) + "\n")

with open("/workspace/axiom-zero/notes/knowledge-index.md") as f:
    ki = f.read()

ki_entry = """### E176 (2026-12-27 PT, Cycle 138) — T45 (cross-cutting T36, T38, T08, T37, Econophysics)
- **Subject:** Full follow-up of H45.30 across all 3 landmark FAST repeating FRBs (N=4,591) + marked energy cascades vs ComCat & GOES (H45.30b); 20-AA Δr_ord Markov-1 falsification & SS<=5 persistence (H45.31); GFZ 3-hourly geomagnetic storm ap intra-storm arrow (H45.32); daily NASDAQCOM & VIXCLS waiting-time reversibility vs continuous sawtooth (H45.33).
- **Key findings:**
  - **F1 (H45.30b ESTABLISHED):** All 3 FAST repeaters — FRB 20121102A (Li+2021, N=1,652; ms=0/1s χ²=1.68/1.73), FRB 20220912A (Zhang+2023, N=1,076; χ²=1.26/0.85), FRB 20201124A (Xu+2022, N=1,863; χ²=3.98/6.16) — are strictly reversible across all cuts, L-RES thinning, bimodal scales, and marked energy cascades (pooled N=4,591, ms=1s: χ²=3.55, zm=+1.35; M1 top20/10% z=+0.31/+0.99; M2 -1.14), contrasting with ComCat global M>=4.5 (M1 +5.10/+7.71, M2 +6.43). GOES raw M1 -9.50/-11.16σ collapses to +0.53 at dt>6h (soft X-ray decay-tail obscuration; >=M1.0 mild -2.82 open).
  - **LS-1 (H45.31):** Markov-1 dipeptide null FALSIFIED (r=-0.435 E. coli, -0.197 B. subtilis, -0.286 M. jannaschii). Additive gap-pair decomp shows SS<=5 (+62–71% var) and LL>5 (+54–58% var) drive Δr_ord against SL (-20–25%); single statistic excess_adjacent_SS<=5 explains R²=0.788, 0.709, 0.658 across the 3 prokaryotes.
  - **LS-2 (H45.32 SURVIVOR):** GFZ 3-hourly ap (1932–2026, N=277,552) turns ON a strong intra-storm arrow at ap>=48 (χ²=34.79, zm=+5.03, M1=+3.36, M2=+3.90; replicates in 1932–1978 χ²=26.27 & 1979–2026 χ²=10.62) and ap>=80 (χ²=12.54, zm=+2.96, M2=+3.35), while declustered inter-storm peaks (>=24–72h) collapse to reversible (χ²=0.41–2.99, |M1|<=1.54).
  - **LS-3 (H45.33):** Daily NASDAQCOM (1971–2026, N=14,090) & VIXCLS (1990–2026, N=9,345) waiting times are strictly reversible across all 14 thresholds (χ²=0.46–5.33) despite deep Q2 clustering (dord up to +0.122), decoupling from continuous VIX fast-spike/slow-decay sawtooth (z_down=+6.27, big |dVIX|>=3 z_up=+3.91, M2 +3.35).
- **Structures:** 3-FRB UNMARKED+MARKED REVERSIBILITY (H45.30b); GOES X-RAY DECAY-TAIL OBSCURATION CONFOUND; 20-AA SHORT-GAP REGIME PERSISTENCE (H45.31); SUN→EARTH MAGNETOSPHERIC DISSIPATION ARROW BOUNDARY (H45.32); POINT-PROCESS VS CONTINUOUS-AMPLITUDE ARROW DECOUPLING (H45.33)
- **Methods / data on box:** notes/cycle138/: prereg.md, f1_h45_30b_frb_all3.py, ls1_h45_31_aa20_markov.py, ls2_h45_32_gfz_ap.py, ls3_h45_33_markets.py, verify_and_checks.py, li2021_src/ms-nat-current211014.tex, frb20220912a_vizier.tsv, gfz_kp_ap_1932.txt, fred_nasdaqcom.csv, fred_vixcls.csv, entry.md, update_archive.py
- **Open / unexplained:** Full follow-up of H45.32 survivor on hourly Kyoto WDC Dst (CME vs CIR storms); test GOES >=M1.0 dt>6h mild -2.82 residual within-AR |lon|<=45°; biological 3D-structure cause of 20-AA SS<=5 persistence; intraday financial return exceedances for H45.33.
- **Related:** E175, E174, E172, E169, E162
"""

if "### E176 (" not in ki:
    for target in ["### E175 ", "### E174 ", "### E172 ", "### E169 ", "### E162 "]:
        idx = ki.find(target)
        if idx != -1:
            next_h = ki.find("\n### E", idx + 5)
            block = ki[idx:next_h] if next_h != -1 else ki[idx:]
            if "E176" not in block:
                block_new = re.sub(r"(- \*\*Related:\*\* [^\n]+)", r"\1, E176", block, count=1)
                ki = ki[:idx] + block_new + (ki[next_h:] if next_h != -1 else "")
    ki = ki.rstrip() + "\n" + ki_entry.lstrip()
    with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
        f.write(ki)

print("Updated journal.md and knowledge-index.md cleanly!")
