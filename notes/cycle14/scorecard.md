# Cogitate Experiment 1: preregistered predictions vs published outcomes (E052)

Compiled 2026-11-08 from:
- Nature Extended Data Fig. 7 image and caption (https://www.nature.com/articles/s41586-025-08888-1/figures/11)
- bioRxiv v2 HTML (https://www.biorxiv.org/content/10.1101/2023.06.23.546249v2.full), posted 2023-06-30
- PLoS ONE protocol (https://doi.org/10.1371/journal.pone.0268577)

This file organizes published statements. It is not a reanalysis of neural data.

## Sample sizes
- Abstract / first methods mention: n = 256 = fMRI 120 + MEG 102 + iEEG 34 (collected).
- After quality exclusions (methods): MEG 97 (32 optimization + 65 replication), fMRI 108 (35 + 73), iEEG 32 of 34. Sum = 237.
- Main-text results use the unseen replication sets plus iEEG: MEG N=65, fMRI N=73, iEEG N=29–32 depending on analysis (behavior panel: iEEG N=32). Sum of those three reported Ns = 170.
- Arithmetic check (this cycle): 120+102+34 = 256; 32+65 = 97; 35+73 = 108; 97+108+32 = 237; 65+73+32 = 170.

## Pass criteria (as stated in the paper / protocol)
- Prediction 1: pass if decoding of one stimulus-category pairing (e.g. faces/objects or letters/false fonts) AND orientation in at least one of the four categories, in the theory-relevant regions and time windows, with cross-task generalization.
- Prediction 2: pass if the predicted temporal profile (sustained vs phasic onset+offset) is found for at least one conscious feature (category, identity, or orientation) in the relevant regions/windows.
- Prediction 3: pass if interareal connectivity is observed between the nodes specified by each theory in the relevant time windows (IIT: sustained, content-specific, category-selective areas ↔ V1/V2; GNWT: phasic 0.3–0.5 s, category-selective areas ↔ PFC).

## Official Nature ED Fig. 7 scorecard (read from the published figure image)

### IIT
| Test | Result as written on the figure | Color on figure |
|---|---|---|
| P1 decoding | "(1) Maximal decoding of category AND orientation in posterior areas AND (2) no decoding improvements when adding PFC" | white (aligned) |
| P2a activation | "Sustained content-specific activation across tasks in posterior areas" | white (aligned) |
| P2b RSA | "Sustained content-specific RSA across tasks in posterior areas But: not for orientation" | mixed white/red |
| P3 activation/synchrony | "Lack of sustained activation/synchrony between category selective and V1/V2 depending on stimulus category" | red (contradiction) |
| Conclusion box 1 | "Content-specific complex of neural units in posterior cortex throughout the persistence of a percept independent of the task" | white (passed) |
| Conclusion box 2 | "Substrate of consciousness is a maximum of integrated information (congruent contents within the substrate of consciousness)" | red (failed) |

Note: conclusion box 2 maps the synchrony/P3 test onto IIT's "maximum of integrated information" claim. φ was not computed (Dehaene discussion section; protocol described posterior-hot-zone localization as an "auxiliary prediction").

### GNWT
| Test | Result as written on the figure | Color on figure |
|---|---|---|
| P1 decoding | "Generalisation of decoding (0.3-0.5s) of category: But: no consistent orientation decoding in PFC" | yellow / mixed |
| P2a activation | "Content-specific ignition in PFC at stimulus onset but not at offset for task irrelevant" | red |
| P2b RSA | "Content-specific ignition-like patterns at onset but not at offset in RSA" | mixed (dotted frame = non-critical on the figure) |
| P3 synchrony | "Interareal synchrony between category selective areas and PFC (0.3-0.5s) depending on category But: not in the preregistered analysis" | mixed / red annotation |
| Conclusion box 1 | "Global broadcasting of information across prefrontal-parietal-high-level-sensory areas" | yellow |
| Conclusion box 2 | "All-or-none threshold and amplification of information for updating of the content of consciousness in prefrontal cortex (PFC)" | mixed / challenged |

## Selected numerical results quoted from the preprint body
- Behavior (reported Ns): hit rate M=96.84%, SD=4.19%; false-alarm M=1.45%, SD=4.30%; fixation accuracy <2° M=89.62%, SD=10.61%. iEEG patients: hit 93.90% (SD=12.29), FA M=4.25% (SD=20.17).
- iEEG coverage for decoding: posterior 583 electrodes, PFC 576 electrodes, N subjects = 29.
- Cross-task face/object decoding (iEEG HG): posterior >95% for about the stimulus duration; PFC ~70%, temporally restricted to ~0.2–0.4 s.
- fMRI searchlight category decoding: ~75% posterior (striate/extrastriate, ventral temporal, intraparietal); ~60% and spatially restricted in middle and inferior frontal cortex.
- Orientation (left/right/front faces): present in posterior cortex (fMRI ~45%; MEG ~75% with pseudotrial aggregation); absent in PFC on iEEG and fMRI; weak MEG PFC (~35%) with possible posterior leakage.
- P2 iEEG activation: 194/657 (29.5%) posterior and 123/655 (18.7%) PFC electrodes showed HG responses. 25 posterior electrodes showed sustained duration tracking (12 non-selective, mostly early visual; 13 category-selective, mostly ventral temporal). 8/53 (15%) face-selective electrodes showed sustained duration tracking. 0/655 PFC electrodes matched the predicted onset+offset profile in the predicted windows; 1 inferior-frontal-sulcus electrode showed onset+offset at 0.15 s (earlier than the >0.3 s window). 99 non-selective and 24 category-selective PFC electrodes were onset-only.
- P3 iEEG coverage for connectivity: 12 electrodes in V1/V2 vs 472 in PFC. Preregistered PPC: early, low-frequency (2–25 Hz), not sustained, largely explained by evoked responses; no content-selective PFC PPC. Exploratory DFC supported GNWT-like PFC–category-selective gamma connectivity around the predicted time; IIT-like V1/V2 connectivity was present but not sustained.

## 2023 letter
- Source: Fleming et al. / IIT-Concerned, PsyArXiv https://doi.org/10.31234/osf.io/zsr78 (PDF copy retrieved this cycle).
- Nature News (2023-09-20) reported 124 scholars; splitting the author line of the retrieved PDF on commas gives 124 named authors plus the "IIT-Concerned" consortium label (125 tokens).
- First-ten drafters (alphabetical): Fleming, Frith, Goodale, Lau, LeDoux, Lee, Michel, Owen, Peters, Slagter.
- Header: "this is not the final version."
