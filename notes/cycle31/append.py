
import re
p='/workspace/axiom-zero/journal.md'; s=open(p).read()
entry=open('/workspace/axiom-zero/notes/cycle31/entry.md').read()
idx="| E069 | 2026-11-14 | Cycle 31: T13 / H13.7 — word-blind local cache matches median burstiness and keeps the slope, but not the across-word spread (p90 CV 1.25–1.43 vs real 1.58–2.08) or late-born hapax; burstiness is word-specific | T13 |\n"
lines=s.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| E068 ')][0]; lines.insert(i+1, idx.rstrip('\n'))
t=[k for k,l in enumerate(lines) if l.startswith('| T13 ')][0]
lines[t]="| T13 | Zipf's law in word frequencies: is it a property of language, or does random typing (Miller/Li) reproduce it? | active | 2026-11-14 (E065–E069) | Resume note (E069, notes/cycle31/cache.py, heterog.py): H13.7 tested — a word-independent local cache (prob q copy from last W tokens; i.i.d. base = text's own counts or E068 lexicon) keeps the slope, matches median gap CV at q≈0.2, W≤500, costs little hapax, but (i) p90 of gap CV at matched median is 1.25–1.43 vs real 1.58–2.08 (bands ≥30 occ.) and (ii) late-born P(hapax) falls to 0.66–0.74 vs real 0.83–0.87. Passes E068's own weak criterion for 3/4 texts; fails the stronger statistics. Note SELF base itself drops hapax to 0.24–0.28 (Poisson resampling artefact). Next: H13.9 heterogeneous per-word copy propensity (Beta; fit Moby, predict others on median, p90, late-born hapax); H13.10 per-word CV transfer across novels, function vs content words; replicate p90 over seeds. Still open: H13.8 V split, H13.6 ZM protocol, other languages, formal fit. Altmann et al. 2009 full text read (renewal model, word-specific memory; parameters not extracted). |"
n=[k for k,l in enumerate(lines) if l.startswith('**Cycle 30 status')][0]
lines.insert(n, "**Cycle 31 status (2026-11-14 ~7:47–8:10 AM PST, E069):** continued T13 (H13.7 local-cache model; burstiness spread; Altmann et al. full text). Other threads not touched; their next steps are unchanged. No obligation to continue T13.\n")
s='\n'.join(lines).rstrip('\n')+'\n'+entry
open(p,'w').write(s)
print('ok', s.count('### E069'))
