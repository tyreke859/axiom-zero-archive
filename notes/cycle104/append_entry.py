import re
J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'
j=open(J).read(); k=open(K).read()
open('/workspace/axiom-zero/notes/cycle104/journal.bak','w').write(j); open('/workspace/axiom-zero/notes/cycle104/kindex.bak','w').write(k)
lines=j.split('\n'); n=0
for i,l in enumerate(lines):
    if l.startswith('| T39 |'):
        cells=l.split(' | ')
        cells[2]='active (opened E140; H39.1 survives revised form E141, held-out pending; H39.5′ = LS5 survivor needing full follow-up E142)'
        cells[3]='2026-12-13 (E140–E142)'
        lines[i]=' | '.join(cells).rstrip(' |')+' **Cycle 104 (E142, notes/cycle104/s1.py, s2_ls5.py):** no new CNEOS events (newest 2026-10-04). Speed availability: no UT/weekday fingerprint (LS1 fail), local time survives longitude (LS2 fail), no moonlight effect (LS3 fail), altitude heavily whole-km heaped (LS4 inconclusive; H39.6), PM > AM at matched Sun altitude with energy controlled (LS5 pass, P 0.0003). Next (unordered): H39.5′ full follow-up — speed of PM vs AM speed-bearing events at matched Sun altitude; apex cosine in the −30..0° evening band; look for CNEOS documentation of velocity derivation; H39.6 two-decimal altitudes by date; held-out H39.1/H39.4 when events after 2026-10-04 appear. Cross-investigation note: selection tied to an event property (T38 masking) vs office fingerprints (T36/T37) — machine catalog shows the former, not the latter. |'
        n+=1
assert n==1
j='\n'.join(lines)+open('/workspace/axiom-zero/notes/cycle104/entry.md').read()
open(J,'w').write(j)
kl=k.split('\n'); m=0
for i,l in enumerate(kl):
    if l.startswith('### E1'):
        cur=l.split(' |')[0][4:]
    if l.startswith('- **Related:**') and cur in ('E141','E140','E135','E136','E137','E138','E139','E134'):
        kl[i]=l+', E142 (added E142)'; m+=1
k='\n'.join(kl)+open('/workspace/axiom-zero/notes/cycle104/kindex.md').read()
open(K,'w').write(k); print('threads',n,'related updated',m)
