# Cycle 130 Pre-Registration (2026-12-24 PST)

## 1. Full Follow-Up of Survivor H45.11 (T08 x T45): Mechanism of Universal 3-Domain Proline Dipeptide N->C Asymmetry
Prior finding (E167): Across 7 proteomes spanning Bacteria, Archaea, and Eukaryota, bulk interiors (res[50:-50]) are reversible in smoothed hydropathy/charge/volume yet show 10 universal beyond-3-1-DNA asymmetric dipeptides (7 of top 8 containing Proline: PE>EP 1.61x, PW>WP 1.72x, PG>GP 1.38x, IP>PI 1.36x, TP>PT 1.30x, HP>PH 1.36x, CP>PC 1.49x).
Primary literature verified before testing: Carugo (2013, CSBJ 8:e201308001) independently found the exact top-5 non-Met pairs in 1,758 PDB structures and could not explain them via Stride/Naccess/B-factors/MD/random mutations. Lassak et al. (2026, NAR 54:gkaf1420) review proline ribosomal stalling and EF-P/eIF5A rescue.

### Discriminative Predictions (tested on all 7 proteomes, bulk interiors res[50:-50], len>=150):
- **P-1a (Exact codon-pair & GC-quartile control against M3 DNA/Simpson artifact):** PE>EP, PG>GP, and IP>PI hold with the same sign in >=3/4 Proline codons (CCT/CCC/CCA/CCG) and in all 4 gene-GC quartiles across all 7 species.
- **P-2a (Polyproline exclusion):** Excluding all PP-adjacent sites (XPP, PPX, PPP) tests whether EF-P/eIF5A polyproline stalling drives H45.11 (effect drops >=50%) vs isolated single-Proline sites (effect retains >80%).
- **P-3a (M1 Ribosomal translation selection via CAI stratification):** Comparing top-15% high-CAI (ribosomal-reference or Nc-biased) vs bottom-50% low-CAI genes: if ribosomal stalling drives H45.11, high-CAI genes will show systematically stronger |log2(PX/XP)| (|z_diff| >= 3, consistent sign across species). Positive control: PP frequency itself should be depleted in high-CAI genes.
- **P-4a (M2 3D structural stereochemistry via strictly-flanking disorder stratification):** Scoring local disorder (TOP-IDP & charge-hydropathy, excluding Proline and excluding the dipeptide itself) on flanks res[i-15:i] + res[i+2:i+17]: if 3D globular structure drives H45.11, |log2(PX/XP)| will be significantly stronger in structured/globular flanks (bottom 30% disorder) than in disordered/coil flanks (top 30% disorder), especially in H. sapiens and S. cerevisiae. If translation drives it, asymmetry will persist at comparable magnitude in disordered flanks.
- **P-5a (alpha-Helix N-cap & hydropathy-boundary polarity):** Stratifying by flanking Chou-Fasman alpha-helix gradient dP_alpha = P_alpha(downstream i+2..i+12) - P_alpha(upstream i-10..i): if PE>EP is driven by alpha-helix N-capping (Pro at N1, Glu at N2), PE/EP will spike at N-terminal helix boundaries (top 25% dP_alpha) and collapse/invert at C-terminal helix boundaries (bottom 25% dP_alpha).

## 2. LS-2 (H45.12 — T45 x T08 x Music x Prose): Scale Spectrum of Time-Irreversibility
- **P-LS2a (Proteins lag-l spectrum, l=1..10):** Dipeptide KL_EP(l) decays >90% by l=5 across all 7 proteomes; test whether l=3 or l=4 shows an alpha-helix (i, i+3/i+4) resurgence relative to l=2 and l=5.
- **P-LS2b (Bach 370 chorales & Josquin/Dufay JRP polyphony):** Pitch-interval sequences show strong lag-1 irreversibility (|z|>5) AND test whether coarse-grained pitch S_inc(w) persists at phrase scales w=4, 8, 16 notes.
- **P-LS2c (Gutenberg 10 novels):** Word-length sequences show strong lag-1 irreversibility (|z|>10) that decays toward zero at discourse scales w=16, 32.

## 3. LS-3 (H28.x — T28 x T10 x T38 x T39 x T35 x T13): Signed Log-Gap-Ratio & 3-Gap Ordinal Motif Irreversibility
- **P-LS3a (Riemann zeros & Primes):** Riemann zeros are time-reversible in signed u_n = ln(s_{n+1}/s_n) and 3-gap ordinal motifs (|z|<2); test whether 5.2M prime gaps break time-reversal symmetry in 3-gap ordinal motifs (P(s1<s2<s3) vs P(s1>s2>s3)) at |z|>=3.
- **P-LS3b (Physical & text point processes):** ComCat M>=4.5 shows strong positive u_n and 3-gap Omori asymmetry (|z|>5), while CNEOS fireballs, Tropical Cyclones, and Gutenberg 'the' gaps are reversible (|z|<2).
