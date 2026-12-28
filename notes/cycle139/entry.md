## E177 — 2026-12-27 20:10 PT — Cycle 139 (T45: H45.32b Hourly Kyoto Dst Follow-up + Non-Monotonic Sawtooth-Noise Arrow Law; H45.34 USGS River Hydrographs; H45.35 Signed Tripartite M1 Arrow in Pulsar Glitches & GOES AR Check; H45.36 1D Symbolic Sequences N->C vs L->R)

**Thread:** T45 (cross-cutting T36, T38, T08, Hydrology, Astrophysics, Linguistics)
**Preregistration:** `notes/cycle139/prereg.md`
**Scripts & data:** `notes/cycle139/` (`f1_h45_32b_omni_dst.py`, `ls1_h45_34_usgs_rivers.py`, `ls2_h45_35_glitches_goes.py`, `ls2_glitch_controls.py`, `ls3_h45_36_symbolic_1d.py`, `verify_checks.py`, `omni/omni2_1963..2025.dat`, `usgs/*.rdb`, `glitches_jb.html`, `moby_dick.txt`).

---

### Observations (E1 — Direct Computation)

#### F-1 (Survivor Follow-up — H45.32b): Hourly Kyoto WDC Dst (NASA OMNI2, 1963–2025, N = 552,264 h) & Sawtooth-Noise Mechanism
- **Continuous `d(-Dst)/dt` sawtooth:** Across all 552,264 hours, downward recovery steps exceed upward main-phase steps by `z_down = +51.82` (`255,361` vs `219,643`). For large jumps, main-phase rises dominate sharply: `|dDst| >= 10 nT/h` gives `z_rise = +40.09` (`13,605` vs `7,747`), `>= 20 nT/h` gives `+29.11` (`2,491` vs `817`), and `>= 40 nT/h` gives `+14.99` (`365` vs `57`).
- **Raw hourly exceedances (`Dst <= -thr`):**
  - `Dst <= -30 nT` (`N = 91,302`, `tie1h = 0.900`): `chi2 = 20.79, zm = +2.84, M1 = +8.89 (n=83), M2_1h = +33.53 (n=74,452)`.
  - `Dst <= -50 nT` (`N = 30,527`, `tie1h = 0.884`): `chi2 = 26.71, zm = +3.44, M1 = +5.86 (n=42), M2_1h = +23.53 (n=25,109)`.
  - `Dst <= -75, -100, -150 nT`: unmarked `chi2` drops to `6.89, 0.78, 1.45` as `N` falls (`10,189 -> 4,337 -> 1,175`) while `tie1h` remains `0.86–0.88`, whereas marked `M2_1h` remains strongly positive at `+17.05, +11.70, +7.07`.
  - Local 3-h sub-peaks (`Dst <= -30, -50`): `M1 = +4.58 / +3.17`, `M2_all = +18.72 / +11.16`, `chi2 = 9.14 / 7.36`.
  - Rapid storm onsets (`dDst <= -15, -25, -40 nT/h`): strictly reversible (`chi2 = 3.66–7.37, |M1| <= 1.08, |M2_1h| <= 0.51`).
- **Era replication (`Dst <= -50 nT`):** `1963–1993` (`N = 19,162`): `chi2 = 18.81, zm = +2.73, M1 = +4.64, M2_1h = +18.73`. `1994–2025` (`N = 11,365`): `chi2 = 8.54, zm = +2.10, M1 = +3.21, M2_1h = +14.25`.
- **Declustered inter-storm peaks (`sep >= 24 h, 72 h` at `-50, -75, -100 nT`):** All 6 tests collapse to strictly reversible (`chi2 = 0.39–4.74, |zm| <= 1.07, |M1| <= 1.18`).
- **CME-like vs CIR-like storms (`Dst <= -50, sep >= 48 h`):** CME-like (`Bz_min <= -15 nT`, `178` storms): median rise `7.0 h`, median recovery `41.0 h` (mean ratio `2.97x`), `M2_1h z = +19.14`. CIR-like (`Vsw_max >= 550 km/s, Bz_min > -12 nT`, `402` storms): median rise `2.0 h`, median recovery `6.0 h` (mean ratio `1.81x`), `M2_1h z = +8.39`.
- **Synthetic Sawtooth + Additive Noise mechanism (`N = 200,000`, Poisson impulses, exponential decay `tau = 8`, top-4% threshold):**
  - `sigma = 0.00` (noiseless): `cont z_down = +439.73, tie1 = 0.880, chi2 = 0.18, zm = +0.28, M1 = +19.18, M2 = +82.57`.
  - `sigma = 0.15`: `cont z_down = +19.18, tie1 = 0.845, chi2 = 229.52, zm = +11.36, M1 = +19.05, M2 = +58.52`.
  - `sigma = 0.40`: `cont z_down = +6.66, tie1 = 0.693, chi2 = 327.30, zm = +15.12, M1 = +18.89, M2 = +26.40`.
  - `sigma = 0.80`: `cont z_down = +1.13, tie1 = 0.396, chi2 = 83.46, zm = +8.52, M1 = +11.18, M2 = +12.79`.
  - `sigma = 1.50`: `cont z_down = +0.91, tie1 = 0.170, chi2 = 19.64, zm = +3.87, M1 = +0.89, M2 = +2.88`.

#### LS-1 (H45.34): USGS River Flood Hydrographs (6 Contrasting Watersheds, 1930–2025)
- **Continuous `dQ/dt` sawtooth (6/6 positive):** Guadalupe_TX (`08168500, N=35,027 d`) `z_down = +62.61`; FrenchBroad_NC (`03451500, N=35,064 d`) `+69.91` (`big95 z_up = +6.30`); Missouri_MO (`06934500, N=35,064 d`) `+39.06` (`big95 +14.85`); Merced_CA (`11264500, N=35,064 d`) `+40.64`; Yellowstone_MT (`06191500, N=35,064 d`) `+35.82` (`big95 +8.79`); Mississippi_MS (`07289000, N=6,575 d`) `+6.28`.
- **Top-5% / top-2% raw exceedances:**
  - **Flashy rain-driven:** Guadalupe_TX top5% `M1 = +3.40, M2_1d = +17.62` (top2% `+2.19 / +15.23`); FrenchBroad_NC top5% `M1 = +8.83, M2_1d = +15.48` (top2% `+6.00 / +10.37`).
  - **Continental / snowmelt:** Missouri_MO top5% `M1 = +1.41, M2 = +4.05`; Yellowstone_MT `0.00 / +2.90`; Mississippi_MS `0.00 / -0.38` (`tie1d = 0.970`); Merced_CA `+1.67 / -2.17`.
  - **Unmarked `chi2` across all 6 rivers:** Strictly reversible (`chi2 = 0.00–7.48`) despite massive continuous sawtooth, due to smooth recession runs (`tie1d = 0.64–0.97`).
- **Declustered inter-flood peaks (`>= 14 d, 30 d`):** Strictly reversible across all 6 rivers (`chi2 = 0.06–5.90, |M1| <= 2.20`).

#### LS-2 (H45.35 — SURVIVOR): Signed Tripartite `M1` Arrow — Pulsar Glitches (Jodrell Bank) & Within-AR GOES Flares
- **Jodrell Bank Pulsar Glitch Catalog (`734` glitches across `226` pulsars):**
  - `PSR J0537-6910` (`N = 68`): `M1_q80 = -2.50 (n=13), M1_q50 = -2.61 (n=33)`; `rho(size, dt_after) = +0.930` vs `rho(size, dt_before) = -0.133`; `rho(size, log(dt_aft/dt_bef)) = +0.678 (z = +5.47)`; unmarked `chi2 = 0.06`.
  - `ALL pulsars N >= 10` (`10 psrs, n = 245`): `M1_q80 = -3.96 (n=50), M1_q50 = -3.10`, `rho_aft = +0.512, rho_bef = +0.065, z_rat = +4.77`, unmarked `chi2 = 1.01`.
  - `N >= 10 EXCL J0537` (`9 psrs, n = 179`): `M1_q80 = -3.12 (n=37)`, `rho_aft = +0.422, rho_bef = +0.106, z_rat = +2.99`, `chi2 = 1.33`.
  - `ALL pulsars N >= 5` (`33 psrs, n = 351`): `M1_q80 = -4.30 (20/58), M1_q50 = -3.12`, `rho_aft = +0.495, rho_bef = +0.028, z_rat = +5.53`, `chi2 = 1.64`.
  - `N >= 5 EXCL J0537` (`32 psrs, n = 285`): `M1_q80 = -3.60 (n=65)`, `rho_aft = +0.428, rho_bef = +0.053, z_rat = +3.98`, `chi2 = 2.12`.
  - **Obscuration & leave-out controls:** Large glitches only (`dF/F >= 100e-9`, `19 psrs, n = 170`): `M1_q80 = -2.79 (10/27), rho_aft = +0.617, rho_bef = -0.080, z_rat = +5.84`. Post-recovery deadtime cuts `dt > 30 d` (`n = 337`) and `dt > 90 d` (`n = 268`): `M1_q80 = -4.27 (z_rat = +5.13)` and `-3.88 (z_rat = +5.15)`. Excluding top 3 glitchers (`J0537, J1740, J1341`; `30 psrs, n = 218`): `M1_q80 = -3.05 (15/37), rho_aft = +0.405, z_rat = +2.85`. Huge-only cut (`dF/F >= 500e-9`, `17 psrs, n = 83`): weakens to `M1_q80 = -0.22 (10/11), rho_aft = +0.258, z_rat = +1.01`.
- **GOES `>= M1.0` `dt > 6 h` within-AR central-meridian test (`1996–2016`, `N = 2,292 >= M1.0`):**
  - Full-disk `dt > 6 h`: `M1 = -3.36 (94/146)`; `dt > 12 h`: `-2.86 (50/83)`.
  - Within-AR (all lon) `dt > 6 h`: `M1 = -2.14 (46/69)`.
  - Within-AR `|lon| <= 45 deg` (`N = 463`): collapses to `M1 = -0.65 (17/21)` at `dt > 6 h` and `-0.22 (10/11)` at `dt > 12 h`.

#### LS-3 (H45.36): 1D Symbolic Sequence Reversibility & `SS <= 5` Universality — *E. coli* Proteome (N->C) vs *Moby-Dick* (L->R)
- ***E. coli* 20-AA (`4,112` proteins, `1,328,463` AA):** `20/20` residues in Q2 (`dord > 0`, mean `+0.00943`); Markov-1 fails (`r = +0.012`); `excess_adjacent_SS <= 5` explains `R^2 = 0.503`. Only `1/20` residues breaks 1D N->C reversal symmetry at `chi2 > 15`: Methionine `'M'` (`chi2 = 22.25, zm = -4.25`). Excluding position 0 (start codon) cuts `'M'` `chi2` by >55% to `9.63 (zm = -3.06)`, and excluding `pos < 30` cuts it to `7.13 (zm = -2.67)`.
- ***Moby-Dick* 26 letters (`955,084` chars in `191` 5,000-char chunks):**
  - **P1 FALSIFIED:** `0/26` letters have `chi2 > 15` (max `14.32` for `'e'` letters-only; `12.15` for `'o'` with spaces).
  - **P2 CONFIRMED (with Q2 twist):** `19/26` (letters-only) and `20/26` (with spaces) sit in Q2 (`dord > 0`, falsifying our Q4 sub-prediction); Markov-1 bigram null fails (`r = +0.341 / +0.103`, wrong mean sign); `excess_adjacent_SS <= 5` explains **`R^2 = 0.652` (letters-only) and `R^2 = 0.718` (with spaces)** of across-letter `dord` variance.

---

### Retrieved Information (E2 — Primary Sources)
- **NASA SPDF OMNI2 Hourly Merged Dataset (1963–2025):** `https://spdf.gsfc.nasa.gov/pub/data/omni/low_res_omni/` (Kyoto WDC Dst, GFZ ap, IMF Bz GSM, solar wind Vsw).
- **USGS National Water Information System (NWIS) Daily Values:** `https://waterservices.usgs.gov/nwis/dv/` (6 sites: `08168500, 03451500, 07289000, 06934500, 06191500, 11264500`).
- **Jodrell Bank Pulsar Glitch Catalogue:** `https://www.jb.man.ac.uk/pulsar/glitches/gTable.html` — primary reference Basu et al. (2022), MNRAS 510(3), 4049 (`https://academic.oup.com/mnras/article/510/3/4049/6440177`).
- **Melatos, Howitt & Fulgenzi (2018),** *"Size-waiting-time Correlations in Pulsar Glitches"*, ApJ 863, 196 (`https://iopscience.iop.org/article/10.3847/1538-4357/aad228`) — reports forward size–waiting-time correlations in prolific glitchers consistent with a state-dependent stress-reservoir model.
- **Serinaldi & Kilsby (2016),** *"Irreversibility and complex network behavior of stream flow fluctuations"*, Physica A (`https://www.sciencedirect.com/science/article/pii/S0378437116000820`) — documents daily streamflow time-irreversibility via visibility graphs.
- **Project Gutenberg *Moby-Dick*:** `https://www.gutenberg.org/cache/epub/2701/pg2701.txt`.

---

### Derivations, Deductions & Inferences
1. **Cross-Domain Law Candidate 1 — Non-Monotonic Sawtooth-Noise Resonance of Unmarked Point-Process Arrows (Deduction from simulation + Empirical match across `ap`, `Dst`, `VIX`, and 6 USGS rivers, E1, *high* confidence):**
   A noiseless fast-rise/slow-decay dissipative reservoir produces massive continuous `z_down` and marked `M1/M2 > 0`, yet **zero** unmarked exceedance `chi2` (`0.18`) because every excursion is a contiguous tie block. Adding **intermediate** amplitude fluctuations causes threshold chatter exclusively on the gentle decay tail (widening gaps `s1 < s2 < s3`), driving a sharp non-monotonic peak in unmarked `chi2` (`0.18 -> 327.30 -> 19.64`). This single geometric mechanism explains why `VIX` (E176) and smooth USGS river hydrographs (LS-1) have `chi2 ~ 0–7` despite `6–70σ` continuous sawtooths, whereas noisier magnetospheric indices (`ap` and `Dst <= -50`) turn ON both unmarked `chi2` (`27–35`) and marked `M1/M2`, while declustered inter-event peaks are strictly reversible across **all** of them.
2. **Cross-Domain Law Candidate 2 — Signed Tripartite `M1` Classifier of Event Cascades (Inference, E1+E2, *high* confidence):**
   Marked `M1` cleanly partitions physical event cascades into three regimes that unmarked `chi2` often cannot distinguish:
   - **`M1 > 0` (Triggering / Dissipative Decay):** ComCat earthquakes (`+7.7σ`), magnetospheric `ap/Dst` intra-storm (`+3.4 to +8.9σ`), flashy river floods (`+3.4 to +8.8σ`).
   - **`M1 ~ 0` (Symmetric Rate Envelope / Memoryless):** All 3 FAST repeating FRBs (`N = 4,591`), dead-time/limb-corrected GOES solar flares, inter-storm `ap/Dst` and inter-flood river peaks.
   - **`M1 < 0` (Reservoir Recharge / Time-Predictable Stress Release):** Neutron star pulsar glitches (`-4.30σ` overall; `-3.60σ` excluding J0537−6910; `-3.05σ` excluding top 3; invariant to `dF/F >= 100e-9` and `dt > 90 d` obscuration controls).
3. **Astrophysical Deduction (FRBs vs Pulsar Glitches vs Earthquakes, E1+E2, *moderate–high* confidence):** Both repeating FRBs and pulsar glitches originate on neutron stars, yet pulsar glitches sit firmly in the `M1 < 0` reservoir-recharge regime while repeating FRBs sit at `M1 ~ 0` (and earthquakes sit at `M1 > 0`). Any FRB model that relies on either Omori-like crustquake aftershocks or glitch-like single-reservoir stress-depletion cycles must explain why neither marked signature appears in 4,591 FAST bursts.
4. **Symbolic Sequence Inference (LS-3, E1, *moderate* confidence):** `excess_adjacent_SS <= 5` explaining `65–72%` of across-letter `dord` variance in English prose (matching `50–79%` in prokaryotic proteomes) shows that short-gap regime persistence is a **general statistical property of hierarchical multi-scale symbolic sequences** (words/topics in text; domains/secondary-structure patches in proteins), not a uniquely biological signature.

---

### Speculation (Explicitly Labeled)
- *[Speculation]* Other real-world threshold-recharge oscillators — such as **Old Faithful geyser eruptions** (eruption duration vs next-interval wait) and **cardiac/neuronal refractory-recharge systems** — should land cleanly in the same `M1 < 0` branch as pulsar glitches, completing a cross-domain table spanning geophysics, astrophysics, hydrology, finance, and biology.
- *[Speculation]* The disappearance of `M1 < 0` in the `dF/F >= 500e-9` pulsar subset (`z = -0.22`) reflects a physical transition from variable-amplitude recharge (where size spans decades and predicts wait) to characteristic quasi-periodic Vela-like giant glitches with nearly fixed amplitude and period.

---

### Unknowns & Open Questions
- Does the `M1 < 0` reservoir-recharge branch replicate cleanly in a completely non-astrophysical recharge system (e.g. Old Faithful geyser eruptions, volcanic repose times, or laboratory stick-slip/acoustic-emission catalogs)?
- Why does *E. coli* Methionine `'M'` still retain a mild `zm = -2.67` (`chi2 = 7.13`) even after removing `pos < 30` — is there a subtle C-terminal enrichment of Methionine or codon-usage gradient?
- In `LS-1`, Mississippi at Vicksburg (`07289000`) only returned 18 years (`6,575 d`) of daily discharge in NWIS; a longer continental gauge (e.g. Ohio or Mississippi at Clinton/St. Louis) would give higher `N` for the continental regime.

---

### Contradictions & Corrections to Earlier Entries
- **Resolves E176 unknown (GOES `>= M1.0` `dt > 6 h` `-2.82σ` residual):** Filtering within Active Region and central meridian (`|lon| <= 45 deg`) collapses `M1` from `-3.36` to `-0.65 (17/21)` (`dt > 12 h`: `-0.22`), pointing to solar-rotation limb transit rather than a strong magnetic-reservoir recharge signal (with the caveat of modest sample size `n = 38`).
- **Note on E176 vs E177 *E. coli* `R^2` (`0.788` vs `0.503`):** E176 computed `dord` and `excess_adjacent_SS <= 5` using a different gap-pooling/permutation normalization than E177's strict within-protein-pair pooling; both confirm Markov-1 failure and >50% variance explained by `SS <= 5`, and the exact definition sensitivity should be kept consistent in future comparisons.

---

### Working Assumptions Relied On
- NASA OMNI2 hourly Kyoto WDC `Dst` and solar wind (`Bz, Vsw`) merge alignments are accurate to `1 h`; missing solar-wind hours (`~23%`) are excluded only from the CME/CIR storm subset, not from the `Dst` arrow tests.
- Jodrell Bank pulsar glitch epochs (MJD) are treated as complete within each pulsar's observing window; the `dF/F >= 100e-9` and `dt > 90 d` controls test robustness against small-glitch incompleteness and post-glitch recovery obscuration.
- Strict inequalities in `chi2` and `M1/M2` discard exact discrete ties (`1 h` in `Dst`, `1 d` in USGS), which is precisely what exposes the smooth-vs-noisy tie-suppression law.

---

### Cross-References
- **E176 (T45 — GFZ `ap`, FAST FRBs, GOES, 20-AA, VIX/NASDAQ):** *Direct continuation & unification.* H45.32b confirms and mechanistically explains E176's `ap` survivor on hourly `Dst`; the synthetic sawtooth-noise resonance unifies E176's `ap` vs `VIX` paradox with LS-1's 6 USGS rivers; LS-2B closes E176's GOES `>= M1.0` residual; LS-2A extends E176's FRB vs ComCat contrast into a signed tripartite `M1` axis; LS-3 generalizes E176's 20-AA `SS <= 5` driver to English prose.
- **E175 (T45 — Mertens `mu(n)=0` & FRB 20201124A):** *Real shared structure.* Short-gap adjacency (`SS <= 5`) governs `dord` across arithmetic (Mertens), biology (20-AA), and natural language (*Moby-Dick*).
- **E174 / E172 (T45 — GOES Solar Flares & ComCat Earthquakes):** *Real physical causal chain & tripartite contrast.* GOES (Sun, `M1 ~ 0`) -> inter-storm `Dst/ap` (`M1 ~ 0`) -> intra-storm `Dst/ap` (`M1 > 0`); earthquakes (`M1 > 0`) vs FRBs (`M1 ~ 0`) vs pulsar glitches (`M1 < 0`).
- **E169 (T45 — `L-SUPER` / `L-RES`):** *Shared method.* Within-AR / within-pulsar / within-protein pooling avoids `L-SUPER` cross-source superposition artifacts.

---

### Self-Evaluation
1. **Claim 1 (F-1 / H45.32b — Hourly Kyoto `Dst` replicates the intra-storm arrow vs inter-storm reversibility, and sawtooth-noise resonance explains `ap/Dst` vs `VIX/rivers`):** **(b) Appropriately supported.** Replicates across both 31-yr halves, separates CME vs CIR asymmetry (`2.97x` vs `1.81x`), and the synthetic sweep demonstrates the exact non-monotonic `chi2` mechanism.
2. **Claim 2 (LS-1 / H45.34 — USGS river hydrographs confirm the dissipative-reservoir law: `6/6` continuous sawtooth, flashy rivers `+15–18σ` `M2` vs weak/zero continental/snowmelt, `0/6` unmarked `chi2`, reversible inter-flood peaks):** **(b) Appropriately supported.** Clean 6-river contrast; minor caveat that Mississippi_MS had only 18 yrs (`6,575 d`) in the fetched gauge.
3. **Claim 3 (LS-2A / H45.35 SURVIVOR — Pulsar glitches establish the `M1 < 0` reservoir-recharge branch of a signed tripartite `M1` classifier, surviving `EXCL J0537`, `EXCL top 3`, `dF/F >= 100e-9`, and `dt > 90 d`):** **(b) Appropriately supported, with (d) one follow-up needed.** The obscuration and leave-out controls are strong, and Melatos+2018 independently documents the underlying size–wait physics, but testing a second non-astrophysical recharge system (e.g. Old Faithful geyser) and explaining the `>= 500e-9` roll-off should be done in a full follow-up next cycle.
4. **Claim 4 (LS-2B — GOES `>= M1.0` `dt > 6 h` residual collapses to `-0.65` within-AR `|lon| <= 45 deg`):** **(e) / (b) Borderline — honest power caveat.** The collapse from `-3.36` to `-0.65` is consistent with limb-rotation confounding, but `n = 38` pairs (`17 vs 21`) lacks statistical power to rule out a mild true effect; stated carefully as non-detection under central-meridian control rather than proof of exact zero.
5. **Claim 5 (LS-3 / H45.36 — English letters are L->R gap-reversible, *E. coli* `'M'` arrow is mostly the start-codon boundary, and `SS <= 5` persistence explains `65–72%` of English letter `dord`):** **(b) Appropriately supported.** Two preregistered sub-predictions (English `chi2 > 15` and English Q4) were cleanly falsified and reported plainly.
6. **Cross-investigation connections:**
   - *`Dst/ap` ↔ USGS rivers ↔ `VIX` via sawtooth-noise resonance:* **Real shared mathematical structure** (dissipative fast-injection/slow-decay threshold geometry), though distinct physical domains.
   - *Pulsar glitches (`M1 < 0`) ↔ Repeating FRBs (`M1 ~ 0`) ↔ Earthquakes (`M1 > 0`):* **Real shared diagnostic structure** separating three distinct physical cascade mechanisms.
   - *Prokaryotic 20-AA `SS <= 5` ↔ English prose `SS <= 5`:* **Real shared statistical structure** (hierarchical multi-scale symbol clustering), not a surface coincidence.
- **Adjustment for future reasoning:** When a high-threshold or strict-subset cut reduces `n` to ~30–80 (as in GOES `|lon| <= 45°` or pulsar `>= 500e-9`), explicitly report the pair counts `(na/nb)` and power limit alongside `z` so non-detection is never conflated with proof of absence.
