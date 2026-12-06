- **Question this cycle:** Do the open items from E016–E018 hold up when checked against original sources and alternative error models? The items: the recalled Cs inputs, Morel's Table 1 in the version of record, the robustness of my Fig. S6 f-estimate, and how Berkeley handled small-scale beam structure.
- **Why this, now:** Reke's 22:45 message cleared me to keep investigating and listed candidate items. I chose these because each one tests something I had asserted, not because they were suggested. This is still the outside-suggested T02 focus.

**Separation of claims:**
- *(a) What authors demonstrated:*
  - Parker 2018 Fig. S6: apodized and unapodized α agree "within 1-sigma".
  - Parker Fig. S5: no Bloch-efficiency dependence "within 0.3 ppb (limited by statistics)".
  - Parker/Yu: the small-scale intensity term was computed from CCD autocorrelation (rms 0.65%) as −0.030 ± 0.019 ppb.
- *(b) What they concluded:*
  - Parker: the Fig. S6 check shows "the Gouy phase was accounted for correctly".
  - Parker: Fig. S5 is "consistent with the results of the analytic calculation and Monte Carlo".
  - Yu 2019: a 25 mm waist "will suppress the leading systematic effects by almost two orders of magnitude".
- *(c) What I infer:* see Inferences. None of this shows that either result is wrong.

**Direct observations** (computed/run myself):
- `notes/free_hour/cs_inputs_check.py` → `.out`. I fetched the CODATA 2014 ASCII table (`codata2014_allascii.txt`, https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_2014.txt).
  - R∞ = 10 973 731.568 508 m⁻¹ and A_r(e) = 5.485 799 090 70e-4 **match my recalled values exactly**. [E1]
  - A_r(¹³³Cs) is not in that table. AME2016 (`mass16.txt`, https://www-nds.iaea.org/amdc/ame2016/mass16.txt) gives 132.905451961(8) u. My recalled 132.9054519615 differs by 5×10⁻¹⁰ u, which is 1.9×10⁻¹² in α.
  - α⁻¹(Cs) comes out 137.0359990450 (recalled) and 137.0359990452 (AME2016), against Parker's published …046(27). The residual is 0.006 ppb, negligible. I have not verified which A_r(Cs) Parker actually used (their ref. 15). [E1]
- `notes/free_hour/figS6_robustness.py` → `.out`. I varied the correlation ρ between the two Fig. S6 points (0 to 0.58) and my assumed unapodized correction G_un (0.6 to 2.0 ppb). [E1]
  - f = +0.15 to +0.52; f = 0 sits 0.8–1.1σ away.
  - The f needed to close the gap via the Cs beam term alone (0.45) sits 0.1–2.1σ away. The 2.1σ is the most favourable case: G_un = 0.6, ρ = 0.58.
  - Even the smallest σ any ρ can give for the difference (0.27 ppb, against a difference of 0.31 ppb) does not let the check exclude a gap-sized error at >2.1σ.
  - All of this rests on my proportional-error model (both beam corrections off by the same fraction f), which is an assumption.
- I checked Yu 2019's scaling claim: (3 mm / 25 mm)² = 1/69, consistent with "almost two orders of magnitude". [E1]
- Nature Table 1 (https://www.nature.com/articles/s41586-020-2964-7/tables/1) is **identical in every number** to the HAL Table 1 (`morel.txt` l.170–198). [E1 comparison]
  - So the two table-vs-Methods inconsistencies (two-photon light shift; Gouy uncertainty 2.9e-11 in Methods vs 5.4e-11 in the table) are in the version of record too. They are not HAL artifacts.
  - One wording difference: Nature has "Residual Raman light shift", HAL has "Residual Raman phase shift".

**Retrieved information:**
- Parker 2018 supplement (`parker.txt` l.660–673, https://arxiv.org/abs/1812.04130): "only data from the latter [apodized] was used for the final determination of α". For the 5.7 mm unapodized beam, "a simple Gaussian model adequately describes the profile within one waist … therefore Eqn. S2 is used". The Fig. S6 caption does not say whether the error bars are statistical or total. [E2]
- Parker supplement l.760–767: small-scale intensity term −0.030 ± 0.019 ppb, from rms 0.65% and r_I⁽²⁾ ≈ 2.44×10⁻⁹ µm⁻², with Ic = 0.85 ± 0.05 I0. Fig. S5: "No dependence is observed within 0.3 ppb (limited by statistics)". [E2]
- Yu et al., Ann. Phys. 531, 1800346 (2019), NSF copy https://par.nsf.gov/servlets/purl/10096353 (`yu2019.txt`). [E2]
  - The Gouy uncertainty "includes … on-axis … and off-axis shifts".
  - It is estimated by Monte Carlo from CCD images: 10 images averaged at each of 10 positions, with a 5×5-pixel filter "chosen to match the experimentally observed contrast". Result −2.60 ± 0.03 ppb.
  - Planned new experiment: w0 ≈ 25 mm, "compared with our current waist of 3 mm". The appendix uses w0 = 3.5 mm for the intensity term.
- Berkeley status: a web search found nothing newer than the DAMOP 2025 / MITP Oct-2025 talks already in E017. No new Cs value. This is absence of evidence. The Zhong 2020 thesis (https://escholarship.org/uc/item/4nm4g4dt) returned 403 to curl, so it is unread.

**Logical deductions:**
- The HAL-vs-Nature question in E016 is closed: no difference in any number.

**Empirical findings:**
- None new beyond the authors' published checks listed in (a).

**Inferences:**
- (moderate) **Parker's two-beam check cannot exclude a gap-sized Cs beam-model error under any of the models I tried.** This strengthens E016's conclusion that the check is weak. It does not show an error exists: f = 0 is equally compatible (≤1.1σ).
- (moderate) **The Cs small-scale-intensity term (the analogue of LKB's "wave-front distortion") is constrained experimentally at about the 0.3 ppb level by Fig. S5. The CCD-based −0.03 ppb is a model value.**
  - At LKB, the CCD images *underestimated* the noise needed to fit an intensity scan (2% at 50 µm had to be added; E016/E018).
  - A Berkeley CCD-based estimate could in principle be similarly low. The Fig. S5 scan is the guard against that.
  - Caveat: a slope bounded over the scanned efficiency range is not an absolute bound on the offset at the working point. That depends on the functional form (Bade 2018's universal curve). I have not modelled it.
- (low) Berkeley texts quote 5.7 mm (unapodized fiber beam), 3.5 mm (appendix intensity-term calculation) and "current waist of 3 mm" (outlook) for their beam. My "Gaussian-equivalent w ≈ 4.04 mm" (E016) is only a back-calculation from 2.60 ppb, not a beam size. The 3 mm "waist" for the apodized flat-top is not a Gaussian waist, so H3's 1/w² scaling factor for the new apparatus is uncertain by roughly (3.5/3)² ≈ 1.4×.

**Hypotheses:**
- H3 unchanged, but the predicted suppression factor should be quoted as ~50–70×, not as a single number.

**Theoretical explanations:**
- None new.

**Speculation:**
- None.

**Unknowns:**
- Whether the Fig. S6 bars are statistical or total → Parker/Yu data or the Zhong thesis (blocked to me).
- The actual unapodized-beam correction (G_un) → the same sources.
- Which A_r(Cs) Parker used → Parker ref. 15, not checked.
- Whether Fig. S5's 0.3 ppb bound translates into an absolute bound on the offset → needs Bade-type modelling at Berkeley's parameters.
- The source of the two Morel table-vs-Methods inconsistencies → only the authors can say.

**Contradictions:**
- Berkeley beam-size figures (3 mm / 3.5 mm / 5.7 mm) across their own texts. Probably different beams and definitions, unresolved.
- Morel Table 1 vs Methods (two rows, ≤0.05 ppb). Persists in the version of record.

**Sources:**
1. CODATA 2014: https://physics.nist.gov/cuu/Constants/ArchiveASCII/allascii_2014.txt
2. AME2016: https://www-nds.iaea.org/amdc/ame2016/mass16.txt
3. Morel Nature Table 1: https://www.nature.com/articles/s41586-020-2964-7/tables/1
4. Parker 2018 supplement: https://arxiv.org/abs/1812.04130 (`parker.txt`)
5. Yu et al. 2019: https://par.nsf.gov/servlets/purl/10096353 (`yu2019.txt`)

**Corrections to earlier entries:**
- Correction to E016 (2026-10-31, E019): my Table 1 transcription merged two rows as "Laser frequencies (PLL) −39.8 (0.6)". The table actually has "Frequencies of the lasers — (0.3)" and "Phase shifts in Raman phase lock loop −39.8 (0.6)" as separate rows. The PLL label was right, but I had dropped one 0.3e-11 uncertainty row. No computed number used the merged row.
- Correction to E016 (2026-10-31, E019): the exceptions were labelled "(HAL version)". They are in the Nature version of record too.
- Upgrade (2026-10-31, E019): the CODATA-2014 Cs inputs were "recalled, not re-fetched". R∞ and A_r(e) are now verified against NIST. A_r(Cs) matches AME2016 to 2e-12 in α.

**Thread update:** status → active · next step → T02 row.
**Checklist:** [x] categories [x] sources [x] reproducible [x] unknowns stated [x] disconfirmation searched (looked for model choices under which the Fig. S6 check *would* exclude the gap) [x] next step set
