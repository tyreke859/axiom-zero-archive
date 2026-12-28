# Cycle 141 (E179) Preregistration — 2026-12-28 PT

## Context & Survivors
- Checked E178 (Cycle 140) and Open threads: H45.35 survivor from E177 received full follow-up in E178 (H45.35b established on 6 Yellowstone geysers + pulsar CV split). H45.37 (6/6 NOAA GHCN stations + NASDAQ inverted sawtooth) was established in E178. No unfollowed survivor remains pending from E178.
- This cycle tests 4 new cross-domain long shots (H45.40–H45.43) spanning Volcanology, 3.5-Gyr Molecular Biology, Linguistics, Human Cardiology, and Number Theory / Riemann Zeros.
- Following E178's methodological adjustment, every M1 test reports BOTH uncentered M1 AND baseline-centered z_rat (against unmarked gap asymmetry P(da < db)) alongside the 2D (rho_bef, rho_aft) pair.

## LS-1 (H45.40): Volcanic Magma-Chamber Recharge in the 4-Way (rho_bef, rho_aft) Taxonomy + T41 Compositional Split
- **Primary dataset:** Smithsonian GVP Holocene Eruptions (WFS `GVP-VOTW:Smithsonian_VOTW_Holocene_Eruptions`, confirmed eruptions with VEI and start dates).
- **Predictions:**
  - **P1a (T41 Compositional Confound):** Pooled across all confirmed eruptions (1850–2026, VEI recorded, dt > 0), both `rho_bef` and `rho_aft` are strongly positive (`> +0.25`, `p < 1e-10`), and drop by `> 50%` when computed within-volcano (pooled within-volcano z-scored / rank correlations across volcanoes with `N >= 10` VEI-recorded eruptions).
  - **P1b (Within-Volcano Recharge Regime):** Within-volcano (1850–2026, robustness check 1950–2026, `N >= 10` per volcano), magma recharge is **Type III+ size-predictable** (`rho_bef >= +0.10`, `rho_bef > rho_aft`, `|z_rat| >= 2.5`). Falsified if within-volcano repose is memoryless (`|rho_bef| < 0.08`, `|rho_aft| < 0.08`, `|z_rat| < 2.0`) or pure Type I forward (`rho_aft > +0.10, rho_bef ~ 0`).
  - **P1c (Castle Uncentered-M1 Reporting-Completeness Bias):** On the longer historical catalog (1500–2026), unmarked `P(da < db)` is significantly `< 0.50` (`z < -3.0`) because rising reporting completeness shortens recorded repose intervals over time, creating a measurable divergence between uncentered `M1` and centered `z_rat`.

## LS-2 (H45.41): Cross-Symbol Directed Lag Arrow Z_lag(A, B) in 3.5-Gyr Proteome Interiors vs Moby-Dick
- **Diagnostic:** For ordered distinct symbol pair `(A, B)`, at every interior occurrence of `A`, compute `d_next(B)` and `d_prev(B)` (discarding ties and missing endpoints). `p_fwd(A, B) = P(d_next(B) < d_prev(B))` and `Z_lag(A, B) = (k_fwd - n/2) / sqrt(n/4)`. Exact stationary-reversible null: `E[p_fwd] = 0.5`. Also compute protein-reversal / block-reversal null and decompose by `d_min = min(d_next, d_prev)` into `d_min = 1`, `d_min in [2, 5]`, and `d_min >= 6`.
- **Datasets:** *Moby-Dick* (`notes/cycle139/moby_dick.txt`, 26 letters & top-30 words); 7 3-domain proteomes on box (*E. coli*, *B. subtilis*, *B. theta*, *M. jannaschii*, *H. volcanii*, *S. cerevisiae*, *H. sapiens*), trimmed to interior `pos in [30, L-30)` on proteins with `L >= 120`.
- **Predictions:**
  - **P2a (*Moby-Dick* Calibration):** Both 26 letters (325 pairs) and top-30 words (435 pairs) strongly break detailed balance (`> 40%` of pairs with `|Z_lag| > 4`, max `|Z_lag| > 20`); letters retain signal at `d_min >= 6`, while words concentrate at `d_min = 1..5`.
  - **P2b (3.5-Gyr Conserved Proteome Interior N->C Arrow):**
    1. *E. coli* interior (`[30, L-30)`) has `>= 10` AA pairs with `|Z_lag| > 4.0` (surviving protein-reversal permutation null `p < 0.001`).
    2. The 190-pair signed `Z_lag(A, B)` vector correlates at `Pearson r >= +0.40` (`p < 1e-6`) across Bacteria (*E. coli* vs *B. subtilis*), Bacteria vs Archaea (*E. coli* vs *M. jannaschii*, 3.5 Gyr), and Bacteria vs Eukarya (*E. coli* vs *S. cerevisiae*, *H. sapiens*).
    3. Scale decomposition: the cross-domain conservation holds in BOTH `d_min = 1` (dipeptide) AND `d_min in [2, 5]` (helix/turn, `r >= +0.35`), while `d_min >= 6` is tested with an explicit falsification threshold (`|r| < 0.20` => long-range protein interior is N->C reversible).

## LS-3 (H45.42): Human Cardiac RR Intervals (PhysioNet Fantasia, 5 Young vs 5 Elderly) in the T45 Sawtooth & 4-Way Taxonomy
- **Primary dataset:** PhysioNet Fantasia subset (`Y1.txt–Y5.txt` young, `O1.txt–O5.txt` elderly, ~75,000 beats).
- **Predictions:**
  - **P3a (Continuous Sawtooth & Aging):** `>= 4/5` Young subjects show a significant continuous RR sawtooth (`|z_dn| >= 3.0`), with stronger mean `|z_dn|` in Young than Elderly.
  - **P3b (Type IV Continuous Sawtooth vs Discrete Recharge):** On raw extreme RR tails (`>= q90` long pauses vs `<= q10` fast runs), `M1` and `M2` are non-zero and opposite-signed between long and short tails, and collapse toward reversible (`|M1| < 2.0`) under 10-beat respiratory-cycle declustering (Type IV), unless ectopic compensatory pauses yield a surviving Type I `rho_aft > 0` after declustered short beats.

## LS-4 (H45.43): Number-Theoretic Calibration — Primes (mod 6 / mod 10 & gaps) and Riemann Zeros (Type 0 Symmetric Repulsion)
- **Datasets:** First 500,000 primes (generated by sieve) and `notes/cycle72/zeros6.gz` (100,000+ Riemann zeros).
- **Predictions:**
  - **P4a (Primes Cross-Symbol Calibration vs Prime Gaps):** Residue classes mod 6 (`{1, 5}`) and mod 10 (`{1, 3, 7, 9}`) exhibit massive, exact cross-symbol lag arrows (`Z_lag(5, 1) > +50`, cyclic `1->3->7->9->1` mod 10) while individual residue classes stay 3-gap reversible (`chi2 < 10`). Prime gaps `g_n` show slight secular upward drift (`P(da < db) > 0.5`) but strictly null centered `M1` (`|z_rat| < 2.5`).
  - **P4b (Riemann Zeros — Type 0 Symmetric Level Repulsion):** Unfolded Riemann zeros show strong negative lag-1 gap correlation on BOTH sides (`rho_bef < -0.20` AND `rho_aft < -0.20`) that is strictly symmetric (`|rho_bef - rho_aft| < 0.02`, `|z_rat| < 2.5`, unmarked `chi2 < 10`), establishing the `(-, -)` Type 0 quadrant of the 2D `(rho_bef, rho_aft)` plane.
