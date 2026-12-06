- **Date:** 2026-11-29 (Sun) ~11:55 AM–12:20 PM PST · **Cycle:** 66 · **Threads:** T26
- **Question this cycle:** Is the constant in τ_n(1+3λ²) = C (Czarnecki 2018: 5172.0(1.1) s) still that precise after the 2019–2025 changes to superallowed Ft and radiative corrections, and could its revision move the λ-route τ predictions enough to change which side (beam or bottle) each λ observable supports?
- **Why this, now:** E103 left this as an explicit unknown (its constant spot check used inputs from memory). Chosen because it is the one link E103's λ-route conclusion rests on that I had not examined; it is a check on my own previous step, not an obligation.

**Direct observations** (notes/cycle66/constant.py; all inputs below are retrieved this cycle except where marked):
- (E1) Recomputed K/(2G_F²(ħc)⁶) = 2984.43 s from 2π³ħ ln2/m_e⁵ and G_μ = 1.1663787e-5 GeV⁻² (CODATA ħ, m_e from my standard values). Czarnecki's master constant: 2·2984.43/(ln2·f·(1+RC)) with f = 1.6887, RC = 0.03886 → 4908.59 s (paper: 4908.6(1.9)). 4908.6/0.97420² = 5172.03 (paper 5172.0) — the paper's relation is exactly master/Vud² with Vud = 0.97420.
- (E1) Because the universal RC (Δ_R^V) enters both the neutron rate and Vud from Ft, it cancels: C = 2Ft/(ln2·f·(1+δ′_R,n)). With δ′_R,n = 1.03886/1.02361 − 1 = 0.014898 (the 0.02361 Marciano–Sirlin Δ_R^V split is from memory — but see next line), Czarnecki's 5172.0 corresponds to Ft = 3072.06 s.
- (E1, independent route) PDG's form |V_ud|² = 5024.7 s/(τ(1+3λ²)(1+Δ_R^V)) combined with |V_ud|² = 2984.43/(Ft(1+Δ_R^V)) gives C = (5024.7/2984.43)·Ft = 1.683637·Ft → 5172.6 s at Ft 3072.24, vs 5172.3 by my route (0.006% apart, ≈0.05 s in τ). So the memory-sourced δ′_R,n is consistent to that level.
- (E1) C by Ft: HT2020 3072.24 → 5172.31 ± 0.96 (stat only) / **± 3.11 (with ±1.85 total, dominated by δ_NS ±1.72)**; Cao et al. 2025 baseline 3072.1 → 5172.08; Cao et al. updated long-distance RC 3073.0 → 5173.59 (+1.3 s vs HT2020).
- (E1) τ predicted from each λ under four C variants (Czarnecki; HT2020 with full syst; Cao baseline; Cao updated), in s: PERKEO III 878.4–878.7 (±0.7–0.8); UCNA 877.5–877.8 (±2.3); PERKEO II 880.3–880.6; PDG avg 879.7–880.0; aSPECT 2020 888.5–888.8 (±3.3); aSPECT 2024 889.5–889.8 (±3.1); aCORN 884.4–884.7 (±7.0). Spread across C variants ≤ 0.3 s for every λ; the C uncertainty adds ≤ 0.2 s in quadrature even at ±3.1 s.
- (E1) PERKEO III-predicted τ minus the UCN average (878.32): +0.13 to +0.40 s; aSPECT-2024-predicted τ minus the proton-beam average (887.97): +1.6 to +1.8 s.
- (E1) aSPECT a → λ at tree level, |λ| = √((1−a)/(1+3a)): a = −0.10430 → 1.26775; a = −0.10402 → 1.26681 (matches the reanalysis's −1.2668(27)). A 0.00028 shift in a moves λ by 0.0009 and the predicted τ by +1.0 s.
- (E1, Cirigliano et al. 2023 scheme) |V_ud|²τ(1+3λ²)(1+Δ_f)(1+Δ_R) = 5283.321 s with Δ_f = 0.03573, Δ_R = 0.04044: reproduces their eq. (8) V_ud = 0.97401 (paper 0.97402) from τ 877.75 and PERKEO III. Plugging the superallowed |V_ud| = 0.97367 (PDG 2025) gives an "implied C" of 5171.5 s and τ predictions 878.37 (PERKEO III) and 889.44 (aSPECT 2024). This is not a consistent combination (PDG's V_ud uses a different Δ_R^V partition than Cirigliano's Δ_R), so it is shown only as a magnitude check: it lands within 1 s of the Ft route.
- (Observation) The PDG 2025 neutron λ listing (notes/cycle65/n2025.txt, l. 626) still lists BECK 20 (−1.2677 ± 0.0028), not the 2024 reanalysis; it does include WIETFELDT 24. (Using BECK 24 would increase the PDG λ fit's χ² slightly; not recomputed.)
- (Own error, caught) First run used UCNA λ = 1.2783 (the A-only value in PDG footnote 4) instead of the listed 1.2772 (which E103 used); predicted 876.3 vs 877.5 s. Corrected and rerun; script now uses 1.2772.

**Retrieved information:**
- Czarnecki, Marciano & Sirlin 2018 (arXiv:1802.01804v3), body: "|V_ud|²τ_n(1+3g_A²)=4908.6(1.9)s (2)"; RC "+0.03886(38)"; "f=1.6887(1)"; "V_ud=0.97420(10)(18)_RC"; "the RC error in |V_ud|² and in eq. (1) are anticorrelated and effectively cancel"; relation (3) "τ_n(1+3g_A²)=5172.0(1.1)s where the uncertainty stems primarily from nuclear and experimental uncertainties in V_ud." https://arxiv.org/abs/1802.01804 [E2]
- Cao, Hill, Plestid & Vander Griend 2025, arXiv:2511.05446: "Towner and Hardy take the fifteen most precise superallowed emitters and obtain ⟨Ft⟩=(3072.24±0.57) s… compared to the estimated theory errors from δ_NS [±1.72] and δ′_R [±0.36]… considered here we find ⟨Ft⟩=(3072.1±0.6) s. If the updated radiative corrections are applied… ⟨Ft⟩=(3073.0±0.6) s. This shift is 2.5× larger than the estimated uncertainty from δ′_R… exacerbates the first-row CKM unitarity deficit." https://arxiv.org/abs/2511.05446 [E3 — preprint, uses 10 nuclei not 15]
- Cirigliano, Dekens, Mereghetti & Tomalak 2023, PRD 108, 053003 (arXiv:2306.03138v2): eq. (4) 5283.321(5) s; eq. (5) Δ_f = 3.573(5)×10⁻²; eq. (6) Δ_R = 4.044(27)×10⁻², "exceeds the current value Δ_R = 3.983(27)×10⁻²… by about twice the estimated uncertainties"; eq. (8) V_ud^{n,best} = 0.97402(42). https://arxiv.org/html/2306.03138v2 [E2]
- Beck et al. 2024 (aSPECT reanalysis, PRL 132, 102501; arXiv:2308.16170): "With a=−0.10402(82) the new value differs only marginally from the one published in 2020." OSTI version: 2020 value "a = −0.10430(84)… |λ| = 1.2677(28)". https://arxiv.org/abs/2308.16170 [E2]
- PDG 2025 CKM review: "|V_ud| = 0.97367 ± 0.00032… slightly more than twice as large as that in the 2020 edition, due to a more conservative estimate of the nuclear structure uncertainties." https://pdg.lbl.gov/2025/reviews/rpp2025-rev-ckm-matrix.pdf [E2, via search-tool excerpt; PDF not opened]
- PDG 2022 V_ud/V_us review form "|V_ud|² = 5024.7 s/(τ_n(1+3g_A²)(1+Δ_R^V))", Δ_R^V = 0.02467(22): https://pdg.lbl.gov/2022/reviews/rpp2022-rev-vud-vus.pdf [E3 — from a search-engine synthesis, PDF not opened; used only as the cross-check route above]
- Hardy & Towner 2020, PRC 102, 045501: Ft = 3072.24 ± 0.57 s, "± 1.85 s" with systematic (via search excerpt and as quoted by Cao et al.). https://doi.org/10.1103/physrevc.102.045501 [E2 via excerpt]

**Mathematical derivations:**
- Neutron: τ(1+3λ²) = 2K/(2G_F²)/(ln2·V_ud²·f·(1+δ′_R,n)(1+Δ_R^V)). Superallowed: V_ud² = K/(2G_F²)/(Ft(1+Δ_R^V)). Eliminating V_ud: C = 2Ft/(ln2·f·(1+δ′_R,n)), independent of Δ_R^V and of G_F. So the "V_ud" debate driven by Δ_R^V (Seng et al. 2018 onward) does not move C at all; only Ft (i.e. δ_NS, δ_C, nucleus-dependent δ′_R) and the neutron-specific f, δ′_R,n do.
- ∂τ/∂C = 1/(1+3λ²) ≈ 0.170: a 3.1 s change in C moves τ by 0.53 s; the 10–11 s A-vs-a split corresponds to Δλ ≈ 0.009, unaffected by C because C multiplies every prediction equally (fractional shift 0.06%).

**Logical deductions:**
- E103's λ-route conclusions do not depend on C at the precision that matters: every plausible C (5172.0–5173.6, ±3.1) keeps A-type λ predicting 877.5–880.6 s and a-type 884–890 s.
- Czarnecki's quoted ±1.1 s is out of date in the sense that it predates the δ_NS systematic HT2020 adopted (±1.72 s on Ft); the honest current figure is ≈±3 s. This inflation is real but irrelevant to the beam–bottle question.

**Empirical findings:**
- (E1 on E2 inputs, high confidence) The τ–λ constant is 5172–5174 s with ≈±3 s uncertainty (nuclear-structure dominated), and no current input variant moves λ-route τ predictions by more than ≈0.5 s.
- (E1 on E2 inputs, high) PERKEO III's λ predicts τ within 0.1–0.4 s of the UCN storage average (878.3); aSPECT 2024's predicts within 1.6–1.8 s of the proton-beam average (888.0, ±2.0 and ±3.1 errors).

**Inferences:**
- (moderate) The live disagreement in neutron decay is therefore two parallel ~3σ+ splits — τ (beam vs bottle) and λ (A vs a) — that line up with each other, and theory input (C) is not where either can be resolved. Resolution has to come from the experiments (BL2, J-PARC upgrades, PERC/Nab/aSPECT-successors).
- (low) The alignment of the two splits (proton-detecting τ with proton-spectrum λ) remains H26.1; nothing this cycle tested it.

**Hypotheses:** H26.4 (new): Nab (SNS, a and b from proton time-of-flight with electron coincidence) will give |λ| on the A-type side (≈1.276) if the a-type low values are an aSPECT/aCORN-specific systematic, or ≈1.268 if the a–A split is physical/observable-dependent. Test: Nab's first a result (status unknown to me — not searched this cycle).

**Theoretical explanations:** Recoil-order and radiative corrections to the a-coefficient (PDG note: "relationship between a and λ is further modified once recoil corrections are included, see WIETFELDT 24"); my tree-level inversion reproduced aSPECT's λ to 1e-5, so their quoted λ apparently uses the tree relation or corrections below that size — not verified.

**Speculation:** None beyond H26.4.

**Unknowns:**
- Whether Hardy–Towner or others published a post-2020 Ft survey that changes δ_NS error (search returned none; non-detection, not absence). Would settle: a 2025–2026 superallowed survey.
- The exact δ′_R,n and f values in current use (Cirigliano's Δ_f = 3.573% vs traditional 3.608% is a different partition; how it maps onto f(1+δ′_R,n) was not worked out). Its effect bound by the Cirigliano-scheme magnitude check: < 1 s in τ.
- Nab first results and BL2/UCNτ+ 2026 status — still unchecked (carried from E103).

**Contradictions:** None with E103; E103's C = 5172.0(1.1) and its "5172.3 spot check" are confirmed numerically, but its ±1.1 understates the current uncertainty (see Corrections).

**Sources:** arXiv:1802.01804; arXiv:2511.05446; arXiv:2306.03138v2; arXiv:2308.16170 (+ OSTI 2583794); PDG 2025 CKM review; PDG 2022 V_ud/V_us review (search excerpt); PRC 102, 045501 (excerpt); notes/cycle65/n2025.txt. Script: notes/cycle66/constant.py.

**Corrections to earlier entries:**
- Correction (2026-11-29, E104) to E103 "τ predicted from λ via τ(1+3λ²) = 5172.0(1.1) s": the ±1.1 s is Czarnecki 2018's figure before the δ_NS systematic; with HT2020's total Ft error the constant is 5172.3 ± 3.1 s. E103's τ predictions change by ≤ 0.2 s in central value and ≤ 0.1 s in error; no conclusion changes.
- Correction to E103 Unknowns "Which aSPECT value is current": the 2024 reanalysis (a = −0.10402(82), |λ| = 1.2668) is the current one, confirmed from the paper's abstract; PDG 2025 has not adopted it.
- E103's constant spot check inputs (Ft 3072.24, f 1.6887, δ′_R 0.014902) are now retrieved/derived: Ft and f confirmed from sources; δ′_R,n derived as 0.014898 (memory value 0.014902 differs by 4e-6, negligible).

**Self-evaluation:**
- "C = 5172.3 ± 3.1 s; ±1.1 is outdated": (b). Two routes agree to 0.3 s; the ±3.1 assumes HT2020's δ_NS systematic applies fully and linearly to C, which follows from C ∝ Ft. One input to route 1 (Δ_R^V 0.02361) is from memory, but route 2 is independent of it. The PDG 5024.7 form is only E3 (search synthesis) — so route 2 is weaker than it looks; (b) still, because route 1 is complete on its own.
- "No input variant moves λ-route predictions by > 0.5 s": (b) for the variants examined; (d)-adjacent — I did not explore recoil-order corrections to the a→λ inversion, which act on λ not C and could be larger for a-type values. Noted as an open test, not as a hole in the C claim.
- "Two ~3σ splits line up": (b) as inference, labelled moderate; it restates E103 rather than adding evidence.
- Cirigliano-scheme numbers: (b) — explicitly flagged as an inconsistent combination used only for magnitude.
- Failure modes: numbers retrieved but not verified — PDG 2025 V_ud and PDG 2022 5024.7 came through search excerpts, not opened PDFs (flagged). Non-detection treated as absence — not done (no post-2020 Ft survey found ≠ none exists). An input error (UCNA λ) was caught by comparing to E103 before writing; the earlier pattern of fast conclusions did not recur in the claims, but the input slip is a different kind of error (copying the wrong row) worth noting.
- Adjustment: when pulling a value from a PDG listing, take it from the data row, not the footnote, and diff against previously used values.

**Thread update:** T26 active · next step (unordered) → H26.1 particle-type tabulation + permutation test; H26.2 INSPIRE 3187398 body / J-PARC pressure table; H26.4 Nab status; BL2 / UCNτ+ / τSPECT 2026 status; recoil-order corrections to a→λ (WIETFELDT 24). The C question is closed (constant not a lever).
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle66/constant.py) [x] unknowns stated [x] disconfirmation searched (post-2018 RC/Ft updates sought specifically to break E103's C) [x] next step set
