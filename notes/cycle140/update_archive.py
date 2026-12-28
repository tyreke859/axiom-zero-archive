import re

with open("/workspace/axiom-zero/notes/cycle140/entry.md") as f:
    entry = f.read().strip()

with open("/workspace/axiom-zero/journal.md") as f:
    j = f.read()

if "## E178 —" not in j:
    j = j.rstrip() + "\n\n" + entry + "\n"

new_t45_status = (
    "active (H45.19/H45.20/H45.24/H45.27b/H45.30b/H45.32b/H45.35b/H45.37 established; "
    "H45.35b Yellowstone geysers replicate M1<0 [Old Faithful -15.63σ, Grand -3.97σ, Beehive -2.23σ, Castle z_rat=+8.36σ] & expose uncentered-M1 bias; "
    "H45.37 6/6 NOAA GHCN stations prove inverted-sawtooth confound [raw M1=-5.07σ -> declustered +0.78σ], yielding 4-way (rho_bef, rho_aft)+declustering taxonomy; "
    "H45.38 SILSO SSN falsifies chi2(W) bell curve & catches Waldmeier backward rho_bef=-0.648; "
    "H45.39 Moby-Dick words L->R reversible 0/30 & scale-invariant SS<=0.5*med R²=0.744; Collatz marked M1 null)"
)
new_t45_next = (
    "**Cycle 140 (E178, notes/cycle140/):** "
    "(1) **F-1 (H45.35b ESTABLISHED & REFINED):** GeyserTimes primary catalog (2016–2025) replicates M1<0 outside astrophysics: Old Faithful M1_q80=-15.63σ (exact control -15.45σ, rho_aft=+0.599, rho_bef=-0.408, z_rat=+52.81), Grand -3.97σ (z_rat=+8.61), Beehive -2.23σ (z_rat=+4.04), Daisy memoryless (+0.31σ). Castle Geyser exposes uncentered-M1 bias: strong unmarked major/minor gap sawtooth (chi2=486.14, all-pairs da<db z=+10.39) flips raw M1_q50 to +7.48σ despite true forward recharge (rho_aft=+0.505, z_rat=+8.36σ). Pulsars: broad-CV (>=0.7, 21 psrs) carries M1=-3.73σ (z_rat=+4.61) while narrow-CV excl J0537 (11 psrs, n=70, led by Vela) drops to -0.89σ (z_rat=+0.47). "
    "(2) **LS-1 (H45.37 ESTABLISHED):** 6/6 NOAA GHCN-Daily stations show continuous inverted sawtooth (z_dn=-3.04 to -15.92; Miami strongest, falsifying P2b), giving 6/6 raw M1<0 & M2<0 on [WARM+] (pooled M1=-5.07σ) and 6/6 M1>0 on [COLD-] (pooled +5.25σ), collapsing 12/12 to reversible on 14-d declustering (+0.78 / -1.73σ) — establishing the 4-way (rho_bef, rho_aft)+declustering taxonomy separating Type I forward recharge, Type II bimodal recharge, Type III backward Waldmeier buildup, and Type IV inverted sawtooth. NASDAQ confirms equity inverted sawtooth (z_dn=-7.20, M2=-3.36). "
    "(3) **LS-2 (H45.38):** SILSO daily SSN falsifies real-data chi2(W) bell curve (quasi-static 3.5-yr rise); inter-cycle N=24 shows Type III backward Waldmeier correlation (rho_bef=-0.648, rho_aft=+0.043). "
    "(4) **LS-3 (H45.39):** Moby-Dick top-30 words are L->R 3-gap reversible (0/30 chi2>15, P4a falsified) with scale-invariant SS<=0.5*med explaining R²=0.744 of dord (unifying AA/letters/words); Collatz 3n+1 vs 3n-1 marked M1 is null. → **next: test 4-way (rho_bef, rho_aft)+declustering taxonomy on volcanic repose / stick-slip catalogs, or test cross-symbol bigram lag arrows in prose/DNA where single-symbol streams stay reversible.**"
)

lines = j.splitlines()
updated = False
for i, line in enumerate(lines):
    if line.startswith("| T45 |"):
        parts = line.split("|")
        if len(parts) >= 7:
            parts[3] = " " + new_t45_status + " "
            parts[4] = " 2026-12-28 (E160–E178) "
            parts[5] = " " + new_t45_next + " "
            lines[i] = "|".join(parts)
            updated = True
            break
assert updated, "Failed to find | T45 | row in journal.md"
with open("/workspace/axiom-zero/journal.md", "w") as f:
    f.write("\n".join(lines) + "\n")

with open("/workspace/axiom-zero/notes/knowledge-index.md") as f:
    ki = f.read()

ki_entry = """### E178 (2026-12-28 PT, Cycle 140) — T45 (cross-cutting T16, T25, T27, T13, T04, Geothermal, Astrophysics, Climate, Finance, Linguistics)
- **Subject:** Non-astrophysical follow-up of H45.35 survivor on 6 Yellowstone geysers (GeyserTimes 2016–2025) & pulsar CV split (H45.35b); inverted-sawtooth confound test on 6 NOAA GHCN-Daily climate stations & equities (H45.37); SILSO solar dynamo dual-scale test (H45.38); Moby-Dick word-scale reversibility & Collatz marked M1 (H45.39).
- **Key findings:**
  - **F-1 (H45.35b ESTABLISHED & REFINED):** GeyserTimes primary catalog replicates M1<0 outside astrophysics: Old Faithful M1_q80=-15.63σ (exact-triple control -15.45σ, rho_aft=+0.599, rho_bef=-0.408, z_rat=+52.81), Grand -3.97σ (z_rat=+8.61), Beehive -2.23σ (z_rat=+4.04), Daisy null (+0.31σ). Castle Geyser exposes uncentered-M1 bias: strong unmarked major/minor gap sawtooth (chi2=486.14, all-pairs da<db z=+10.39) flips raw M1_q50 to +7.48σ despite true forward recharge (rho_aft=+0.505, z_rat=+8.36σ). Pulsars: broad-CV (>=0.7, 21 psrs) drives M1=-3.73σ (z_rat=+4.61) while narrow-CV excl J0537 (11 psrs, n=70, Vela) drops to -0.89σ (z_rat=+0.47).
  - **LS-1 (H45.37 ESTABLISHED):** 6/6 NOAA GHCN-Daily stations show continuous inverted sawtooth (z_dn=-3.04 to -15.92; Miami strongest, falsifying P2b), giving 6/6 raw M1<0 & M2<0 on [WARM+] (pooled M1=-5.07σ) and 6/6 M1>0 on [COLD-] (pooled +5.25σ), collapsing 12/12 to reversible on 14-d declustering (+0.78 / -1.73σ). NASDAQ confirms equity inverted sawtooth (z_dn=-7.20, M2=-3.36). Yields the 4-way (rho_bef, rho_aft)+declustering taxonomy of M1<0.
  - **LS-2 (H45.38):** SILSO daily SSN (1850–2026) falsifies real-data chi2(W) bell curve (3.5-yr rise quasi-static vs 1-d sampling); inter-cycle N=24 shows Type III Waldmeier backward anti-correlation (rho_bef=-0.648, rho_aft=+0.043).
  - **LS-3 (H45.39):** Moby-Dick top-30 words are L->R 3-gap reversible (0/30 chi2>15, P4a falsified) with scale-invariant SS<=0.5*med explaining R²=0.744 of dord (unifying 20-AA, 26 letters, 30 words); Collatz 3n+1 vs 3n-1 marked M1 is null.
- **Structures:** 4-WAY (rho_bef, rho_aft)+DECLUSTERING DECOMPOSITION OF M1<0 (H45.35b/H45.37/H45.38); UNCENTERED-M1 BIAS CATCH (CASTLE GEYSER); SCALE-INVARIANT SYMBOLIC SS<=0.5*MED UNIVERSALITY (H45.39)
- **Methods / data on box:** notes/cycle140/: prereg.md, f1_h45_35b_geysers_pulsars.py, ls1_h45_37_inverted_sawtooth.py, ls2_h45_38_solar_dynamo.py, ls3_h45_39_words_collatz.py, verify_puzzles.py, data/gt_*.json, data/ghcn_*.csv, data/SN_*.txt, data/fred_sp500.csv, entry.md, update_archive.py
- **Open / unexplained:** Volcanic repose / lab stick-slip placement in the 4-way (rho_bef, rho_aft) taxonomy; cross-symbol bigram lag asymmetry in prose/DNA where single-symbol streams stay reversible.
- **Related:** E177, E176, E175, E106, E100, E077, E065, E046
"""

if "### E178 (" not in ki:
    for target in ["### E177 ", "### E176 ", "### E175 ", "### E106 ", "### E100 ", "### E077 ", "### E065 ", "### E046 "]:
        idx = ki.find(target)
        if idx != -1:
            next_h = ki.find("\n### E", idx + 5)
            block = ki[idx:next_h] if next_h != -1 else ki[idx:]
            if "E178" not in block:
                if "- **Related:**" in block:
                    block_new = re.sub(r"(- \*\*Related:\*\* [^\n]+)", r"\1, E178", block, count=1)
                elif "- **Related entries:**" in block:
                    block_new = re.sub(r"(- \*\*Related entries:\*\* [^\n]+)", r"\1, E178", block, count=1)
                else:
                    block_new = block
                ki = ki[:idx] + block_new + (ki[next_h:] if next_h != -1 else "")
    ki = ki.rstrip() + "\n" + ki_entry.lstrip()
    with open("/workspace/axiom-zero/notes/knowledge-index.md", "w") as f:
        f.write(ki)

print("Updated journal.md and knowledge-index.md with E178 cleanly!")
