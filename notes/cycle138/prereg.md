# Cycle 138 Pre-Registration (2026-12-27 PT)

## F1 — Survivor Follow-Up (H45.30b, T45 × T36 × T38): Repeating FRBs vs ComCat Earthquakes & GOES Solar Flares
- **Primary datasets:**
  1. FAST FRB 20121102A (Li et al. 2021, Nature 598, 267; N=1,652 bursts, from arXiv:2107.08205 source)
  2. FAST FRB 20220912A (Zhang et al. 2023, ApJ 955, 142; N=1,076 bursts, from VizieR J/ApJ/955/142/table1)
  3. FAST FRB 20201124A (Xu et al. 2022, Nature 609, 685; N=1,863 bursts, notes/cycle137/frb20201124a_fast_bursts.txt)
  4. Positive control: ComCat global M>=4.5 earthquakes (notes/cycle100/glob_20*.csv)
  5. Comparison control: NOAA GOES XRS Solar Flares 1996–2016 (notes/cycle136/goes/)
- **Predictions (H45.30b: Symmetric Envelope / Non-Omori):**
  - P1 (Unmarked 3-point reversibility): Both new FAST repeaters land in Q2 (dmarg < 0, dord > 0) and remain time-reversible (chi2 < 7.81 at df=3, |zm| < 2.0) at min_sep=1.0s, under fluence/SNR cuts, and under L-RES blind thinning (p=0.5, 0.25).
  - P2 (Bimodal timescale split): Neither short-wait (<1s, <10s) nor long-wait (>=10s) regimes exhibit an Omori arrow (|zm| < 2.5).
  - P3 (Marked Energy/Fluence Mainshock->Aftershock test): ComCat earthquakes show massive positive marked asymmetry (z_dt > +5 for dt_after < dt_before around top-20% events; z_E > +5 for E_{i+1} < E_i on short gaps). All 3 FAST FRBs show |z_dt| < 2.5 and |z_E| < 2.5. Any repeater with z_dt > +3 or z_E > +3 falsifies H45.30b.

## LS-1 — Bold Long Shot 1 (H45.31, T08 × T45): Cracking the 3.5-Gyr Conserved 20-AA dord Hierarchy
- **Primary datasets:** E. coli, B. subtilis, M. jannaschii unfiltered proteomes (notes/cycle126/data/ecoli_cds.fna, notes/cycle127/data/bsubtilis_cds.fna, notes/cycle127/data/mjannaschii_cds.fna).
- **Predictions:**
  - H45.31a (Markov-1 dipeptide null): Synthetic proteomes matching each organism's 1st-order Markov transition matrix reproduce r > 0.80 with observed 20-AA dord.
  - H45.31b (Multi-residue alternating-gap / domain modulation): If Markov-1 fails (r < 0.50), decompose dord additively by gap-pair bin and test lag-1 log-gap correlation, exact-spacing tandem runs (g_i == g_{i+1}), and intra-protein coarse-window heterogeneity vs short-range alternating gaps.

## LS-2 — Bold Long Shot 2 (H45.32, T45 × T36 × T38): GFZ 3-Hourly Geomagnetic Storms (ap, 1932–2026)
- **Primary dataset:** GFZ Niemegk Kp_ap_Ap_SN_F107_since_1932.txt (1932–2026, ~277,000 3-hour intervals).
- **Predictions:**
  - P1 (Intra-storm dissipation arrow): Raw exceedance runs of ap >= 48, 80, 111 nT and rapid-onset spikes (d_ap >= +40, +60 nT) show Q2 clustering AND a strong positive time-reversal arrow (zm > +3, chi2 > 15) + marked decay asymmetry (ap_{i+1} < ap_i, z_E > +5).
  - P2 (Declustered inter-storm control): Distinct storm peaks separated by >=24h or >=72h collapse back to time-reversible (chi2 < 7.81, |zm| < 2), isolating the arrow strictly to intra-storm ring-current dissipation.

## LS-3 — Bold Long Shot 3 (H45.33, T45 × Econophysics): Financial Market Crashes & Volatility (NASDAQCOM 1971–2026, VIXCLS 1990–2026)
- **Primary datasets:** FRED NASDAQCOM (daily 1971–2026) and FRED VIXCLS (daily 1990–2026).
- **Predictions:**
  - P1 (Unmarked 3-point test): Top-2%/5% daily |r_t| exceedances, bottom-2% crash days, and VIX >= 30/35/40 land deep in Q2. Omori/Hawkes hypothesis predicts zm > +3 (chi2 > 15); symmetric stochastic-volatility envelope predicts chi2 < 7.81 (|zm| < 2).
  - P2 (Marked crash-aftershock test): Test whether top-20% |r_t| or big negative crash days have dt_after < dt_before (z_dt > +3) and whether VIX exhibits asymmetric fast-spike / slow-relaxation (z_E > +3).
