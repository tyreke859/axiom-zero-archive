# Cycle 129 Pre-Registration (2026-12-21, ~8:05 PM PST)

No unresolved survivors from Cycle 128 (H45.7 and H45.8 both received full follow-ups and were resolved in E166; H45.6 received Shine-Dalgarno closure).
This cycle tests **four bold cross-archive long shots** spanning T10xT45 (prime mod-q winding reversal), T08xT45 (protein N->C physicochemical & dipeptide currents across 3 domains of life), T31xT14 (crowd-driven halftime comeback & team momentum in 35,000 European football matches), and T28xT10xT24xT29xT38xT39xT13 (unfolding-free RMT gap-ratio spectrum <r_tilde> across 8 archive domains).

---

## LS-1 (H45.9b -- T10 x T45): Prime Mod-q Topological Winding Reversal & Gap-Projection Decomposition
**Theory:** In E166, prime residues mod 10 exhibited a +190.8 sigma winding current (KL_EP ~ (ln p)^-2.24). We hypothesize that the direction and magnitude of prime mod-q winding are governed by competition between the smallest coprime gap classes modulo q weighted by the Hardy-Littlewood singular series S(g):
- **P-LS1a (Mod-8 Winding Reversal):** For q=8 ({1,3,5,7}, uniform step +2), gap g=2 pushes forward (a -> a+2 mod 8) while g=6 (S(6) = 2 S(2)) pushes backward (a -> a-2 mod 8). Therefore at small p (p < 10^3) mod-8 winds forward (J_+2 > 0), but at large p (p in [10^5, 9e7]) mod-8 **reverses direction** and winds backward (J_+2 < 0, |z| > 20), with identical current on all 4 edges by Z/8Z* symmetry.
- **P-LS1b (Mod-12 No-Reversal Dominance):** For q=12 ({1,5,7,11}), g=6 is a self-inverse diagonal involution (1<->7, 5<->11, zero current), while g=2 and g=4 both push strictly forward (1->5->7->11->1). Therefore q=12 never reverses and has KL_EP(12) >> KL_EP(8) (at least 5x larger for p <= 9e7).
- **P-LS1c (Renewal Gap-Projection vs Hardy-Littlewood Excess):** For q=8 (where every even gap preserves oddness so Z/8Z* is closed under all even gaps), an i.i.d. random walk with the exact empirical prime gap distribution P(g) is a legal Markov chain on {1,3,5,7}. If prime mod-8 winding is purely linear-to-cyclic projection of P(g), empirical J_+2(8) matches the i.i.d.-gap renewal prediction within <5% (or |z| < 3). If Hardy-Littlewood prime-pair correlations add a genuinely non-renewal irreversible current, J_+2(8) deviates significantly (>10% or |z| > 5).
- **Disconfirmation:** P-LS1a fails if mod-8 stays forward (J_+2 > 0) for p in [10^6, 9e7]; P-LS1b fails if KL_EP(12) < 5 * KL_EP(8); P-LS1c separates pure projection from non-renewal correlation.

---

## LS-2 (H45.11 -- T08 x T45): Co-Translational N->C Physicochemical & Dipeptide Probability Currents in Bulk Protein Interiors Across All Three Domains of Life
**Theory:** Proteins are synthesized strictly N->C through the negatively charged ribosomal exit tunnel and fold co-translationally. We test whether this physical synthesis arrow imprints a universal N->C directional asymmetry on the bulk interior of proteins (excluding N-terminal res[:50] and C-terminal res[-50:] for proteins of length >= 150) across 7 proteomes spanning Bacteria (E. coli, B. subtilis, B. thetaiotaomicron), Archaea (M. jannaschii, H. volcanii), and Eukaryota (S. cerevisiae, H. sapiens).
- **P-LS2a (N-terminal Benchmark):** In residues 1-50, all 7 proteomes show strong N->C hydropathy and charge asymmetry (|z| > 5).
- **P-LS2b (Bulk Interior Physicochemical Current -- Bold Test):** In bulk interiors (res[50:-50]), measure S_inc on Kyte-Doolittle hydropathy H, net charge Q, and 7-residue smoothed H_7, Q_7. Bold prediction: at least one physicochemical coordinate (H_7 or Q_7) exhibits a consistent-sign, |z| > 4 N->C asymmetry in at least 6 of 7 proteomes across all 3 domains of life, surviving within-protein reversal/shuffle controls.
- **P-LS2c (Universal Asymmetric Dipeptide Core):** In the 20x20 interior amino-acid dipeptide matrix M(A->B) vs M(B->A) (190 unordered pairs), test whether the same specific dipeptide pairs (e.g. proline-adjacent P-X vs X-P or charged-pair dipoles) are directionally asymmetric with the same sign across all 3 domains of life, and check whether this survives controlling for 3-1 DNA dinucleotide bias (expected dipeptide counts from independent frame-3/frame-1 codon-junction frequencies).
- **Disconfirmation:** P-LS2b fails if interior H_7, Q_7 are reversible (|z| < 3) or flip sign randomly across domains; P-LS2c fails if top asymmetric dipeptides are domain-specific or fully explained by 3-1 DNA dinucleotides.

---

## LS-3 (H31.x -- T31 x T14): Crowd-Driven Halftime Comeback & Match-to-Match Team Momentum in 35,000 European Football Matches
**Theory:** Crossing T31 (empty COVID stadiums) with T14 (hot-hand / momentum), we test whether crowd presence amplifies state-dependent psychological dynamics:
- **P-LS3a (Crowd-Driven Halftime Comeback Boost):** Conditioning on pre-match betting odds (implied home win prob from B365) and halftime goal difference d_HT = HTHG - HTAG, compute 2nd-half home goal difference d_2H = (FTHG-HTHG) - (FTAG-HTAG). Bold prediction: when the home team is trailing at halftime (d_HT <= -1), home crowds produce a positive comeback boost (d_2H(crowds) - d_2H(ghost)) significantly larger than the baseline crowd home-advantage boost when tied or leading at halftime (interaction p < 0.01).
- **P-LS3b (Crowd-Driven Within-Season Home Momentum):** For each team-season, compute match-level residual goal difference r_t = GD_t - E[GD_t | B365 odds]. Test whether lag-1 autocorrelation Corr(r_t, r_{t-1}) (overall or home-after-home-win) is positive with crowds (p < 0.01) and drops to <= 0 in empty COVID stadiums.
- **Disconfirmation:** P-LS3a fails if the crowd boost in 2nd half is flat across halftime states (interaction p > 0.05); P-LS3b fails if residual lag-1 autocorrelation is <= 0 or indistinguishable between crowd and ghost eras.

---

## LS-4 (H28.w -- T28 x T10 x T24 x T29 x T38 x T39 x T13): The Unfolding-Free RMT Gap-Ratio Spectrum <r_tilde> Across Eight Archive Domains
**Theory:** Adjacent gap ratio r_tilde_n = min(s_n, s_{n+1}) / max(s_n, s_{n+1}) is invariant to smooth local density drift (Atas et al. 2013: Poisson = 2 ln 2 - 1 = 0.38629, GOE = 0.5307, GUE = 0.5996). We map 8 archive sequences onto <r_tilde> and Delta_r = <r_tilde>_obs - <r_tilde>_shuf (shuffled-gap null isolating inter-gap correlation from marginal shape/discretization):
- **P-LS4a (Riemann Zeros Anti-Correlation Paradox):** Riemann zeros have <r_tilde> approx 0.600 (GUE), yet Delta_r < 0 vs shuffled gaps (because adjacent-spacing anti-correlation rho_1 approx -0.31 pairs large with small gaps, reducing min/max!).
- **P-LS4b (Prime Gaps):** Discretization ties push raw <r_tilde> > 0.3863, while Hardy-Littlewood mod-6 exclusion makes Delta_r < 0 (|z| > 10).
- **P-LS4c (Kepler Multi-Planet Period-Ratio Spacings):** Mutual Hill repulsion puts <r_tilde> in the GOE/GUE range (0.50 - 0.65), far above Poisson 0.3863.
- **P-LS4d (US City Log-Size Spacings):** Exact Pareto order statistics have i.i.d. exponential log-spacings => <r_tilde> = 0.3863 +/- 0.02 and Delta_r approx 0.
- **P-LS4e (CNEOS vs ComCat vs TC Genesis):** CNEOS approx 0.386 (Delta_r approx 0); ComCat Omori clustering has positive gap autocorrelation => Delta_r > 0 (opposite sign to Riemann zeros and primes).
- **P-LS4f (Gutenberg 'the' Inter-Occurrence Gaps):** Syntactic exclusion pushes <r_tilde> > 0.45.