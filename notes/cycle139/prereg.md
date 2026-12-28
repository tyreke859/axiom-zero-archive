# Cycle 139 Preregistration (2026-12-27 PT) — Thread T45 (Cross-cutting T36, T38, T08, Hydrology, Astrophysics, Linguistics)

## F-1 (Survivor Follow-up — H45.32b): Hourly Kyoto WDC Dst & NASA OMNI2 (1963–2025)
Follow-up of Cycle 138 survivor H45.32 (GFZ 3-hourly ap>=48 intra-storm arrow chi2=34.79, zm=+5.03 vs inter-storm reversibility).
- **Primary data:** NASA SPDF OMNI2 hourly merged dataset (1963–2025, ~552,000 hours), containing Kyoto WDC Dst, ap, Kp, IMF Bz (GSM), solar wind speed Vsw, and dynamic pressure P.
- **P1 (Intra-storm arrow & smoothness mechanism):** Test hourly Dst <= -50, -75, -100, -150 nT raw exceedances AND local-minimum sub-dips / onset-rate spikes (dDst/dt <= -15, -25, -40 nT/h). Compare directly against continuous dDst/dt sawtooth (z_down overall, z_up for big drops) and 3-hourly ap. Competing predictions:
  - *P1a (Direct replication):* Raw Dst <= -50/-75 nT exceedances show chi2 >= 15, zm > +2.5, M1 > +2.5, M2 > +2.5.
  - *P1b (Smooth-ramp tie suppression):* Because Dst is smoother than ap, contiguous 1-h runs suppress unmarked zm on raw threshold exceedances, while continuous dDst/dt sawtooth is massive (|z| > 10) and intra-storm sub-peaks / rapid drops retain M2 > +3.
- **P2 (Inter-storm peak reversibility):** Declustered storm peaks (sep >= 24 h, 72 h) at Dst <= -50, -75, -100 nT are strictly reversible (chi2 < 10, |M1| < 2.5).
- **P3 (Era split & CME vs CIR):** Any surviving arrow replicates in 1963–1993 and 1994–2025; compare CME-like (Bz_min <= -15 nT) vs CIR-like (Vsw_max >= 600 km/s, Bz_min > -12 nT) storms.

## LS-1 (H45.34): Cross-Domain Dissipative Reservoir Law — USGS River Flood Hydrographs
- **Primary data:** 6 contrasting USGS daily streamflow stations (parameterCd=00060, ~80–100 yrs each):
  - Flashy rain-driven: Guadalupe River at New Braunfels TX (08168500), French Broad River at Asheville NC (03451500)
  - Large continental: Mississippi River at Vicksburg MS (07289000), Missouri River at Hermann MO (06934500)
  - Snowmelt mountain: Yellowstone River at Corwin Springs MT (06191500), Merced River at Happy Isles CA (11264500)
- **P1:** All 6 rivers exhibit massive continuous hydrograph sawtooth (dQ/dt: z_down > +5 overall, z_up > +3 on big rising-limb jumps).
- **P2:** Top-5% / top-2% exceedances show stronger intra-flood point-process arrow (zm / M2) in flashy rain-driven rivers than in smooth continental/snowmelt rivers (testing smooth-ramp vs bursty-decay geometry), while declustered inter-flood peaks (sep >= 14 d, 30 d) are reversible (chi2 < 10, |M1| < 2.5).

## LS-2 (H45.35): Signed Tripartite M1 Arrow — Reservoir Recharge (M1 < 0) in Pulsar Glitches & Within-AR GOES Flares
- **Primary data:** (a) Jodrell Bank Pulsar Glitch Catalog (jb.man.ac.uk/pulsar/glitches/gTable.html); (b) GOES XRS 1996–2016 flares already on box (notes/cycle136/goes/).
- **P1 (Pulsar glitches):** In PSR J0537-6910 and pooled multi-glitch pulsars (N >= 10 glitches/pulsar, within-pulsar gaps only), marked M1 (large glitch -> longer post-glitch wait, dt_after > dt_before) is significantly negative (M1 < -2.5), demonstrating a signed tripartite M1 axis (+ aftershock / 0 envelope / - recharge).
- **P2 (GOES >= M1.0 dt > 6h residual):** Test whether Cycle 138's -2.82σ M1 residual survives within-Active-Region central-meridian (|lon| <= 45 deg) filtering (M1 <= -2.5), or disappears as an inter-AR superposition artifact.

## LS-3 (H45.36): 1D Symbolic Sequence Spatial Reversibility & SS <= 5 Universality — Proteins (N->C) vs English Prose (L->R)
- **Primary data:** E. coli K-12 proteome (notes/cycle126/data/ecoli_cds.fna) and Project Gutenberg Moby-Dick (pg2701.txt, letters a-z).
- **P1 (Spatial reversal symmetry):** Test all 20 amino acids (N->C) and all 26 English letters (L->R) for 1D gap-sequence reversal asymmetry (chi2, zm). Prediction: English letters break L->R gap-reversal symmetry (>= 3 letters with chi2 > 15), whereas E. coli amino acids are N->C reversible (or asymmetric only at N-terminal residues).
- **P2 (SS <= 5 persistence vs Markov-1):** Test whether Markov-1 bigram null fails on English letters as on prokaryotic 20-AA, whether excess_adjacent_SS <= 5 explains R^2 >= 0.50 of across-letter dord variance, and whether English letters occupy Q4 (dord < 0) rather than Q2 (dord > 0).
