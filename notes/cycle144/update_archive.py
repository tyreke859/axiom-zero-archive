from pathlib import Path

jpath = Path("/workspace/axiom-zero/journal.md")
text = jpath.read_text()
lines = text.splitlines()

# 1. Update T48 row and insert T49 row in Open threads table
idx = next(i for i, l in enumerate(lines) if l.startswith("| T48 | Non-default cross-archive representations"))

new_t48 = (
    "| T48 | Non-default cross-archive representations (opened E181; cross-cutting T04, T10, T13, T15, T24, T28, T29, T30, T45 data, T47): Diophantine Farey ratio locking, nonlinear peak-process rigidity Λ_ext(m) vs IAAFT surrogates, and scale-free Renyi 'King vs Peer' ratio P=D_1/mean(D_2..D_m) "
    "| active (opened E181; H48.1 Farey locking FALSIFIED outside music & mod-3 primes; **H48.3 SETTLED E182**: USGS Renyi medP=+3.29σ [+3.20σ >24h] fully reproduced by branching ETAS α=0.8–1.0 + 0.1-mag quantization [z=+3.66..+8.24; α=0 z=-1.63; continuous α=0.8 z=+0.62]; **H48.2b′ MAJOR SURVIVOR E182**: unfolded Riemann zeros L64 hyperuniformity survives 6/6 disjoint height windows [t~8k..68k, L64=0.42–0.79 vs IAAFT 1.05–1.39, Stouffer z=-7.95] while CUE/GUE are NULL [z=-0.76..+0.31; single-matrix M=3000 GUE mean 1.356]; H48.2a Fantasia 10/10 Λ_ext(16) still open for larger-N) "
    "| 2026-12-29 (E182) "
    "| (1) H48.2b′ decisive high-zero test: compute Λ_ext(64) vs IAAFT on Odlyzko high Riemann zeros (t~10^12..10^22) + prime-harmonic phase-randomized synthetic explicit formula to test prime-power phase locking vs GUE convergence. (2) H48.2a: full PhysioNet Fantasia (n=20 vs 20) + respiration-FM test. |"
)

new_t49 = (
    "| T49 | Monotone- & projective-invariant cross-archive geometry (opened E182; cross-cutting T04, T10, T12, T13, T15, T24, T25, T28, T39, T44, T45 data, T48): Elder-Rule 0D persistent homology (P, chirality χ_PH), PGL(2,R) 4-point cross-ratios u, and local forward-vs-backward record asymmetry (A_up, A_dn) vs IAAFT "
    "| active (opened E182; **H49.1a SURVIVOR**: S&P500 [+0.100, z=+9.8] & NASDAQ [+0.118, z=+9.4] show sign-flipping Elder-Rule topological leverage chirality absent in symmetric GARCH [+0.017, z=+1.5] and >2× illustrative GJR-GARCH [+0.049]; **H49.1/H49.3 UNIFIED**: OMNI solar wind speed shows dual monotone-invariant fast-rise/slow-decay arrow [χ_PH=+0.064..+0.117 z=+4.0..+8.0; A_up=-0.15..-0.24 z=-6.2..-15.0; A_dn=+0.19..+0.23 z=+9.4..+14.0] in 5/5 solar-cycle years 2016–2024; **H49.2**: IAAFT-controlled PGL(2,R) cross-ratio isolates Old Faithful nonlinear alternation [+28.3σ at ρ_1=-0.013] & Riemann 4-point excess [+5.8σ]; Collatz W=64 A_dn=+5.5σ solved as 2-adic 2^6 block-edge artefact) "
    "| 2026-12-29 (E182) "
    "| (1) H49.1a decisive test: fit MLE GJR-GARCH & EGARCH to S&P500/NASDAQ and test whether real χ_PH still exceeds fitted asymmetric volatility models. (2) Test (χ_PH, A_up) topological-arrow plane on additional asymmetric physical relaxation systems (river discharge hydrographs, GOES flare flux, audio/speech envelopes). |"
)

lines[idx] = new_t48
lines.insert(idx + 1, new_t49)

entry_text = Path("/workspace/axiom-zero/notes/cycle144/entry.md").read_text().strip()
jpath.write_text("\n".join(lines).rstrip() + "\n\n" + entry_text + "\n")
print("Updated journal.md: T48 updated, T49 added, E182 appended.")

# 2. Update knowledge-index.md
kipath = Path("/workspace/axiom-zero/notes/knowledge-index.md")
ki_lines = kipath.read_text().splitlines()

# Add E182 to Related line of E181 (and E180)
target_ids = {"E181", "E180", "E179", "E158", "E129", "E108", "E075", "E058", "E046"}
cur_id = None
updated_refs = []
for i, l in enumerate(ki_lines):
    if l.startswith("### E"):
        cur_id = l.split()[1]
    elif l.startswith("- **Related:**") and cur_id in target_ids and "E182" not in l:
        ki_lines[i] = l.rstrip() + ", E182"
        updated_refs.append(cur_id)

e182_ki = """### E182 (2026-12-29 PT, Cycle 144) — T48 (S-1 survivor, S-2 settled) & T49 (new; cross-cutting T04, T10, T12, T13, T15, T24, T25, T28, T39, T44, T45 data, T48)
- **Subject:** Decisive survivor tests on Riemann-zero peak hyperuniformity vs CUE/GUE (S-1) and USGS Renyi King excess vs branching ETAS (S-2), plus three monotone/projective cross-archive representations: Elder-Rule 0D persistent homology (LS-1), PGL(2,R) 4-point cross-ratios (LS-2), and local forward-vs-backward record asymmetry (LS-3).
- **Key findings (final):**
  - **S-1 (H48.2b′ MAJOR SURVIVOR — ARITHMETIC BEYOND RMT):** Exact CUE (65×512 ×2, 44×768) and GUE (105×512 bulk + 3 zero-boundary single M=3000 matrices) show ZERO nonlinear peak hyperuniformity vs IAAFT (L64=0.974–1.047, z=-0.76..+0.31; single-matrix M=3000 mean 1.356 vs 1.092). Unfolded Riemann zeros (Riemann–von Mangoldt) retain L64 suppression in 6/6 disjoint height windows (t~8.3k..68.3k, L64=0.417–0.788 vs IAAFT 1.054–1.394, z=-2.43..-4.43, Stouffer z=-7.95).
  - **S-2 (H48.3 SETTLED / FALSIFIED as beyond-ETAS):** Branching ETAS (b=1.0, 0.1-mag discretized, k≥5) fully reproduces USGS M≥5.5 Renyi medP excess at α=0.8–1.0 (all: z=+3.66..+4.64; >24h: z=+4.77..+8.24; α=0 null z=-1.63; continuous α=0.8 drops to z=+0.62, proving both α>0 productivity selection and 0.1-mag quantization act jointly).
  - **LS-1 (H49.1 / H49.1a SURVIVOR):** Elder-Rule 0D PH chirality χ_PH detects sign-flipping topological leverage in S&P500 (+0.100, z=+9.8; -r: -0.102, z=-9.9) and NASDAQ (+0.118, z=+9.4; -r: -0.117) along with volatility-clustering persistence suppression (P z=-12.8/-9.9); absent in symmetric GARCH(1,1) (χ=+0.017, z=+1.5), qualitatively matched by GJR-GARCH (+0.049, z=+4.0). Fantasia χ_PH separates only 3/5 Young from Elderly (unlike E181 Λ_ext(16) 10/10).
  - **LS-1 + LS-3 UNIFIED (H49.1/H49.3):** OMNI solar wind speed exhibits dual monotone-invariant fast-rise/slow-decay arrow across 5/5 solar-cycle years (2016–2024): χ_PH=+0.064..+0.117 (z=+4.0..+8.0), A_up=-0.149..-0.239 (z=-6.2..-15.0), A_dn=+0.185..+0.231 (z=+9.4..+14.0). Monthly sunspots show same sign (χ_hi=+0.109 z=+3.5, A_up=-0.063 z=-2.4). Collatz W=64 A_dn=+0.393 (+5.5σ) caught and killed as 2-adic 2^6 block-edge artefact (vanishes at W=63, 65, 67, 100).
  - **LS-2 (H49.2):** PGL(2,R) cross-ratio u=(d1 d3)/((d1+d2)(d2+d3)) vs IAAFT isolates nonlinear 4-point structure beyond linear ρ_1: Old Faithful explodes to +28.3σ at ρ_1=-0.013 (bimodal alternation), Riemann zeros +5.8σ, Daisy -10.1σ, USGS -3.1σ; CNEOS fireballs match exact Poisson 0.28992 (0.2913, z=-0.2).
- **Structures:** RIEMANN-SPECIFIC ARITHMETIC PEAK HYPERUNIFORMITY BEYOND CUE/GUE (H48.2b′); ETAS PRODUCTIVITY+QUANTIZATION RENYI SELECTION (H48.3 SETTLED); ELDER-RULE TOPOLOGICAL LEVERAGE CHIRALITY (H49.1a); MONOTONE-INVARIANT DUAL SHOCK-DECAY ARROW (χ_PH, A_up, A_dn); COLLATZ 2-ADIC POWER-OF-2 WINDOW ARTEFACT; NONLINEAR PGL(2,R) 4-POINT CROSS-RATIO EXCESS
- **Methods / data on box:** notes/cycle144/: prereg.md, s1_s2_survivors.py, s1b_and_t49.py, deep_dive_t49.py, s1_s2_results.json, t49_results.json, deep_dive_results.json, entry.md, update_archive.py
- **Open / unexplained:** Odlyzko high-zero (t~10^12..10^22) test of H48.2b′; MLE-fitted GJR-GARCH/EGARCH test of S&P500/NASDAQ χ_PH (H49.1a); full Fantasia n=20 vs 20 for H48.2a.
- **Related:** E181, E180, E179, E178, E158, E144, E129, E108, E099, E075, E058, E046, E039"""

kipath.write_text("\n".join(ki_lines).rstrip() + "\n" + e182_ki + "\n")
print("Updated knowledge-index.md with E182; added cross-refs to:", updated_refs)
