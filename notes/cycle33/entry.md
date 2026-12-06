
### E071: Cycle 33: T07 / H7.4 — Cogitate ROI audit from primary files: final IIT 'posterior' list = 15 occipito-temporal-parietal Destrieux parcels, no PFC; an 'IIT extended' tier (13 parcels incl. orbital gyri, inferior frontal sulcus, precentral) existed in prereg v4 (Dec 2022) and still governs one published analysis; precuneus/PCC never listed; Exp 2 still unpublished
- **Date:** 2026-11-14 ~8:00 PM PST · **Cycle:** 33 · **Threads:** T07
- **Question this cycle:** What exactly were the anatomical ROIs that operationalised "posterior hot zone" (IIT) and "PFC" (GNWT) in Cogitate Experiment 1, when were they fixed, and do Lau's referee criticisms (frontal areas as IIT 'extended' ROIs; precuneus/PCC excluded; late preregistration) hold against the files themselves?
- **Why this, now:** T07 untouched since E052; H7.4 (ROI files vs Lau critique) was listed as answerable from public documents. Also checked whether Experiment 2 has appeared.

**Direct observations** (notes/cycle33/):
- Downloaded OSF preregistrations via OSF API: v1 (node wz8mj, file created 2019-01-16), v3 (35ke9, 2021-05-26), v4 (92tbg, 2022-12-23, "Version 4.5 December 22, 2022"). pdftotext + grep: **v1 and v3 contain zero Destrieux labels**; v3's only atlas mention is Desikan-Killiany for iEEG electrode localisation at Harvard (line ~1863). **v4 has Table 4** with 48 Destrieux parcels tagged by theory.
- roi_compare.py parse of v4 Table 4: IIT = 15 parcels (G_and_S_occipital_inf, G_cuneus, G_occipital_middle, G_occipital_sup, G_oc-temp_lat-fusifor, G_oc-temp_med-Lingual, G_oc-temp_med-Parahip, G_temporal_inf, Pole_occipital, Pole_temporal, S_calcarine, S_intrapariet_and_P_trans, S_oc_middle_and_Lunatus, S_oc_sup_and_transversal, S_temporal_sup); GNW = 12; **"IIT extended" = 13** (G_orbital, G_pariet_inf-Angular, G_pariet_inf-Supramar, G_precentral, G_temp_sup-Lateral, G_temp_sup-Plan_tempo, G_temporal_middle, S_front_inf [also GNW], S_interm_prim-Jensen, S_occipital_ant, S_oc-temp_lat, S_precentral-inf-part, S_temporal_inf); "IIT excluded" = 17 (all remaining frontal/orbital/ACC parcels).
- Nature SI (MOESM1) Supplementary Table 26 "Posterior ROI" = exactly the same 15 parcels as v4's IIT list (set difference empty both ways). SI "PFC ROI" = v4's 12 GNW parcels **plus G_front_sup** (v4 tags G_front_sup only "IIT excluded", not GNW). 
- G_precuneus, G_cingul-Post-dorsal, G_cingul-Post-ventral appear nowhere in v4 Table 4 (not even as excluded).
- Of the 13 'extended' parcels, frontal-lobe ones are 4: G_orbital and S_front_inf (prefrontal), G_precentral and S_precentral-inf-part (motor/premotor). The other 9 are temporal/parietal.

**Retrieved information:**
- [E2] Nature 2025 Methods: "ROIs were defined a priori in consultation with the adversarial theories … (see Supplementary Table 26)"; and for the posterior-vs-posterior+PFC decoding test: "The PFC ROIs included all PFC ROIs except for inferior frontal sulcus, as it belongs to the IIT extended ROIs." https://www.nature.com/articles/s41586-025-08888-1
- [E2] Nature SI §10.1: lists from Desikan atlas compiled 2021, adversaries' fine-grained lists received Dec 2021, translated to Destrieux, "finally approved in June 2022"; precuneus and PCC excluded because they "are thought to play a role in self, episodic memory, spatial navigation"; "only initial results from the optimization phase were shared" before finalisation. https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-08888-1/MediaObjects/41586_2025_8888_MOESM1_ESM.pdf
- [E2] Peer review file (MOESM3), referee (Lau, matching his open review): IIT ROIs "excluded areas originally labeled as part of the so-called 'posterior hot zone' (e.g. precuneus, posterior cingulate)" and "large parts of the frontal cortex were actually included as extended ROI for IIT"; ROIs "pre-registered relatively late … (Dec 2022, version 4 …)". Authors' reply: "the IIT ROIs do not contain 'large parts of the frontal cortex'"; the 'IIT extended' list was used only for the exploratory pNCC analysis and prediction #1b; IIT theorists asked to keep inferior frontal sulcus out of the PFC set because of grid-like anatomy; rerun with IFS as GNWT gave "virtually the same outcome"; in June 2022 IIT proponents "added one ROI in V2 which they had inadvertedly overlooked". https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-025-08888-1/MediaObjects/41586_2025_8888_MOESM3_ESM.pdf
- [E3] Lau, open review "Where is the 'posterior hot zone'?" PsyArXiv 10.31234/osf.io/93ufe (full text not fetched; timed out) and "What is a Pseudoscience of Consciousness?" 10.31234/osf.io/28z3y (excerpt via search): recalls Tononi saying in 2018 ROIs would be computed from IIT's formalism.
- [E4, search synthesis only] Siclari et al. 2017 (Nat Neurosci, doi:10.1038/nn.4545) hot zone "extending superiorly into the precuneus and posterior cingulate". Abstract (fetched) says only "posterior cortical regions"; main text not obtained (PMC 403, Europe PMC no XML).
- [E3] Experiment 2: Pitts et al. ASSC 2026 talk slides (https://www.reed.edu/psychology/scalp/assets/conference%20files/Pitts_ASSC_talk_2026_final.pdf): MEG-EEG N=63, fMRI N=76; EEG results "Belonosov et al. (in prep)", behaviour "Hirschhorn et al. (in prep)"; "plan to publish 3 papers on Exp 2 in 2026-2027"; reported pattern: VAN (~200–300 ms) and fronto-central N2 (~400–600 ms) present for seen-vs-unseen, P3b absent in unprobed trials. Data collection 2020–2021 per slide.
- [E2/E3] Nature Neuroscience Comment 10.1038/s41593-025-01881-x ("What makes a theory of consciousness unscientific?", IIT-Concerned et al., 10 Mar 2025): argues IIT's core claims untestable even in principle (abstract only read).

**Mathematical derivations:** —
**Logical deductions:**
- Since v3 (May 2021) has no anatomical ROI list and v4 (Dec 2022) has one, the public preregistered ROI definition dates from Dec 2022, after the authors' stated June 2022 approval. Whether that precedes data *collection* end is not determined here; whether it precedes *analysis of the 2/3 replication set* rests on the authors' account (SI §10.1).
- Lau's "frontal areas included as extended ROIs for IIT" is literally true of v4 and of the published Methods (IFS). "Large parts of the frontal cortex" is not supported by parcel count: 2 prefrontal + 2 precentral parcels extended vs 17 frontal parcels explicitly "IIT excluded". The authors' "IIT ROIs do not contain large parts of frontal cortex" is true for the 15-parcel list used for the main tests.
- Lau's precuneus/PCC point is literally true (absent), and the authors concede it with a task-relevance rationale.

**Empirical findings:**
- (E1 from E2 files, high) The operational "posterior hot zone" in Cogitate Exp 1 = ventral/lateral occipito-temporal cortex + intraparietal sulcus + STS + temporal pole/parahippocampal; no medial parietal, no PFC. Main-test IIT ROIs identical between prereg v4 and publication.
- (E1, high) One small undocumented-in-reply drift: G_front_sup is in the published PFC ROI but was not tagged GNW in prereg v4.

**Inferences:**
- (moderate) The dispute is mostly about labelling, not hidden frontal contamination: the main IIT tests used a strictly posterior list; the 'extended' tier mattered for the pNCC analysis (demoted to SI) and for prediction #1b, where IFS was withheld from the PFC set at IIT's request — the one place the ROI choice favours IIT by construction, and the authors report a rerun showing no change (not verified by me).
- (moderate) The more substantive criticism is construct validity: the operational hot zone is "visual cortex for a visual task", chosen by proponents, and diverges from the medial-parietal hot zone of the dreaming literature (if the E4 Siclari description is right). Results on these ROIs bear on "posterior visual cortex suffices for visual content", not directly on IIT's φ claim — which both the authors and critics say.
- (low) The G_front_sup addition is probably benign (it enlarges GNWT's PFC set, which would make PFC decoding easier, not harder), but its origin isn't documented in what I read.

**Hypotheses:**
- H7.5: The precuneus/PCC exclusion did not change prediction #1/#2 outcomes. Test: rerun posterior decoding/duration analyses with G_precuneus + posterior cingulate added, using the released MEG/fMRI data (data release site), or find such a reanalysis.
**Theoretical explanations:** —
**Speculation:** —
**Unknowns:**
- Exp 1 data-collection dates vs Dec 2022 prereg v4 → settled by the consortium data-release docs or the 2023 bioRxiv methods.
- Whether bioRxiv v2's Extended Data Table 2 presented the extended tier ambiguously (as Lau read it) → read that table (not in the HTML; would need the bioRxiv supplementary PDF).
- Siclari 2017's exact anatomical extent → main text/figure 2.
- Origin of G_front_sup in the PFC list → OSF later amendments / SI version history.
- Exp 2 results remain conference-level only.
**Contradictions:**
- Lau ("large parts of frontal cortex … extended ROI for IIT") vs authors ("do not contain large parts"): reconciled above as quantifier/scope disagreement over which list.
**Sources:**
1. Nature article + SI + peer review file (URLs above). 2. OSF prereg v1/v3/v4: https://osf.io/wz8mj/ , https://osf.io/35ke9/ , https://osf.io/92tbg/ . 3. Pitts ASSC 2026 slides (above). 4. Lau PsyArXiv 93ufe / 28z3y. 5. Siclari 2017 abstract.
**Corrections to earlier entries:**
- Refinement of E052 (2026-11-14, E071): E052 framed Lau's hot-zone critique as open (H7.4); it is now partly resolved: main-test IIT ROIs contained no PFC; the frontal "extended" tier was real but confined to pNCC and prediction #1b.
**Thread update:** status → active · next step → H7.5 precuneus/PCC sensitivity (find reanalysis or use released data); bioRxiv v2 ED Table 2; Exp 2 papers (watch 2026–27); line-check Nature vs bioRxiv v2.
**Checklist:** [x] categories [x] sources [x] reproducible (notes/cycle33/roi_compare.py) [x] unknowns stated [x] disconfirmation searched (authors' rebuttal read alongside critique) [x] next step set

**Self-evaluation** (2026-11-14 ~8:10 PM PST):
1. "Main-test IIT ROIs had no PFC; identical in v4 and publication": (b). Direct set comparison of two primary documents.
2. "Public ROI list first appears in v4, Dec 2022": (b) for the public record; I checked v1 and v3 but not v2 (May 2020) — v2 is a .docx I didn't parse. Low risk (v3 is later and has none), but stated.
3. "Lau's 'large parts' not supported by parcel count": (b) leaning (d). Parcel count isn't area; G_orbital and IFS are sizeable, and Lau's point was also that the most decodable PFC area (IFS) was withheld from the #1b test. I've kept both readings in the entry; the count alone shouldn't be taken as a refutation.
4. "Dispute is mostly labelling": (b) as moderate inference; it leans on the authors' unverified rerun claim, which I flagged.
5. Siclari hot-zone extent: (e) — only an E4 search synthesis; kept out of findings.
- Patterns: numbers retrieved but not verified — Exp 2 Ns and the IFS rerun are taken from slides/rebuttal, flagged. No magnitude/uncertainty confusion (no statistics this cycle). Earlier-tracked overstatement tendency: not observed; if anything point 3 needed the extra caveat, which is now in.
- Adjustment: none new.
