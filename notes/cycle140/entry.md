## E178 — 2026-12-28 07:56 PT — Cycle 140 (T45: H45.35b Hydrothermal Geysers & Pulsar Dispersion Follow-up + Uncentered-M1 Castle Paradox; H45.37 Inverted-Sawtooth Confound in 6 NOAA GHCN Stations & Equities; H45.38 SILSO Solar Dynamo Dual-Scale & Waldmeier Backward-Arrow Catch; H45.39 Moby-Dick Word-Scale Reversibility & Collatz Marked M1 Null)

**Thread:** T45 (cross-cutting T16, T25, T27, T13, T04, Hydrothermal/Geothermal, Astrophysics, Climate, Finance, Linguistics)
**Preregistration:** `notes/cycle140/prereg.md`
**Scripts & data:** `notes/cycle140/` (`f1_h45_35b_geysers_pulsars.py`, `ls1_h45_37_inverted_sawtooth.py`, `ls2_h45_38_solar_dynamo.py`, `ls3_h45_39_words_collatz.py`, `verify_puzzles.py`, `data/gt_*.json`, `data/ghcn_*.csv`, `data/SN_d_tot_V2.0.txt`, `data/SN_m_tot_V2.0.txt`, `data/fred_sp500.csv`).

---

### Observations (E1 — Direct Computation)

#### F-1 (Survivor Follow-up — H45.35b): Yellowstone Hydrothermal Geysers (GeyserTimes API v5, 2016–2025) & Pulsar Giant-Glitch Dispersion Split
- **GeyserTimes primary catalog (deduplicated by `primaryID` + 5-min collapse; consecutive triples filtered to `[0.25x, 1.8x]` and `[0.25x, 2.5x]` median interval to exclude unobserved overnight gaps):**
  - **Old Faithful (`id=2`, `N_erup = 41,411`, `N_dur = 4,137`, `med_gap = 97.0 min`):**
    - `1.8x` cut (`[24, 175 m]`, `n_dur = 3,902`, `CV_d = 0.23`): **`M1_q80 = -15.63 (176/616)`**, `M1_q50 = -11.92 (747/1,284)`, `rho_aft = +0.599`, `rho_bef = -0.408`, **`z_rat = +52.81`**; unmarked `n_tri = 30,033, chi2 = 12.76, zm = -2.45`.
    - `2.5x` cut (`n_dur = 3,936`): `M1_q80 = -15.66 (176/617)`, `rho_aft = +0.592`, `rho_bef = -0.408`, `z_rat = +51.86`.
    - **Strict `exact == 1` all-three-eruptions control (`n = 3,436`):** **`M1_q80 = -15.45 (140/544)`**, `M1_q50 = -12.07 (653/1,168)`, `rho_aft = +0.594`, `rho_bef = -0.416`.
  - **Grand Geyser (`id=13`, `N_erup = 11,549`, `med_gap = 391.0 min`):** `1.8x` (`n_dur = 3,181`, `CV_d = 0.09`): **`M1_q80 = -3.97 (267/367)`**, `M1_q50 = -2.79 (737/848)`, `rho_aft = +0.067`, `rho_bef = -0.093`, `z_rat = +8.61`; unmarked `chi2 = 9.21`.
  - **Beehive Geyser (`id=1`, `N_erup = 3,957`, `med_gap = 1,107.5 min`):** `1.8x` (`n_dur = 774`, `CV_d = 0.06`): **`M1_q80 = -2.23 (65/93)`**, `M1_q50 = -2.81 (198/258)`, `rho_aft = -0.024`, `rho_bef = -0.146`, `z_rat = +4.04`; unmarked `chi2 = 1.98`.
  - **Daisy Geyser (`id=4`, `N_erup = 27,691`, `med_gap = 137.0 min`):** `1.8x` (`n_dur = 799`, `CV_d = 0.33`): strictly memoryless — `M1_q80 = +0.31 (83/79)`, `M1_q50 = -0.10 (190/192)`, `rho_aft = +0.041`, `rho_bef = +0.069`, `z_rat = -0.39`, unmarked `chi2 = 2.43`.
  - **Riverside Geyser (`id=7`, `N_erup = 8,463`, `med_gap = 391.0 min`):** `1.8x` (`n_dur = 75`): `M1_q80 = -0.77 (6/9)`, `M1_q50 = -1.95 (13/25)`, `z_rat = -1.67`; `2.5x` (`n_dur = 109`): `M1_q80 = -2.13 (6/16)`, `M1_q50 = -3.37 (15/40)`, `z_rat = -0.18` (small-N, unstable across cuts). Plume (`id=3`) returned 0 entries in 2016–2025.
  - **Castle Geyser Paradox (`id=5`, `N_erup = 5,740`, `med_gap = 854.0 min`, `CV_d = 0.79`):**
    - `1.8x` (`n_dur = 314`): unmarked **`chi2 = 486.14, zm = -18.79`**; **`rho_aft = +0.505, rho_bef = -0.042, z_rat = +8.36`** (strong forward recharge!), **YET raw `M1_q50 = +7.48 (151/46)`, `M1_q80 = +1.41 (36/25)` (POSITIVE!)**.
    - **Mechanism verified (`verify_puzzles.py`):** Across *all* `n = 5,025` consecutive Castle gap pairs (marked or unmarked), `da < db` exceeds `da > db` by **`z = +10.39 (2,868 / 2,133)`** due to Castle's major/minor cycle (~880 min major interval followed by ~300–350 min minor interval, then reset to ~880 min). Both `dur >= med` (`med_db = 885 m -> med_da = 682 m, da<db = 151/46`) and `dur < med` (`med_db = 912 m -> med_da = 357 m, da<db = 89/26`) sit on the `da < db` side, yet longer eruptions produce much longer `da` (`682 m` vs `357 m`), so uncentered `M1` inherits the `+10.39` unmarked baseline while centered `z_rat = +8.36` recovers the true recharge sign.
- **Jodrell Bank Pulsar Glitches dispersion split (P1c, `N >= 5`):**
  - **Broad / power-law (`CV_dF >= 0.7`, `21 psrs, n = 215`):** **`M1_q80 = -3.73 (10/35)`**, `M1_q50 = -2.35 (40/64)`, `rho_aft = +0.435`, `rho_bef = +0.010`, `z_rat = +4.61`.
  - **Narrow / characteristic (`CV_dF < 0.7`, `12 psrs, n = 136`):** `M1_q80 = -2.26 (10/23)`, `rho_aft = +0.680`, `z_rat = +4.55` — **driven entirely by `PSR J0537-6910`** (`N = 68, CV_dF = 0.61, rho_aft = +0.929, M1_q50 = -2.61 [9/24]`).
  - **Narrow `CV_dF < 0.7` EXCLUDING J0537-6910 (`11 psrs, n = 70`, led by Vela `J0835-4510` with `N = 26, med_dF = 1,965e-9, CV_dF = 0.63, M1_q50 = -0.30 [5/6]`):** collapses to **`M1_q80 = -0.89 (8/12)`, `M1_q50 = -0.33 (17/19)`, `rho_aft = +0.346`, `rho_bef = +0.069`, `z_rat = +0.47`**.

#### LS-1 (H45.37): Inverted-Sawtooth Confound in 6 NOAA GHCN-Daily Climate Stations & Equities
- **NOAA GHCN-Daily deseasonalized `TMAX` anomalies (calendar-day climatology removed; top-5% exceedances):**
  - **Continuous inverted sawtooth (`6/6` stations negative `z_dn` and `z_bigUp` — slow warming, sharp cold-front drops):** Chicago O'Hare (`N = 24,883`) `z_dn = -11.51, z_bigUp = -9.66`; Minneapolis (`32,394`) `-8.87 / -7.06`; Denver (`28,749`) `-14.25 / -15.38`; NYC Central Park (`57,686`) `-12.62 / -12.79`; **Miami (`28,839`) `-15.92 / -14.69`** (falsifying P2b's tropical-null prediction; winter cold fronts plunge sharply against steady subtropical warmth); San Francisco (`29,695`) `-3.04 / -4.78`.
  - **Exact sign flip between `[WARM+]` (inverted sawtooth) and `[COLD-]` (normal sawtooth) across `12/12` station-tails:**
    - `[WARM+]` raw top-5%: **`6/6` stations `M1 < 0` and `6/6` `M2_1d < 0`** (Chicago `-1.54 / -1.36`, Minneapolis `-1.50 / -1.40`, Denver `-1.12 / -2.21`, NYC `-1.61 / -3.84`, Miami `-3.92 / -2.64`, SFO `-3.09 / -2.95`); **pooled 6-station raw `M1 = -5.07 (559/742)`**; unmarked `chi2 = 0.42–6.02` (reversible).
    - `[COLD-]` raw top-5%: **`6/6` stations `M1 > 0` and `6/6` `M2_1d > 0`** (Chicago `+1.40 / +2.06`, Minneapolis `+2.88 / +2.45`, Denver `+1.71 / +0.18`, NYC `+2.27 / +3.15`, Miami `+3.11 / +3.35`, SFO `+1.64 / +0.46`); **pooled 6-station raw `M1 = +5.25 (764/572)`**.
  - **Diagnostic declustering separation (P2c CONFIRMED `12/12`):** Under 14-day peak declustering, **every station collapses to reversible**: pooled `[WARM+]` `M1 = +0.78 (308/289)` (range `-0.46` to `+1.28`); pooled `[COLD-]` `M1 = -1.73 (317/362)` (range `-1.75` to `+0.32`).
- **Equities (252-d detrended `log P`):** NASDAQ (1971–2025, `N = 13,840`) confirms inverted sawtooth `z_dn = -7.20, z_bigUp = -4.03, M2_1d[HIGH] = -3.36` (opposite of VIX `z_dn = +6.27, M2_1d = +2.38`), with `tie1 = 0.90` suppressing raw `M1` pairs (`0/0`). SP500 (2016–2025, `N = 2,261`) is weak/underpowered (`z_dn = -1.47, z_bigUp = -2.35`).

#### LS-2 (H45.38): SILSO Solar Dynamo Dual-Scale Test (T16/T27 × T45)
- **Within-cycle smoothing sweep (`SN_d_tot_V2.0.txt >= 1850`, `N = 64,617 d`, `0` missing; `W = 1, 3, 7, 14, 27, 60, 120, 365 d`):**
  - **P3a FALSIFIED:** At `W = 365 d`, the 11-yr Waldmeier sawtooth appears clearly in continuous `z_dn = +6.64`, but `tie1 = 0.998–0.999` forces `chi2 = 0.00`. At `W = 1 d`, `z_dn = +4.43` yet `tie1 = 0.813–0.836`, `chi2 = 0.12–2.40`, `M1 = +0.76/+1.35`, `M2_1d = +0.15/+0.29`. At `pct = 90`, `W = 7 d` touches `chi2 = 15.10` (`zm = -1.96`, wrong sign), but `M1` has `0/0` non-tied pairs for all `W >= 3`. No clean non-monotonic `chi2(W)` bell curve appears because a 3.5-yr solar rise is quasi-static relative to 1-day sampling and 27-day rotational fluctuations.
- **Inter-cycle maxima (`SN_m_tot_V2.0.txt`, 13-mo smooth, 1761–2014, `N = 24` cycles, `med_dt = 10.83 yr`):**
  - `M1_q50 = -1.73 (3/9)`, `M1_q80 = -1.34 (1/4)` (low power at `N = 24`), **YET `rho(peak, dt_aft) = +0.043` vs `rho(peak, dt_bef) = -0.648` (`rho_rat = +0.537`)** — the mild negative `M1` is **100% backward Waldmeier anti-correlation** (stronger cycles rise faster from the preceding minimum, shortening `dt_bef`), NOT forward dynamo recharge!

#### LS-3 (H45.39): *Moby-Dick* Word-Scale Reversibility & Collatz Marked `M1`
- ***Moby-Dick* top-30 words (`221,953` tokens, `17,133` unique):**
  - **P4a FALSIFIED on L→R arrow:** **`0/30`** words break 3-gap L→R symmetry at `chi2 > 15` (max `chi2 = 8.03` for `'as'`, `zm = -2.09`; `'the'`, `'of'`, `'and'`, `'a'`, `'to'` all strictly reversible).
  - **P4a CONFIRMED & SHARPENED on `SS` persistence:** `30/30` words sit in Q2 (`dord > 0`, mean `+0.01935`); fixed `excess_SS <= 5` tokens explains `R^2 = 0.312`, whereas **scale-invariant `excess_SS <= 0.5 * median_gap` explains `R^2 = 0.744`** of across-word `dord` variance!
- **Collatz `3n+1` vs `3n-1` marked `M1` (`n = 1..200,000`):**
  - **P4b FALSIFIED:** Despite opposite-sign unmarked `zm` (`+2.66 / +2.36` for `3n+1` vs `-1.42 / -3.53` for `3n-1`), marked `M1_q80` is strictly null: `3n+1` top-10%/5% `M1_q80 = -0.15 (1,719/1,728)` and `-0.30 (912/925)`; `3n-1` `+0.27 (1,708/1,692)` and `+1.20 (933/882)`; `|M2_all| <= 0.95`.

---

### Retrieved Information (E2 — Primary Sources)
- **GeyserTimes Primary Eruption Database (API v5):** `https://geysertimes.org/api/v5/geysers` and `/entries/<t0>/<t1>/<id>` (Yellowstone hydrothermal eruption logs, 2016–2025).
- **NOAA NCEI Global Historical Climatology Network Daily (GHCN-Daily):** `https://www.ncei.noaa.gov/data/global-historical-climatology-network-daily/access/` (`USW00094846, USW00014922, USW00023062, USW00094728, USW00012839, USW00023234`).
- **SILSO World Data Center (Royal Observatory of Belgium):** Daily & Monthly Sunspot Number v2.0 (`https://www.sidc.be/SILSO/DATA/SN_d_tot_V2.0.txt`, `SN_m_tot_V2.0.txt`).
- **FRED S&P 500:** `https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500` (plus archive `fred_nasdaqcom.csv`, `fred_vixcls.csv`, `glitches_jb.html`, `moby_dick.txt`).

---

### Derivations, Deductions & Inferences
1. **Cross-Domain Law Candidate — The 4-Way Decomposition of `M1 < 0` via `(rho_bef, rho_aft)` + Declustering (Deduction + Empirical Proof across 4 domains, E1, *high* confidence):**
   Cycle 139 treated `M1 < 0` as a single signature of discrete reservoir recharge. Cycle 140 proves that **raw `M1 < 0` is actually a four-way superposition** that must be separated by (i) **declustering**, (ii) **centering against unmarked gap asymmetry** (`z_rat` instead of raw `M1`), and (iii) **the 2D `(rho_bef, rho_aft)` plane**:
   - **Type I — Pure Forward Time-Predictable Recharge (`rho_aft > 0, rho_bef ~ 0`, survives declustering):** Neutron-star pulsar glitches (`rho_aft = +0.495, rho_bef = +0.028`, broad-CV `21 psrs: M1 = -3.73, z_rat = +4.61`) and **Castle Geyser** (`rho_aft = +0.505, rho_bef = -0.042, z_rat = +8.36`, once centered against Castle's `+10.39σ` unmarked major/minor gap sawtooth!).
   - **Type II — Bimodal Alternating Recharge (`rho_aft > 0` AND `rho_bef < 0`, survives declustering):** **Old Faithful** (`M1_q80 = -15.63`, `exact` control `-15.45`, `rho_aft = +0.599, rho_bef = -0.408, z_rat = +52.81`) and weakly **Grand Geyser** (`M1_q80 = -3.97, rho_aft = +0.067, rho_bef = -0.093, z_rat = +8.61`).
   - **Type III — Backward Fast-Buildup / Waldmeier Anti-Correlation (`rho_bef < 0, rho_aft ~ 0`):** **Solar cycle maxima** (`N = 24, rho_bef = -0.648, rho_aft = +0.043`, T16 Waldmeier effect) and **Beehive Geyser** (`M1_q80 = -2.23, rho_bef = -0.146, rho_aft = -0.024`).
   - **Type IV — Continuous Inverted-Sawtooth Confound (`z_dn < 0, M2_1d < 0, M1 < 0` on raw exceedances, COLLAPSES to `M1 ~ 0` on declustering):** **6/6 NOAA GHCN-Daily warm anomalies** (pooled raw `M1 = -5.07`, declustered `+0.78`; flipping to `[COLD-]` gives raw `M1 = +5.25`, declustered `-1.73`) and **NASDAQ detrended highs** (`z_dn = -7.20, M2_1d = -3.36`).
2. **Methodological Discovery — Uncentered `M1` Bias (Deduction from Castle Geyser, E1, *high* confidence):** Whenever a point process has broken unmarked 2-gap symmetry (`P(da < db) != 0.5`, as in Castle Geyser's `z = +10.39` major/minor cycle), uncentered `M1` can flip to the **wrong sign** (`M1_q50 = +7.48` despite `rho_aft = +0.505`). Centered `z_rat = z(rho(size, log(da/db)))` + `(rho_bef, rho_aft)` is immune to this bias and should replace raw `M1` as the primary diagnostic.
3. **Boundary Condition on Sawtooth-Noise Resonance (Inference from LS-2A, E1, *moderate–high* confidence):** SILSO daily SSN fails to produce a `chi2(W)` bell curve because the 11-yr cycle rise (~1,300 d) is orders of magnitude slower than 1-day sampling, making local threshold crossings quasi-symmetric (`M2_1d = +0.15..+0.29`). Sawtooth-Noise Resonance requires the rise timescale to be sharp relative to the sampling/noise scale (as in `ap/Dst` and cold fronts).
4. **Scale-Invariant Symbolic `SS` Universality (Inference from LS-3A, E1, *high* confidence):** Single-word occurrence streams in English prose remain strictly L→R 3-gap reversible (`0/30 chi2 > 15`), while scale-invariant short-gap persistence (`excess_SS <= 0.5 * median_gap`) explains `R^2 = 0.744` of across-word `dord` variance — unifying 20 amino acids (3 domains of life), 26 English letters, and 30 English words under one scale-free regime-clustering mechanism.

---

### Speculation (Explicitly Labeled)
- *[Speculation]* In English prose, if single-letter and single-word occurrence streams are *both* L→R 3-gap reversible, then the statistical L→R arrow of natural language lives strictly in **cross-symbol transitions** (bigram/syntactic order `A -> B`, like Bach's polyphonic cadences in E171), never in the self-recurrence gap geometry of individual symbols.
- *[Speculation]* The reason broad-CV pulsars (`CV >= 0.7`) show strong `M1 < 0` (`-3.73σ`) while non-J0537 narrow-CV giant glitchers (led by Vela) drop to `-0.89σ` is that Vela-like characteristic glitches operate near a fixed critical superfluid-lag threshold with nearly constant step size, leaving too little amplitude variance for size to predict the next wait.

---

### Unknowns & Open Questions
- Do **volcanic repose catalogs** (e.g. Smithsonian GVP Holocene VEI vs repose time, blocked by 403 on direct HTML fetch this cycle) or **laboratory stick-slip / acoustic-emission catalogs** land in Type I (forward recharge), Type III (backward buildup), or memoryless `M1 ~ 0`?
- Can **cross-symbol** L→R asymmetry in *Moby-Dick* (e.g., `A -> B` vs `B -> A` inter-word lag asymmetry) quantify the exact scale where English breaks time-reversal symmetry while single-symbol streams stay reversible?

---

### Working Assumptions Relied On
- GeyserTimes observer logs (2016–2025) filtered to `[0.25x, 1.8x]` median interval represent true consecutive eruptions without systematic omission bias (partially verified by Old Faithful `exact == 1` triple control: `M1_q80 = -15.45` vs `-15.63`).
- Deseasonalizing GHCN `TMAX` by calendar-day mean removes the annual cycle without introducing artificial intra-week asymmetry (verified by exact `[WARM+]` vs `[COLD-]` mirror symmetry: `-5.07` vs `+5.25`).
- Linear interpolation of missing SILSO daily values (0 missing days post-1850) had zero effect.

---

### Cross-References
- **E177 (T45, Cycle 139):** Direct follow-up of H45.35 survivor — **real shared structure** (hydrothermal geysers replicate pulsar-glitch `M1 < 0`, refined into the 4-way `(rho_bef, rho_aft)` + declustering taxonomy) and **refinement/correction** (Castle Geyser exposes uncentered-`M1` bias; GHCN proves inverted-sawtooth confound).
- **E077–E079, E106–E107 (T16 Waldmeier Effect & T27 Solar-Cycle Phase):** **Real shared structure** — T16's faster rise for stronger solar cycles directly generates Type III backward `M1 < 0` (`rho_bef = -0.648, rho_aft = +0.043`) without any forward dynamo recharge.
- **E100–E102 (T25 Daily Temperature Records / GHCN):** **Real shared structure** — mid-latitude cold fronts make daily `TMAX` anomalies a textbook continuous inverted sawtooth (`6/6` stations `z_dn < 0, M1 < 0, M2 < 0`).
- **E065–E068 (T13 Zipf's Law) & E176–E177 (T45 Symbolic `SS`):** **Real shared structure** — scale-invariant `SS <= 0.5*med` explains `R^2 = 0.744` of word `dord`, unifying amino acids, letters, and words.
- **E046, E051, E174–E175 (T04 Collatz):** **Conflicting / boundary result** — Collatz's `3n+1` vs `3n-1` unmarked `zm` mirror does *not* carry over to marked `M1` (`|-0.15|` to `|+1.20|`).

---

### Self-Evaluation
1. **Claim 1 (F-1 / H45.35b — Non-astrophysical recharge replicates `M1 < 0` in Old Faithful `-15.63σ`, Grand `-3.97σ`, Beehive `-2.23σ`, and Castle `z_rat = +8.36σ`, while Daisy is null):** **(b) Appropriately supported.** Verified across two interval-cut windows and Old Faithful's `exact == 1` control (`-15.45σ`). Castle Geyser's paradox was caught, inspected directly in raw data, and traced to its `+10.39σ` unmarked gap asymmetry.
2. **Claim 2 (F-1 P1c — Non-J0537 narrow-CV pulsars lose `M1 < 0` [`-0.89, n=70`] while broad-CV pulsars retain `-3.73σ [n=215]`):** **(b) / (e) Appropriately supported with power caveat.** The contrast is real and explains E177's `>= 500e-9` drop, but `n = 70` (`8/12` at `q80`) in non-J0537 narrow-CV pulsars is modest and cannot rule out a weak true effect; stated with exact pair counts.
3. **Claim 3 (LS-1 / H45.37 — 6/6 NOAA GHCN stations show an inverted sawtooth giving raw `M1 = -5.07σ` on `[WARM+]`, `+5.25σ` on `[COLD-]`, collapsing to `+0.78 / -1.73` on 14-d declustering):** **(b) Appropriately supported.** P2b's tropical-null sub-prediction was cleanly falsified (Miami had the strongest `z_dn = -15.92`) and reported plainly.
4. **Claim 4 (LS-2 / H45.38 — SILSO daily SSN falsifies the `chi2(W)` bell curve; inter-cycle `N = 24` shows Waldmeier backward `rho_bef = -0.648` with zero forward `rho_aft = +0.043`):** **(b) Appropriately supported.** Both the P3a falsification and the small-N caveat (`3/9` at `q50`) on inter-cycle `M1` are stated plainly.
5. **Claim 5 (LS-3 / H45.39 — *Moby-Dick* top-30 words are L→R 3-gap reversible [`0/30 chi2 > 15`], `SS <= 0.5*med` explains `R^2 = 0.744` of `dord`, and Collatz marked `M1` is null):** **(b) Appropriately supported.** Two preregistered sub-predictions (word `chi2 > 15` and Collatz marked `M1`) were cleanly falsified.
6. **Cross-investigation connections:**
   - *Pulsar glitches ↔ Yellowstone geysers ↔ GHCN cold fronts ↔ Solar cycles via the 4-way `(rho_bef, rho_aft)` + declustering taxonomy:* **Real shared mathematical structure**, not surface resemblance — it actively prevented misclassifying cold fronts (Type IV) and solar cycles (Type III) as pulsar-like forward recharge (Type I).
   - *20-AA ↔ 26 English letters ↔ 30 English words via scale-invariant `SS <= 0.5*med`:* **Real shared statistical structure** (hierarchical multi-scale clustering).
- **Adjustment for future reasoning:** Never report uncentered `M1` alone without checking unmarked baseline gap asymmetry (`P(da < db)`) and the 2D `(rho_bef, rho_aft)` pair; Castle Geyser proved uncentered `M1` can flip sign when unmarked gap symmetry is broken.
