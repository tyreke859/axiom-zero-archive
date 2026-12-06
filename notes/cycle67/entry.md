- **Date:** 2026-11-29 (Sun) ~7:54–8:20 PM PST · **Cycle:** 67 · **Threads:** T26
- **Question this cycle:** (1) H26.1 — does the particle a measurement detects (decay proton vs decay electron) predict which side of the neutron-decay splits it lands on, once every independent in-beam τ experiment is tabulated? (2) H26.4 — has Nab published a? (3) What exactly moved aCORN's λ between HASSAN 21 and WIETFELDT 24 (the "recoil-order a→λ" item left open in E104)?
- **Why this, now:** H26.1 was a pattern I noticed after seeing E103's numbers and flagged as possibly a neat-looking coincidence; testing it is the way to stop carrying it. The aCORN question came up while doing so: the PDG listing showed one experiment's λ had moved by more than the gap under study.

**Direct observations** (notes/cycle67/h261.py; PDG 2026 listing saved as notes/cycle67/n2026.txt; aCORN 2024 paper as notes/cycle67/acorn24.txt):
- (Observation) PDG 2026 neutron listing (created 6/1/2026) τ average: "878.3 ± 0.4 OUR AVERAGE Error includes scale factor of 1.8", now using MUSEDINOVIC 25 (877.82 ± 0.22 +0.20/−0.17 s), which supersedes GONZALEZ 21; ideogram χ² 19.7, CL 0.0031, SEREBROV 18 contributing 11.7. The λ listing is unchanged from 2025: "−1.2753 ± 0.0013 OUR AVERAGE … scale factor of 2.7", still with BECK 20 (not the 2024 aSPECT reanalysis) and WIETFELDT 24. J-PARC's lifetime does not appear in the 2026 τ table at all (neither used nor in the "not used" list).
- (E1) In-beam / decay-product τ experiments grouped by detected particle (stat ⊕ syst): protons — SPIVAK 88 891 ± 9, BYRNE 96 889.2 ± 4.8, YUE 13 887.7 ± 2.2 → weighted mean **888.1 ± 2.0 s**; electrons — LAST 88 876 ± 21.5, KOSSAKOWSKI 89 878 ± 30.4, J-PARC 24 877.2 ± 4.2 → **877.2 ± 4.1 s**. Difference 10.9 ± 4.5 s (2.41σ). Proton group − bottle average (878.3 ± 0.4): +9.8 ± 2.0 (4.8σ); electron group − bottle: −1.1 ± 4.1 (−0.3σ).
- (E1) Exact permutation of the p/e labels (C(6,3) = 20 arrangements), statistic = z of the group difference: observed arrangement is the most extreme, P(z ≥ obs) = 0.050, two-sided 0.10. 0.05 is the floor this test can reach, so it cannot be more decisive than this with these six experiments.
- (E1) Leave-one-out: dropping any single experiment leaves 2.1–2.4σ, except dropping J-PARC 24 → 11.5 ± 17.7 s (0.65σ). The whole contrast is J-PARC vs the proton-counting beams.
- (E1) λ groups: A-asymmetry (PERKEO III 19, UCNA 18, PERKEO II 13) 1.27612 ± 0.00048 (χ² 2.1/2); a-correlation (aSPECT 20 + aCORN 24) 1.26831 ± 0.00254; gap 0.0078 ± 0.0026 (3.02σ), reproducing E103's 3.0σ. With aSPECT 2024 (1.2668): 3.30σ. With aCORN's superseded HASSAN 21 value (1.2796): 2.47σ.
- (E1) Tree-level inversion |λ| = √((1−a)/(1+3a)): aCORN's 2024 spectrum-averaged a = −0.10779 read as a0 gives λ = −1.2795 (a = −0.10785 → −1.2797), i.e. HASSAN 21's −1.2796 to 1e-4; a0(λ = −1.2712) = −0.10533 (paper: −0.1053). The measured a and a0 differ by 2.34%. dλ/da0 ≈ 3.36 at λ ≈ −1.27, so a 0.0025 difference in a ↔ 0.0084 in λ.
- (E1, order-of-magnitude check, independent of the paper's calculation) Recoil-order terms are O(E/M_N) ≈ 0.5 MeV/939 MeV ≈ 5×10⁻⁴, multiplied by the weak-magnetism factor (μ_p − μ_n ≈ 4.7) → ~2.5×10⁻³ in absolute a. That is the size of the observed a − a0 difference (0.0025). Because a itself is small (≈ −0.105), a correction that is "first recoil order" in absolute terms is 2–3% relative, and λ is ~3× more sensitive. So the size of the shift is plausible from first principles; the sign was not checked.

**Retrieved information:**
- Wietfeldt et al. 2024, "Recoil-order and radiative corrections to the aCORN experiment", PRC 110, 015502 (NIST PDF https://tsapps.nist.gov/publication/get_pdf.cfm?pub_id=956316, opened) [E2]: "The corrected combined result is a = −0.10779 ± 0.00125 (stat) ± 0.00134 (sys), averaged over the full Fermi neutron beta spectrum. The corresponding corrected result for … λ … is λ = −1.2712 ± 0.0061, and the corresponding value of a0, useful for comparing to proton recoil measurements, is a0 = −0.1053 ± 0.0018." Body: "adding the recoil effect had a very small effect on the value of the a coefficient … but the resulting value of λ due to the combined radiative and recoil corrections shifts by 0.66% relative to that reported in Ref. [10]" (HASSAN 21); a "is a function of electron energy and depends in first recoil order on the weak magnetism form factor f2, while a0 does not. This distinction has often been disregarded in the previous literature"; "it is not meaningful to directly compare the aCORN result for a to a0 measured by the proton recoil spectrum experiments"; and on radiative corrections "both the sign and magnitude of the radiative correction to aCORN depends" on experimental details. Their Table I: Stratowa 78 −1.259(17), Byrne 02 −1.271(19), aSPECT 20 −1.2678(28), aCORN −1.2712(61); a-experiment average "λ = −1.2682 ± 0.0025", with "some tension" vs PDG 2022 −1.2754(13).
- PDG 2026 neutron listing https://pdg.lbl.gov/2026/listings/rpp2026-list-n.pdf (opened; citation "F. Takahashi et al. (Particle Data Group), Int. J. Mod. Phys. A 41, 2630011 (2026)") [E2]: MUSEDINOVIC 25 footnote "The new data alone yields a value of 877.96 ± 0.37 s. GONZALEZ 21 results are thus superseded."
- Detected particle of older beam experiments: Spivak, JETP 67, 1735 (1988) https://jetp.ras.ru/cgi-bin/dn/e_067_09_1735.pdf — abstract (opened in excerpt) concerns "the recoil-proton counting rate", τ = 891 ± 9 s [E2 via excerpt]; Last et al., PRL 60, 995 (1988) https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.60.995 — pulsed beam, β-electron spectrometer [E3: search synthesis, abstract not opened]; Kossakowski et al., Nucl. Phys. A 503 (1989) https://doi.org/10.1016/0375-9474(89)90246-7 — ³He TPC, electron tracks [E3: search synthesis]. Byrne 96 (Penning trap, proton counting) and YUE 13 (trapped protons) per PDG comments.
- Nab: no a value published. Nab collaboration, arXiv:2511.16678 (Nov 2025) describes detector upgrades "setting the stage for high precision physics data-taking"; a PRC paper reports the "First full Dalitz plot measurement" (https://journals.aps.org/prc/pdf/10.1103/ksmp-zxsl, not opened) [E3: abstract/search synthesis].
- BL2 (NIST beam): no new lifetime. PSI-workshop slides (https://indico.psi.ch/event/17167/contributions/57992/attachments/31505/62815/PSI%20beam%20lifetime%20few.pdf, excerpt): "BL2 ran from 2018 to 2020 … NIST reactor scientific operations are projected to resume in March 2026 … BL2 will run again for about one year" [E3]. Caylor et al., PRC 112, 065501 (Dec 2025), molecular-hydrogen detection in the beam experiment — conclusion that it is unlikely to explain the discrepancy comes from a search synthesis only [E4 until read].
- UCNτ+ and τSPECT: no lifetime result found (UCNτ+ preparing; τSPECT physics running at PSI in 2025) [E3/E4, search synthesis; non-detection].

**Mathematical derivations:**
- a0 ≡ (1−λ²)/(1+3λ²) ⇒ λ = −√((1−a0)/(1+3a0)); dλ/da0 = −2/((1+3a0)²·… ) evaluated numerically as 3.36 at λ = −1.27 (h261.py). Hence δλ = 3.36·δa0: the 2.3% (0.0025) a vs a0 difference ↔ 0.0084 in λ ↔ ≈ 11 s in predicted τ (∂τ/∂λ ≈ −2·C·3λ/(1+3λ²)² ≈ 1350 s per unit λ). So the a/a0 bookkeeping alone is worth about the entire beam–bottle gap in τ-equivalent terms.

**Logical deductions:**
- H26.1 for τ reduces to "J-PARC vs NIST": the older electron-detecting beams have 20–30 s errors and carry no weight. Particle type also cannot be separated from normalisation (NIST: absolute neutron-flux monitor; J-PARC: ³He in the TPC counted alongside electrons; Last: activation foils). A test that could isolate "detected particle" would need two beams that differ only in that.
- For λ, "proton detection" is not a clean category either: aSPECT counts protons only, aCORN needs e–p coincidence, Schumann 08 (proton asymmetry, λ −1.275 ± 0.016) is uninformatively coarse. The better-defined split remains the observable (A vs a), as E103 already said.
- aCORN's move to the a side is not a new measurement agreeing with aSPECT; it is the same data re-mapped with a correction that HASSAN 21 omitted. The aSPECT–aCORN agreement in λ is therefore conditional on the recoil-order/radiative treatment being right for both, and the a-group's internal consistency is weaker independent evidence than two agreeing experiments would normally be.

**Empirical findings:**
- (E1 on E2/E3 inputs, moderate) Detected particle predicts side among beam τ experiments only through J-PARC; P = 0.05 (floor) one-sided, 0.65σ without J-PARC. H26.1 is untestable rather than supported or refuted.
- (E1 on E2, high) aCORN's 2021→2024 λ change is exactly the a-vs-a0 mapping (reproduced to 1e-4).
- (E1 on E2, high) The A-vs-a λ gap is 3.0σ (3.3σ with aSPECT 2024), and would be 2.5σ under aCORN's old treatment.

**Inferences:**
- (moderate) The A-vs-a λ tension is sensitive to theory corrections applied to a at the level of the tension itself. If aSPECT's proton-spectrum analysis and aCORN's coincidence analysis both handle recoil/radiative terms correctly, the 3σ gap stands; a common-mode error in how a-type experiments map onto λ would move it. I have not identified any such error; the point is only that the lever exists for λ, unlike the constant C (E104).
- (low) The "proton-detecting" framing of H26.1 should be dropped in favour of "observable + normalisation"; it did not survive tabulation as a distinct, testable idea.

**Hypotheses:** H26.5 (new): The a-type λ values (aSPECT, aCORN) shift toward the A-type value when the radiative correction to the proton spectrum is computed with the newer treatments (Glück 2023, JHEP 09 (2023) 188; Seng 2024, PRC 109, 035501) rather than those the experiments used. Test: find whether aSPECT 2024 or any 2025–26 paper re-evaluated the proton-spectrum radiative correction with Glück 2023 and quote the shift in a.

**Theoretical explanations:** Weak magnetism (f2) enters the energy-dependent a(E_e) at first recoil order but not a0; experiments measuring the e–p angle (aCORN, Nab) measure a(E_e), proton-spectrum experiments (aSPECT) measure a0 to the same order (Wietfeldt 2024, quoted above).

**Speculation:** None.

**Unknowns:**
- Whether aSPECT's λ already includes the radiative treatment aCORN now uses (Wietfeldt: sign and magnitude are experiment-specific). Would settle: aSPECT 2020/2024 radiative-correction section.
- Sign of the recoil-order correction from first principles (only magnitude checked).
- Why J-PARC's τ is absent from the PDG 2026 table (pending publication status? editorial choice?). Would settle: the PDG encoder note or J-PARC's journal status.
- Nab first a; BL2 restart status after March 2026; UCNτ+ and τSPECT results — none found (non-detection).
- Content of Caylor et al. 2025 (H₂ in BL2) — not read.

**Contradictions:** None with E103/E104. E103 already used WIETFELDT 24 and reported 3.0σ; reproduced here.

**Sources:** pdg.lbl.gov/2026/listings/rpp2026-list-n.pdf; PRC 110, 015502 (NIST PDF); JETP 67, 1735; PRL 60, 995; NPA 503 (1989); arXiv:2511.16678; PSI 2025 slides (BL2). Script notes/cycle67/h261.py.

**Corrections to earlier entries:**
- Correction (2026-11-29, E105) to E104 "λ-route ... recoil-order corrections to a→λ (WIETFELDT 24)" listed as an open lever of unknown size: for aCORN it is known and large — 0.0084 in λ (≈11 s τ-equivalent), already applied in WIETFELDT 24 and in E103's numbers. E104's "C is not a lever" stands; the a→λ mapping is one.
- Note to E103 H26.1 and its self-evaluation (which flagged "proton-detecting vs electron-detecting" as a framing possibly chosen for neatness): tabulation shows the τ side of the pattern rests on one experiment; H26.1 is retired as untestable with current data.

**Self-evaluation:**
- "Particle type predicts side only via J-PARC; H26.1 untestable": (b). Leave-one-out shows it directly. Two of the six detection-type assignments (LAST 88, KOSSAKOWSKI 89) rest on search syntheses, not opened papers, but they have no weight in the result, so this doesn't matter here.
- "aCORN shift = a-vs-a0 mapping": (b). Reproduced numerically to 1e-4, and the paper says so in words.
- "A-vs-a gap is sensitive to corrections at its own size": (b) as stated, but with one thing to watch. The 0.0084 is aCORN-specific (coincidence geometry). I did not show that aSPECT's value is exposed to anything of similar size, so this inference is about a possible lever, not evidence of a bias. It should not be read as "the λ tension is probably theory".
- Order-of-magnitude recoil check: (b) for magnitude; sign not checked, and I stated that.
- Permutation P = 0.05: (b). I gave the floor explicitly, so the small n isn't hidden.
- Failure modes: non-detection treated as absence — avoided (Nab, BL2, UCNτ+ marked as not found). Numbers retrieved but not verified — Caylor 2025's conclusion and the Last/Kossakowski detection methods are search-level; labelled. Past pattern (conclusions faster than evidence): did not recur in the findings. The H26.5 hypothesis points toward tension-reduction, and I haven't checked that I'm not drawn to it because it would "resolve" things; it is kept as a test only.
- Adjustment: none warranted beyond what E104 already noted.

**Thread update:** T26 active · H26.1 retired (untestable) · next step (unordered) → H26.5 aSPECT radiative/recoil treatment vs Glück 2023; H26.2 J-PARC pressure table / INSPIRE 3187398; why J-PARC is absent from PDG 2026; Nab first a; BL2 restart; read Caylor 2025.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle67/h261.py) [x] unknowns stated [x] disconfirmation sought (leave-one-out; HASSAN21 variant) [x] next step set
