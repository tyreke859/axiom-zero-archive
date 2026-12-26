# Cycle 135 Pre-Registration (E173 — 2026-12-26 PT)

## F1 (Survivor Follow-up): H45.13e (T35 × T45) — IBTrACS SH-Peak MJO Wind Lock, Basin Directionality, Deepening Rate dP/dt & NH-Peak Inversion
- **F1a (Directional Basin Transitions & MJO Phases):** Decompose IBTrACS USA>=34kt (and WMO>=34kt) consecutive-event arrow into Same-Basin, Cross-Basin Eastward (SI->AU, AU->SP, WP->EP, EP->NA), and Cross-Basin Westward (SP->AU, AU->SI, NA->EP, EP->WP), plus OMI phases 1–8 in SH Peak (Dec–Mar) and NH Peak (Aug–Oct).
  - *Prediction:* If SH Peak MJO-Active arrow is driven by eastward MJO/Kelvin-wave propagation, Cross-Basin Eastward transitions will exceed Westward in the 3–7d window and peak in OMI phases 3–6. If Same-Basin dominates or Eastward ≈ Westward, the arrow is a local ramp/clustering asymmetry rather than cross-basin eastward wave propagation.
- **F1b (Dynamic Deepening Rate dP/dt vs Static Pressure):** Test 24-hour deepening onset (dP/dt <= -5 mb/24h and <= -8 mb/24h in WMO_PRES and USA_PRES) vs static WMO_PRES <= 1004 mb.
  - *Prediction:* Dynamic deepening removes inter-basin monsoon-trough pressure offsets and recovers SH Peak MJO-Active χ² >= 8, whereas static WMO_PRES <= 1004 mb stays reversible.
- **F1c (NH Peak Inversion Replication):** Check if NH Peak (Aug–Oct) OMI < 1.0 inversion (χ² = 10.60 in USA>=34kt) replicates in WMO>=34kt and identify which basin (WP/EP/NA) carries it.

## LS-1 (Bold Long Shot 1): H45.22 (T08 × T45) — Structural Origin of Soluble Prokaryotic Glycine Δr_ord & (4,4) O/E = 1.62
- **Rival hypotheses:** Candidate A (tiny tail of Gly-rich repeat proteins hijacks StrictSol Δr_ord) vs Candidate B (universal soluble-enzyme fold architecture).
- *Prediction:* Removing the top 2% of soluble proteins (by Δr_ord contribution) in E. coli, B. subtilis, and M. jannaschii will drop StrictSol Δr_ord by >50% if Candidate A holds, vs retain >70% if Candidate B holds. Also compute full 20-AA StrictSol Δr_ord spectrum and inspect top contributing FASTA headers.

## LS-2 (Bold Long Shot 2): H45.23 (T45 × Meteorology/Outbreaks) — SPC Tornadoes (1950–2024) in 2D (Δr_marg, Δr_ord) Phase Plane & L-RES Blind Thinning
- **Dataset:** notes/cycle99/torn.csv (~70k US tornadoes, 1950–2024).
- *Predictions:* (1) SPC tornadoes sit deep in Q2 (Δr_marg < -0.05, Δr_ord > +0.05). (2) Under L-RES blind thinning p in [0.001, 1.0], |A_3(p)| shows a non-monotonic bell curve with p*(EF)*N(EF) ≈ const across EF0+, EF1+, EF2+, EF3+ (testing generalization of ComCat H45.19). (3) Separate intra-day diurnal heating arrow from multi-day synoptic outbreak arrow via daily outbreak counts (>=K tornadoes/day).

## LS-3 (Bold Long Shot 3): H45.24 (T45 × T24 × T04) — Primorial Sieve Convergence of Primes & Chaotic Return Times in 2D (Δr_marg, Δr_ord)
- **Part A (Primes):** Compare true primes in [10^4, 1.5×10^6] against Cramér–Primorial models mod P_k# = 1, 2, 6, 30, 210, 2310, 30030.
  - *Prediction:* Δr_ord(P_k#) converges to >=98% of true Primes' Δr_ord by mod 30030 (zero non-sieve GUE rigidity at N~10^6), OR leaves a >3σ non-sieve residual.
- **Part B (Chaotic Maps):** Map return times of Logistic (r=4), Tent, Hénon, and Chirikov Standard Map (K=0.9716 sticky KAM vs K=5.0 strongly chaotic) onto the 2D (Δr_marg, Δr_ord) phase plane.
  - *Prediction:* Hyperbolic/strongly chaotic maps sit near Renewal (|Δr_ord| < 0.005), while sticky KAM Standard Map (K=0.9716) jumps into Q2 (Δr_marg < 0, Δr_ord > 0).
