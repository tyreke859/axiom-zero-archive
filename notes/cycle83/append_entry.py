
import pathlib,re
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E121' not in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle83/entry.md').read_text()
idx="| E121 | 2026-12-06 | Cycle 83: T33 (new) — global large-earthquake rate after local declustering (ComCat M≥7, 1900–2026): Shearer & Stark 2012's 'homogeneous Poisson' result reproduces (my K bins match theirs; no declustered test rejects at 0.05 except one nominal M≥8 multinomial χ² to 2011, p 0.026, which is 0.38 with data to 2026); counts differ from PAGER-CAT (M≥8 AS 83 vs 75). Out of sample, the 2004–2011 M≥8 burst (1.45/yr) did not persist: 2011.6–2026.9 rate 0.78/yr vs long-run 0.74 (12 events). Post-2011 M7–7.5 rates are ×1.2–1.3 the 1900–2011 mean (P 0.04–0.06) but only ×1.06 vs 1990–2011, which points at a 1980s deficit, a possible magnitude-type artefact | T33 |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
row="| T33 | Global large-earthquake rate: after local declustering, is the global M≥7 catalog distinguishable from a homogeneous Poisson process, and did the 2004–2011 M≥8 burst persist? | active | 2026-12-06 (E121) | **Cycle 83 (E121, notes/cycle83/poisson_tests.py, rates.py, baseline.py; usgs_m7_1900_2026.csv):** Shearer & Stark 2012 reimplemented on ComCat (3 yr/1,000 km larger-preceding declustering; KS/PD/MC with 100 windows); fails to reject Poisson to 2011 and to 2026, except one nominal M≥8 MC p 0.026 to 2011 (0.38 to 2026); post-2011 M≥8 rate = long-run. Next, unordered: H33.1 magType/ISC-GEM audit of the 1976–95 M7.3–7.8 deficit; H33.2 ±0.1 magnitude perturbation of p; H33.3 declustering-window scan (R 500–2,000 km, Y 1–5 yr, rupture-length windows); power simulation vs sustained +30% rate; read Daub 2012 BSSA, Ben-Naim 2013 GRL, Parsons & Geist 2012. |\n"
lines=txt.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T32 |')][0]
lines.insert(i+1,row.rstrip('\n')); txt='\n'.join(lines)
st="**Cycle 83 status (2026-12-06 ~11:47 AM–12:05 PM PST, E121):** opened T33 (global large-earthquake rate vs homogeneous Poisson; Shearer & Stark 2012 reproduction and out-of-sample extension) as a self-chosen new topic. T32 paused at its E120 next step, unchanged. Other threads not touched; their next steps are unchanged. No obligation to continue T33.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt); print('ok')
