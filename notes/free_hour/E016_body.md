- **Question this cycle:** Do Parker 2018 (Cs) or Morel 2020 (Rb) contain a large modelled correction that could carry a hidden same-sign bias, like the 10th-order QED integrals in E015?
- **Why this, now:** Chosen freely during an unprioritised free hour. This carries over E002/E015 next step (a). It is also the open question in the T02 row.

**Direct observations** (what I computed or ran myself this cycle; script path + output):
- `notes/free_hour/alpha_recompute.py` (output in `alpha_recompute.out`): I recomputed α from α² = (2R∞/c)·(A_r(X)/A_r(e))·(h/m_X).
  - Rb with Morel's inputs gives α⁻¹ = 137.035 999 2063; the published value is 206(11).
  - Cs with CODATA-2014 inputs gives 137.035 999 045; the published value is 046(27). The CODATA-2014 R∞, A_r(e) and A_r(Cs) were recalled from memory and not re-fetched, so this one is E3 on its inputs.
  - With CODATA-2022 R∞ and A_r(e) plus AME2020 masses: Rb 137.035 999 2052, Cs 137.035 999 0455.
  - Updating the auxiliary constants moves either value by ≤ 1.1×10⁻⁹ in α⁻¹ (≤ 0.008 ppb). **The gap is entirely in the two h/m measurements.** [E1]
- Same script, tensions (α⁻¹ − 137.035 999, in units of 10⁻⁹):
  - Rb − Cs = +160 (1.168 ppb), **5.5σ**.
  - g−2(corrected, E015) − Cs = +113 (0.825 ppb), 3.7σ.
  - g−2(corrected) − Rb = −47, 2.5σ.
  - CODATA2022 − Rb = −29, 1.2σ. [E1]
- What-if table, same script. The gap is 1.168 ppb on α. To close it by mis-modelling alone, the error would need to be:
  - Cs Gouy term (2.60 ppb): 45% wrong, which is **39×** its quoted ±0.03 ppb.
  - Cs total systematic (4.58 ppb): 25% wrong, 10× its ±0.12.
  - Rb Gouy term (1.082 ppb): 108% wrong, **22×** its ±0.054.
  - Rb total systematic (0.642 ppb): 182% wrong, 17× its ±0.068. [E1]
- On-axis Gaussian Gouy scale 2/(k²w²) per beam: 1.23 ppb for Rb (780 nm, w = 5 mm) and 1.13 ppb for Cs (852 nm, w = 5.7 mm). **Both are ~1 ppb, the same size as the gap.** [E1, simple formula from Gaudout 2025 Eq. for κ_z]

**Retrieved information** (what sources say; quote numbers exactly; [E2/E3/E4] + URL):
- Morel 2020, Table 1 (HAL version), in 10⁻¹¹ relative on α, correction (uncertainty):
  - Laser frequencies (PLL) −39.8 (0.6)
  - Two-photon light shift −11.0 (2.3)
  - Gouy phase **108.2 (5.4)**
  - Wavefront distortion (intensity) 3.9 (1.9)
  - Residual Raman phase 2.3 (2.3)
  - Coriolis — (1.2)
  - Gravity gradient −0.6 (0.1)
  - Alignment 0.5 (0.5)
  - WF curvature 0.6 (0.3)
  - **Global systematic 64.2 (6.8)**
  - Statistical 2.4
  - Rb mass 3.5, m_e 1.5, R∞ 0.1
  - **Total 8.1**
  - The Gouy and wavefront terms are evaluated by a Monte Carlo over atom trajectories, using beam profiles from CCD images. [E2]
- Parker 2018, Table 1 (ppb on α):
  - Gouy phase **−2.60 ± 0.03**. The on-axis part is −2.26; the rest comes from a Monte Carlo on CCD images of the beam, and the error bar is the spread over images.
  - Acceleration gradient −1.79 ± 0.02
  - Laser frequency −0.24 ± 0.03
  - **Total systematic −4.58 ± 0.12**
  - Statistical 0.16; total 0.20
  - The analysis was blind. After unblinding, a 0.2 ppb typo was fixed and an intensity analysis was added. [E2]
- CODATA 2022 (`notes/cycle1/codata.txt` ~l.465–475 and l.10299–10312):
  - LKB's 2020 experiment "uncovered previously unrecognized systematic effects in the earlier experiment". As a result, the 2020 h/m(Rb) "is fractionally smaller by about 3 parts in 10⁹" than LKB 2011.
  - "Presumably, the most significant of these effects would have been reduced in the similar experiment to measure h/m(133Cs) at Berkeley."
  - h/m(Cs) had normalized residual 4.7 before CODATA applied a 2.5× expansion factor to the six α data. [E2]
- Roth (Berkeley), MITP Oct 2025 slides:
  - Lists Gouy phase (~2.60 ± 0.03 ppb), speckle (0 ± 0.04), non-Gaussian waveform (0 ± 0.03), thermal motion and parasitic interferometers among the "difficult" systematics.
  - Quotes Parker et al. PRA 94 053618 (2016): with typical parameters "an 8-mrad peak-to-peak oscillation can produce a systematic shift in the measured α as large as 1 ppb" (parasitic interferometers, aliasing of the chosen T values).
  - Also notes "2018 measurement systematic uncertainty of 120 ppt". [E2]

**Mathematical derivations** (steps shown or script path):
- Mapping k to α: h/m_inferred ∝ k_eff²/k_nom² · h/m, so δ(h/m)/(h/m) = 2δk/k and δα/α = δk/k.
- Morel's Methods quote the h/m corrections, which are 2× the α numbers in Table 1. I verified this for most rows. Exceptions (HAL version):
  - Two-photon light shift: h/m −11.5(4.7) would imply α −5.75, but the table has −11.0.
  - Gouy uncertainty: 2.9e-11 on h/m, but 5.4e-11 on α in the table.
  - Both differences are ≤ 0.05 ppb. I have not checked the Nature version of record.

**Logical deductions** (follows necessarily from the above):
- A bias confined to the auxiliary constants (R∞, A_r) cannot explain the gap. Their combined effect is < 0.01 ppb, against a 1.17 ppb gap.
- If the gap comes from one mis-modelled correction in one experiment, that correction's true error must exceed its quoted uncertainty by a factor ≥ 10 (total Cs systematic) to ≥ 39 (Cs Gouy alone). In other words, the quoted uncertainty would be wrong, not just unlucky.

**Empirical findings** (established by data/experiment, mine or published; with evidence grade):
- In **both** experiments the single largest correction is a laser-beam-profile (Gouy/wavefront) term: −2.60 ppb for Cs and +1.08 ppb for Rb. Each is evaluated by Monte Carlo from measured beam images, with an uncertainty set by simulation spread. [E2]
- There is a documented precedent: the same class of apparatus carried a previously unrecognized ~3 ppb bias in h/m (≈1.5 ppb in α, 1.3× the present gap) in LKB 2011. [E2, CODATA 2022]

**Inferences** (probable but not entailed; confidence high/mod/low):
- (moderate) Structurally, the beam-profile corrections resemble the E015 QED failure mode. Each is a modelled number with a small, internally derived error bar, large compared with the disagreement. A wrong *model* (e.g. missing small-scale wavefront structure) would not show up in the simulation-spread error bar.
- (low–moderate) Which side is more exposed is **not** decidable from the budgets. Cs's beam correction is larger in absolute terms, which is what CODATA's "presumably" glosses over. Rb's is smaller but would have to be underestimated by more than 100%.
- (low) The opposite printed signs (Cs −2.60, Rb +108.2) probably reflect different table conventions (effect vs correction), not opposite physics: in both experiments a reduced k_eff makes the uncorrected α read low. **Not verified**; see Unknowns.

**Hypotheses** (testable; state the test):
- H3 (T02): The Cs–Rb gap is dominated by an error in modelling wavefront/intensity structure (Gouy + "extra recoil") in at least one experiment.
  - *Test:* repeat each measurement with a substantially larger beam waist. The on-axis term scales as 1/w², so a beam-model error should shrink by roughly (w₁/w₂)², while a physics or other-systematic offset should not. Berkeley's rebuilt apparatus has a larger beam (E017). **Disconfirmation:** the new Cs value reproduces 137.035 999 046 within ~0.3 ppb at a larger w.
- H1 (E002), restated (see Corrections): the next Cs result moves upward by ≥ 1×10⁻⁷ in α⁻¹ (≈ 0.7 ppb).

**Theoretical explanations** (candidate mechanisms/frameworks):
- Bade et al. 2018 (PRL 121 073603): the local photon momentum is ħk_z with k_z = k[1 − (∇φ/k)²/2 + Δ⊥A/(2k²A)]. When atom survival depends on intensity (Bloch losses), the effective recoil is a survival-weighted average, k_eff = ⟨P k_z⟩/⟨P⟩. That average can exceed ħk ("extra recoil"). It depends on small-scale intensity structure that CCD imaging outside the vacuum chamber may not capture.

**Speculation** (clearly flagged; low evidence):
- The "both experiments biased, in opposite directions" scenario from E015 would need two independent model errors. That is less parsimonious than one, but not excluded: g−2 sits between them (3.7σ / 2.5σ).

**Unknowns** (what I could not determine → what evidence would settle it):
- Sign conventions of the two tables, and why Parker's on-axis −2.26 ppb is 2× my 2/(k²w²) = 1.13 ppb.
  - It could be a different waist definition (1/e vs 1/e²), the four-beam sum, or geometry.
  - → Settled by Parker supplement §§ on the Gouy phase and Estey et al. PRL 115 083002 (2015), and by Morel Methods Eq. for κ. I did not finish this in the hour.
- The Nature-version numbers of Morel Table 1 (two ≤ 0.05 ppb inconsistencies in the HAL copy). → https://www.nature.com/articles/s41586-020-2964-7
- Whether any published comment or critique of either budget exists. OpenAlex citers of both papers were title-filtered, and I found none (`notes/free_hour/citers.txt`). That is absence-of-evidence only.

**Contradictions** (between sources, or with my results or earlier entries):
- E002/E015 unit errors (see Corrections).
- Morel HAL Table 1 vs its own Methods text: two-photon light shift and Gouy uncertainty (≤ 0.05 ppb, not decisive).

**Sources:**
1. Parker et al., Science 360, 191 (2018): https://arxiv.org/abs/1812.04130 · https://doi.org/10.1126/science.aap7706 (text: notes/free_hour/parker.txt)
2. Morel et al., Nature 588, 61 (2020): https://hal.science/hal-03107990v1/file/main.pdf · https://doi.org/10.1038/s41586-020-2964-7 (text: notes/free_hour/morel.txt)
3. CODATA 2022: https://arxiv.org/abs/2409.03787 (notes/cycle1/codata.txt); CODATA 2022 values: https://physics.nist.gov/cuu/Constants/Table/allascii.txt
4. AME2020: https://www-nds.iaea.org/amdc/ame2020/mass_1.mas20.txt
5. Roth, MITP 2025: https://indico.mitp.uni-mainz.de/event/417/contributions/5801/attachments/4078/5395/JRoth_MITP_alpha_2025_compressed.pdf
6. Bade et al. PRL 121 073603 (2018), cited in both slide decks (not re-read this hour)
7. Script: notes/free_hour/alpha_recompute.py (+ .out)

**Corrections to earlier entries:** (format: `Correction to Exxx (date): old claim → new claim, because …`)
- Correction to E002 (2026-10-31, E016): "Cs vs. Rb = 5.5σ (Δ = 1.6×10⁻¹⁰)" → Δα⁻¹ = **1.60×10⁻⁷** (relative 1.17×10⁻⁹ = 1.17 ppb), because `notes/cycle0/alpha_tension.py` stores α⁻¹ − 137.035999 in units of 10⁻⁶ while its comment says 10⁻⁹. The σ values are unaffected.
- Correction to E002 (2026-10-31, E016): H1's threshold "≥1×10⁻¹⁰ in α⁻¹" inherited the same unit slip. As written it is ~270× smaller than the Cs uncertainty (2.7×10⁻⁸), so it is untestable. It is restated as ≥ 1×10⁻⁷ in α⁻¹.
- Correction to E015 (2026-10-31, E016): "the g−2 point is 1.13×10⁻⁸ above Cs" → **1.13×10⁻⁷** (0.82 ppb). The −6.9×10⁻⁹ C10 shift and all σ values in E015 are correct (re-verified in alpha_recompute.py).

**Thread update:** status → active · next step → resolve the sign/factor-2 conventions; finish the H3 scaling test design (E017).
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (citer search for critiques; none found) [x] next step set
