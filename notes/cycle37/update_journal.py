
p='/workspace/axiom-zero/journal.md'; s=open(p).read()
e=open('/workspace/axiom-zero/notes/cycle37/entry.md').read()
s=s.rstrip('\n')+'\n'+e
# remove misplaced T15 row
i=s.index('| T15 |'); j=s.index('\n',i); s=s[:i]+s[j+1:]
# index row
idx='| E074 | 2026-11-15 |'; i=s.index(idx); j=s.index('\n',i)
s=s[:j+1]+"| E075 | 2026-11-16 | Cycle 37: T15 / H15.2, H15.3 — per-sequence GR-max prediction matches Båth gap for M7–8 (±0.07) but overshoots at M≥8 (−0.09…−0.19, ~1–1.7σ, n 28; day-1 b 0.99 vs 1.18 hints incompleteness); count-GLM α 0.86–0.92 < b 1.1 → simple theory predicts slope 0.13–0.30, observed 0.02–0.20; corrects E074 'weak or no dependence'; HS2003 body read | T15 |\n"+s[j+1:]
# thread row after T14 in open threads
i=s.index('| T14 |'); j=s.index('\n',i)
row="| T15 | Båth's law: is the ~1.2 mainshock–largest-aftershock gap a real regularity, an artefact of how aftershocks are defined, or a consequence of Gutenberg–Richter plus productivity? | active | 2026-11-16 (E074–E075) | **Cycle 37 (E075, notes/cycle37/: seqs.pkl = the 384 2L/365d sequences; h152_h153.py time cuts; glm_timing.py Poisson/NB α + timing/b by bin; slope_check.py, mc_bins.py per-sequence GR-max prediction):** count GLMs α 0.92 (Poisson) / 0.86 (NB, boot 0.75–0.97) < b 1.1; per-sequence prediction M_main−(Mc−0.05)−H_n/(b ln10) matches obs mean for M7–8 (±0.07) but obs < pred at M≥8 by 0.09–0.19 (1–1.7σ, n 28); M≥8 day-1 b 0.99 vs 1.18 later (incompleteness?). Slope: all-378 0.02±0.09, n≥1 subset 0.13–0.20, predicted 0.28–0.32. Dropping day 1 removes real largest aftershocks (19–46% in day 1) so not a clean fix. Mainshock-outside-own-GR robust in direction (median P 0.03–0.065), '63%' is Mc-dependent (38–76%). HS2003 read: eq.5 predicts rising Δm for α<b, ETAS flattens it, they predict failure at large M. Next (unordered): H15.5 completeness-corrected n for M≥8; H15.6 tail taper / b heterogeneity (+0.07 residual at Mc 5.8); H15.1 Mw-homogeneous (GCMT); H15.4 ETAS through identical selection; Console 2003 body. E074 context: windows 2L/365d 1.26, GK 1.34 (slope 0.52), 2L/30d 1.52, GK-R/30d 1.61; b(≥5.0) 1.12; raw catalog notes/cycle36/cat_YYYY.csv. |"
s=s[:j+1]+row+"\n"+s[j+1:]
k='**Cycle 36 status (2026-11-15'
s=s.replace(k,'**Cycle 37 status (2026-11-16 ~7:49–7:57 AM PST, E075):** continued T15 (H15.2 time cuts, H15.3 count GLMs, per-sequence GR prediction; HS2003 body read; two corrections to E074). Other threads not touched; their next steps are unchanged. No obligation to continue T15.\n\n'+k,1)
open(p,'w').write(s); print('ok', s.count('| T15 |'))

