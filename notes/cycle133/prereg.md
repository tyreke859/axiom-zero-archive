# Cycle 133 Pre-Registration (2026-12-25 PT)

Written BEFORE running any Cycle 133 scripts.

## 1. Survivor Follow-Up 1 — H45.13b (T35 × T45): IBTrACS Cross-Basin 34-kt Coupling / Anti-L-SUPER
- **Question:** Why does IBTrACS `USA>=34kt` (1980–2025, N=3,920) have zero 3-gap arrow in individual NH basins (`χ²_mc = 0.40–2.00`) and zero arrow for `first_fix` (`0.86`), yet `χ²_mc = 17.74` globally (`9.72` NH-only) that independent basin-year shuffling erases to `2.65`?
- **Competing hypotheses & predictions:**
  - **H45.13c (Agency/Reporting Artifact):** Split by agency: NHC-only (`NA+EP`), JTWC-only (`WP+SI+SP+NI`), NH-JTWC vs SH-JTWC, and `WMO_WIND>=34kt`. If agency-driven, `WMO_WIND>=34kt` collapses (`χ²_mc < 6`) or the signal isolates to one agency/era.
  - **H45.13d (Physical Cross-Basin Synoptic/MJO Envelope or Wave Triggering):** If physical, `WMO_WIND>=34kt` retains `χ²_mc >= 10`, modern satellite era (2003–2025) retains the arrow, and triplet gap-scale decomposition + 3-timescale null shuffles (independent basin-year shuffle, global whole-year shuffle, within-month ±15d jitter) pinpoint whether the coupling timescale is `<1d`, `1–15d` (synoptic/MJO), or `30–90d` (seasonal-interannual). Also test directional cross-basin transitions (`WP→EP` vs `EP→WP`, `EP→NA` vs `NA→EP`, `WP→NA` vs `NA→WP`).
  - **H45.13e (Subset-Size Anti-L-SUPER Curve):** Compute mean `A_3(K)` and `χ²_mc(K)` across all `C(6, K)` basin subsets for `K = 1..6`.

## 2. Survivor Follow-Up 2 — H45.15b (T13 × T45): Bach 370 Interior Tonal Cadential Arrow vs Modal Polyphony
- **Question:** Is Bach 370's interior (15%–85%) Tonic (`χ²_3 = 49.92`) and Dominant (`39.83`) 3-gap burst-relaxation arrow a genuine temporal pitch-class cadence arrow, or an artifact of interleaving 4 simultaneous voices with random tie-breaking (chord doubling at cadences)?
- **Predictions:**
  - **F2a (Representation Control):** Collapse each `t_step` to unique pitch-class onsets (`Δt_step`, no intra-chord voice interleaving) AND test each individual voice separately (`Bass, Tenor, Alto, Soprano`). If voice-doubling artifact, both chord-collapsed and single-voice Tonic/Dominant `χ²_3` collapse to `< 8`. If genuine, at least one single voice (predicted: Bass or Soprano) and/or chord-collapsed `Δt_step` retains `χ²_3 >= 15`.
  - **F2b (Fermata Excision):** Excise events within `±2` and `±4` time-steps of every internal `;` fermata in Bach 370. If phrase-cadential, Tonic/Dominant `χ²_3` drops by `>= 60%`.
  - **F2c (Cross-Composer Comparison):** Run identical chord-collapsed and single-voice tests on Josquin (`476` works) and Dufay (`37` works) in JRP.

## 3. Bold Long Shot 1 — H45.17 (T08 × T45): The Glycine +6σ Repulsion Paradox
- **Theory:** Cycle 132 found Glycine (`G`) has `z = +5.29 to +6.77` (`Δr > 0`) across all 7 proteomes (3 domains of life) even after repeat masking, `g>=2`, and 25-aa block shuffling, YET `O/E(g=1..4) = 1.03–1.06` (short gaps are enriched, not depleted!). We hypothesize that `Δr > 0` decomposes into two distinct mechanisms: (1) **consecutive-gap correlation** `Δr_order = r_obs - r_gap_perm` (periodic motifs like `GxG`, `GxxG`, `GxxxG` giving `ρ_1 > 0`), and (2) **marginal tail-truncation / max-gap ceiling** `Δr_marginal = r_gap_perm - r_seq_perm` (fewer long G-free stretches than geometric null, lowering gap CV `σ_g/μ_g` without depleting `g=1..4`).
- **Predictions:** Across all 20 AAs in all 7 proteomes, compute exact gap-permutation decomposition `Δr_total = Δr_marginal + Δr_order`, lag-1 gap correlation `ρ_1`, gap `CV / CV_null`, tail excess `P(g > 2μ) / P_null(g > 2μ)`, and `O/E(g)` for `g=1..15`. Predict that `G`'s `+6σ` `Δr` is dominated by either `Δr_order >= 40%` (periodic motif runs) or `CV/CV_null < 0.95` + `P(g > 2μ) < P_null` (sub-exponential G-free desert ceiling), cleanly distinguishing `G` from hard-core repellers like `P` (`g=1` depletion) and α-helix repellers `I/L`.

## 4. Bold Long Shot 2 — H45.18 (T45 × T35 × T38): Envelope-Resolution Anti-L-SUPER
- **Theory:** Superposing `K` conditionally-independent inhomogeneous Poisson streams that share an asymmetric burst-relaxation rate envelope `λ(t)` (fast rise, slow decay) yields a **non-monotonic** `A_3(K)` curve: near-zero at `K=1` (too sparse to sample 3 gaps per burst), rising sharply to a peak at `K* ~ 2–5 / (λ τ_burst)` (**Anti-L-SUPER**), then decaying back toward 0 at large `K` (**L-SUPER**).
- **Predictions:**
  - **P-E1 (Synthetic):** Verify non-monotonic `A_3(K)` across `K = 1, 2, 3, 5, 10, 20, 50` for conditionally-independent inhomogeneous Poisson streams sharing a fast-rise/slow-decay rate envelope.
  - **P-E2 (ComCat Thinning):** Randomly thin ComCat 26-yr M>=4.5 earthquakes at local scale (`L=1°` and `L=2°`) across `p = 1.0, 0.5, 0.25, 0.10, 0.05`; predict `A_3(p)` decreases monotonically as `p` drops (sparse thinning erases burst resolution), OR peaks at intermediate `p` if local cells are over-sampled.
  - **P-E3 (IBTrACS Envelope Test):** Estimate an empirical smooth global storm-rate envelope `λ_hat(t)` from IBTrACS `USA>=34kt` at bandwidths `σ = 3d, 7d, 15d, 30d`, generate conditionally-independent inhomogeneous Poisson realizations from `λ_hat(t)`, and test whether they reproduce IBTrACS's empirical `χ²_mc ≈ 17.7` and `K=1..6` anti-L-SUPER rise!
