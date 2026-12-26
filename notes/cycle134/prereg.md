# Cycle 134 Pre-Registration (2026-12-26 PT)

Written before running any Cycle 134 analysis scripts.

## F1 — Survivor Follow-Up: H45.13c (T35 × T45) IBTrACS 3–7d Cross-Basin Cyclogenesis Coupling
- **F1a (NOAA PSL OMI & ROMI MJO Conditioning):** Join IBTrACS `USA>=34kt` (1980–2025) with daily NOAA PSL OMI (1979–2021 `omi_7921.txt` + 2022–2025 `omi_9126.txt`; cross-checked with `romi.txt`). Split 4-storm triplets by mean MJO amplitude: Active (`amp >= 1.0`) vs Quiet (`amp < 1.0`), and by MJO phase / `d(amp)/dt`.
  - *Prediction (MJO-driven):* `A_3(Active) > 1.5 * A_3(Quiet)` with burst-relaxation sign concentrated in Active periods.
  - *Falsification:* Equal or stronger `A_3` in MJO-Quiet (`amp < 1.0`) falsifies MJO amplitude as primary driver (leaving faster Kelvin waves or operational wind-threshold effects).
- **F1b (L-RES Thinning of NH Peak Aug–Oct vs SH Peak Dec–Mar):** Thin NH Peak (`N=1,671`, `A_3=0.0466`) at `p = 1.0, 0.7, 0.5, 0.35, 0.25, 0.15`.
  - *Prediction (L-RES over-sampling):* `A_3_mc(p)` rises above `0.075` at intermediate `p`.
  - *Falsification:* Flat or declining `A_3_mc(p)` means NH Peak is genuinely less coupled than SH Peak.
- **F1c (Independent Non-USA Agency & Pressure-Only Genesis Controls):** Test `WMO_PRES <= 1004, 1002, 1000, 998, 995 mb`, `USA_PRES <= 1004, 1002, 1000 mb`, and non-USA agency wind thresholds (`TOKYO`, `BOM`, `CMA`, `REUNION`).
  - *Prediction (physical cyclogenesis):* Pressure-defined TS-onset (`<= 1002–1004 mb`) reproduces `S_inc > +0.015`, `chi2_mc >= 8`.
  - *Falsification:* Reversible pressure genesis (`chi2_mc < 4`, `S_inc <= 0`) across `995–1008 mb` implicates operational wind-binning/TS-naming.

## LS-1 — Bold Long Shot 1: H45.19 (T45 × T38 × T36 × T13) Quantitative `p*(M)` Scaling & Blind Thinning Discovery
- **LS-1a (ComCat `p*(M)` Gutenberg–Richter Scaling):** Compute `A_3_mc(p)` at `L=1°` for `M >= 4.5, 5.0, 5.5, 6.0` over `p ∈ [1.0, 0.5, 0.25, 0.1, 0.05, 0.02, 0.01, 0.005]`.
  - *Prediction:* `p*(M)` increases monotonically with `M_min` (`p*(4.5) < p*(5.0) < p*(5.5) < p*(6.0)`), with `p*(M) * N(M)` roughly constant.
- **LS-1b (Synthetic `c* = p* mu_B` Universality):** Compare `c*` between exponential-decay bursts and Omori power-law bursts (`p_omori = 1.1`).
- **LS-1c (Blind Thinning Search for Hidden Arrows):** Thin Sunspot group births (`groups.npz`) and high-frequency content words in literature (`pg768.txt`) across `p = 1.0 → 0.02`.
  - *Prediction:* Hidden asymmetric bursts would produce a peak `A_3_mc(p*) > 1.5 * A_3(1.0)` with `chi2_mc > 9.21`.

## LS-2 — Bold Long Shot 2: H45.20 (T45 × T24 × T04 × T08 × T38 × T36 × T13) The 2D `(Delta_r_marg, Delta_r_ord)` Universal Point-Process Phase Plane
- Compute exact `Delta_r_tot = Delta_r_marg + Delta_r_ord` relative to Poisson/exponential baseline (`r_exp = 2 ln 2 - 1 = 0.38629436`) and exact permutation baseline across 7 archive domains: Riemann zeta zeros, primes / primes mod 4, Collatz high-stopping-time integers, ComCat `L=1°`, IBTrACS `USA>=34kt`, Sunspot births, Bach Dominant onsets, and Proteomes (`G, I, L, C, P`).
- *Predictions:*
  - P-2a: Riemann zeros sit deep in Quadrant IV (`Delta_r_marg > +0.15`, `Delta_r_ord < -0.02`) due to GUE negative lag-1 gap correlation (`rho_1 ≈ -0.27`).
  - P-2b: Primes sit in Quadrant IV or renewal axis, separated from bursty/motif systems.
  - P-2c: ComCat, IBTrACS, and Glycine sit in `Delta_r_ord > +0.01`; `I`/`L` sit on the renewal axis (`Delta_r_marg > 0`, `Delta_r_ord ≈ 0`).

## LS-3 — Bold Long Shot 3: H45.21 (T08 × T45) Structural Origin of Prokaryotic Glycine Local `<25 aa` `Delta_r_ord`
- Split `E. coli`, `B. subtilis`, `M. jannaschii` proteomes into putative transmembrane (TM: max 19-aa Kyte-Doolittle hydropathy `>= 1.6`) vs soluble (`< 1.6`) proteins, and test masking `GxxxG` / `GxxxxG` / `GxGxxG`.
- *Prediction (TM-zipper hypothesis):* `Delta_r_ord(TM) > 2 * Delta_r_ord(soluble)`.
- *Falsification:* If soluble proteins retain `>= 70%` of `Delta_r_ord`, TM zippers are not the primary driver.
