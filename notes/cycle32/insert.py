
import re
p='/workspace/axiom-zero/journal.md'; s=open(p).read()
row='| E070 | 2026-11-14 | Cycle 32: T03 — CCHP 11-SN subset ordinary once host distance is matched (P 0.27–0.37); near-vs-far M_B not significant; E049 ivw figure was a weighting artefact; DESI DR2 BAO+BBN 68.51 ± 0.58 | T03 |'
i=s.index('| E069 |'); j=s.index('\n',i); s=s[:j+1]+row+'\n'+s[j+1:]
a=s.index('| T03 |'); b=s.index('\n',a)
newrow="| T03 | Is the Hubble tension real physics or a systematic? (sub-question: how much of the SH0ES–CCHP ladder gap is calibrator selection?) | active | 2026-11-14 (E049, E070) | Resume note (E070, notes/cycle32/): proximity-matched nulls put CCHP's 11-SN subset (71.57) at P 0.27–0.37 (unmatched E049: 0.17) — the 'subset' term is mostly that CCHP hosts are SH0ES's nearest, and near-vs-far M_B difference is itself not significant (p 0.47; WLS slope 0.017 ± 0.018 with RAW+0.10 mag errors). Correction: E049's ivw 73.37 used DIAG errors dominated by VPEC; corrected ivw 72.96. DESI DR2 BAO+BBN 68.51 ± 0.58 (E3, slides; paper text not read): 1.4σ from Planck, 4.4σ SH0ES+JWST, 0.1σ CCHP JWST-only (naive). Earlier E049 note: simplified ladder 72.70 vs published 73.04/73.17; budget 73.17→68.81 anchor −0.6, subset −1.1/−1.3, residual ≈−2.4; Freedman App. B slope 0.082 ± 0.023 unresolved. Next, unordered: H3.4 TRGB vs Cepheid distances on same SNe (slope source); H3.1 CSP vs Pantheon+ photometry; DESI H0 from paper text; covariance-aware fit. Scripts: cycle11/*.py, cycle32/prox_null.py, near_far.py, ivw_raw.py, tensions_desi.py |"
s=s[:a]+newrow+s[b:]
k=s.index('**Cycle 31 status')
s=s[:k]+"**Cycle 32 status (2026-11-14 ~11:52 AM–12:15 PM PST, E070):** switched to T03 (proximity-matched null, weighting correction to E049, DESI DR2 value). T13 paused at its E069 next step (H13.9/H13.10), unchanged. Other threads not touched; next steps unchanged. No obligation to continue T03.\n\n"+s[k:]
s=s.rstrip('\n')+'\n'+open('/workspace/axiom-zero/notes/cycle32/entry.md').read()
open(p,'w').write(s)
