from pathlib import Path

jpath = Path("/workspace/axiom-zero/journal.md")
text = jpath.read_text()

# 1. Update T47 row and append T48 row in Open threads table
old_t47_prefix = "| T47 | Archive-wide calibration axes"
lines = text.splitlines()
idx = next(i for i, l in enumerate(lines) if l.startswith(old_t47_prefix))

new_t47 = (
    "| T47 | Archive-wide calibration axes (cross-investigation, opened E180): can unrelated archive sequences and the archive's own statistical record be placed on shared non-T45 axes — hidden-clock index Λ(m)=Var(S_m)/(m·Var) and nonsense-period placebo false-positive rate — that expose observation selection and predict where naive significance misleads? "
    "| active (opened E180; H47.2 'temporal Lindemann' FALSIFIED; H47.4 conserved-slow-drift FALSIFIED; primes follow MS Fano; **H47.3b & Daisy M2 SETTLED E181**: Daisy M2 [12.42h] & synodic signals are nighttime webcam lunar-day [24.84h, Z=569.8] half-wave visibility aliases [Day exact Z_M2=0.21, Visual Z_M2=0.69 vs Night 36.74, Webcam 10.94]; E180 Daisy Λ(12) caveat: global-median filter leaked 2× missed eruptions from 173→110 min drift) "
    "| 2026-12-29 (E181) "
    "| Recompute E180 Daisy Λ(m) under local rolling-median filter; resolve Old Faithful block vs lag-sum Λ conflict (0.71 vs 0.95); check cause of post-E161 |z| inflation (√N vs effect size). |"
)

new_t48 = (
    "| T48 | Non-default cross-archive representations (opened E181; cross-cutting T04, T10, T13, T15, T24, T28, T29, T30, T45 data, T47): Diophantine Farey ratio locking, nonlinear peak-process rigidity Λ_ext(m) vs IAAFT surrogates, and scale-free Renyi 'King vs Peer' ratio P=D_1/mean(D_2..D_m) "
    "| active (opened E181; H48.1 Farey locking FALSIFIED outside music & mod-3 primes; Daisy +14.76σ solved as 98.7% drifting 2× missed eruptions; **H48.2a SURVIVOR**: Fantasia tie-broken Λ_ext(16) vs IAAFT separates Young [1.53–1.91] vs Elderly [1.06–1.37] 10/10 [U=0, p=0.00794]; **H48.2b SURVIVOR**: Riemann zeros N=32,768 nonlinear peak hyperuniformity L64=0.537 vs IAAFT 1.060 [z=-3.96]; H48.3: US state primate-city null [z=+1.19], Kepler uniform scale contraction [z_D1=-5.49, z_P=-1.56], USGS M≥5.5 uncond +3.29σ [+3.20σ >24h STAI]) "
    "| 2026-12-29 (E181) "
    "| (1) H48.2b decisive test: synthetic GUE eigenvalues vs Riemann zeros on Λ_ext(64) vs IAAFT (universal determinantal n≥3 rigidity vs arithmetic prime-sum phase coupling). (2) H48.2a larger-N validation: full PhysioNet Fantasia (n=20 vs 20) + direct respiration-FM test. (3) H48.3 decisive test: synthetic ETAS k≥5 simulation to test whether productivity selection explains USGS medP=1.17–1.40. |"
)

lines[idx] = new_t47
lines.insert(idx + 1, new_t48)

# 2. Append E181 to end of journal.md
entry_text = Path("/workspace/axiom-zero/notes/cycle143/entry.md").read_text().strip()
new_journal = "\n".join(lines).rstrip() + "\n\n" + entry_text + "\n"
jpath.write_text(new_journal)
print("Updated journal.md: T47 updated, T48 added, E181 appended.")

# 3. Update knowledge-index.md
kipath = Path("/workspace/axiom-zero/notes/knowledge-index.md")
ki = kipath.read_text()

# Add E181 to Related line of E180
ki_lines = ki.splitlines()
for i in range(len(ki_lines) - 1, max(0, len(ki_lines) - 25), -1):
    if ki_lines[i].startswith("- **Related:**") and "E181" not in ki_lines[i]:
        ki_lines[i] = ki_lines[i].rstrip() + ", E181"
        break

e181_ki = """### E181 (2026-12-29 PT, Cycle 143) — T47 (S-1 settled) & T48 (new; cross-cutting T04, T10, T13, T15, T24, T28, T29, T30, T45 data, T47)
- **Subject:** Decisive survivor follow-up on Daisy M2/webcam moonlight alias (S-1), plus three non-default cross-archive representations: Diophantine Farey ratio locking (LS-1), nonlinear peak-process rigidity Λ_ext(m) vs IAAFT surrogates (LS-2), and scale-free Renyi 'King vs Peer' order-statistic ratio P=D_1/mean(D_2..D_m) (LS-3).
- **Key findings (final):**
  - **S-1 (T47 H47.3b & I2 SETTLED):** GeyserTimes E==1 is Estimated (exact==0), not electronic. Daisy's M2 (12.42h) and synodic signals are 100% nighttime webcam lunar-day (24.84h, Z=569.8) half-wave visibility aliases: Day exact Z_M2=0.21 (rk 0.667), Visual (wc==0,E==0) Z_M2=0.69 (rk 0.333) vs Night exact Z_M2=36.74 (rk 0.000), Webcam Z_M2=10.94 (rk 0.000).
  - **LS-1 (H48.1 FALSIFIED as universal non-orbital law):** Double-controlled (sideband + 100 permutations) Farey locking is null across continuous non-orbital catalogs (Old Faithful +1.00, Fantasia Y1 +0.26, FRB -0.29, USGS +1.14, S&P500 +0.76, Kepler exact-center +0.04; Josquin control +15.72). Prime gaps (+4.63) recover exact mod-3 arithmetic (p+q≡0 mod 3 boosted: 1/2, 1/5, 4/5; p≡q mod 3 suppressed: 1/4, 2/5). Daisy's +14.76σ (1/2, 1/3 only) is 98.7% (1207/1223) drifting 2× missed eruptions (173→110 min secular drift) slipping past global-median filtering (vanishes under local 21-eruption rolling median; caveat to E180 Daisy Λ).
  - **LS-2 (H48.2a/b SURVIVORS):** Tie-breaking kills Collatz strict-peak hyperuniformity (E[L] 7.11→3.15, L16 0.429→0.975); Earth LOD hits IAAFT 1/f^4 convergence floor. **H48.2a SURVIVOR:** Tie-broken Λ_ext(16) vs IAAFT separates Fantasia Young (1.53–1.91, z=+2.5..+8.7) vs Elderly (1.06–1.37, z=+0.6..+2.8) 10/10 (U=0, p=0.00794), opposite of raw Λ(64) overlap. **H48.2b SURVIVOR:** Riemann zero spacings (N=32,768) show monotonically deepening nonlinear peak hyperuniformity beyond IAAFT (E[L] z=-0.14, L4 z=-1.68, L16 z=-2.94, L64=0.537 vs 1.060, z=-3.96).
  - **LS-3 (H48.3):** Scale-free Renyi P vs 200 size-matched pooled regroupings falsifies US state primate-city excess (medP 0.759 vs 0.610, z=+1.19), classifies Kepler 'peas in a pod' as uniform scale contraction (z_D1=-5.49, z_P=-1.56), and finds unconditional USGS M≥5.5 cluster King excess (+3.29σ; +3.20σ >24h STAI-clean; ETAS k≥5 productivity selection untested).
- **Structures:** WEBCAM LUNAR-DAY HALF-WAVE ALIAS; NON-STATIONARY MISSING-EVENT DIOPHANTINE SIGNATURE (1/2, 1/3); NONLINEAR PEAK-CLUSTERING AGE SEPARATION (H48.2a); DETERMINANTAL/ARITHMETIC PEAK HYPERUNIFORMITY BEYOND IAAFT (H48.2b); SCALE-FREE RENYI KING-VS-PEER DECOMPOSITION (H48.3)
- **Methods / data on box:** notes/cycle143/: prereg.md, s1_geyser_electronic.py, ls1_diophantine.py, ls1_deep.py, ls2_peak_rigidity.py, ls2_deep.py, ls3_king_peer.py, ls3_deep.py, ls3_finish.py, *_results.json, entry.md, update_archive.py
- **Open / unexplained:** GUE vs Riemann zeros on Λ_ext(64) vs IAAFT; full Fantasia (n=20 vs 20) + respiration-FM test for H48.2a; synthetic ETAS k≥5 simulation for USGS medP=1.17–1.40.
- **Related:** E180, E179, E144, E129, E113, E108, E099, E095, E075, E058, E046, E043"""

kipath.write_text("\n".join(ki_lines).rstrip() + "\n" + e181_ki + "\n")
print("Updated knowledge-index.md with E181.")
