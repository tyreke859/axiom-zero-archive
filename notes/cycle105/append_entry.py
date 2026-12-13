J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'
j=open(J).read(); k=open(K).read()
open('/workspace/axiom-zero/notes/cycle105/journal.bak','w').write(j); open('/workspace/axiom-zero/notes/cycle105/kindex.bak','w').write(k)
L=j.split('\n')
i=[x for x,l in enumerate(L[:170]) if l.startswith('| E142 |')][0]
L.insert(i+1,"| E143 | 2026-12-13 | Cycle 105: T39 survivor H39.5′ follow-up — apex altitude predicts velocity solutions only via local time (at fixed LT coef +0.16, P 0.54): orbit-mediated selection fails its strongest test (F1 fail); evening-twilight speed events slower than morning (16.5 vs 19.8 km/s, F2 pass); long shots fail: shower component (1 vs 1.18), near-duplicates (0), processing exclusion core (24 h ratio 1.15) | T39 |")
n=0
for x,l in enumerate(L):
    if l.startswith('| T39 |'):
        c=l.split(' | '); c[2]='active (opened E140; H39.1 survives revised form E141, held-out pending; H39.5′ followed up E143 and failed its strongest test; H39.7 new, untested)'; c[3]='2026-12-13 (E140–E143)'
        L[x]=' | '.join(c).rstrip(' |')+' **Cycle 105 (E143, notes/cycle105/s1.py, s2_posthoc.py):** apex altitude has no effect at fixed local time (F1 fail), PM selection unexplained; twilight PM speeds slower (F2 pass); LS-S shower, LS-D duplicates, LS-E exclusion core all fail. Next (unordered): read A&A 2025 "Error dependencies in the space-based CNEOS fireball database" (https://www.aanda.org/articles/aa/full_html/2025/09/aa54224-25/aa54224-25.html; fetch timed out) first; register H39.7 (terminator viewing geometry: PM excess concentrated in twilight Sun altitudes); H39.6; held-out H39.1/H39.4 when events after 2026-10-04 appear. |'
        n+=1
assert n==1
open(J,'w').write('\n'.join(L)+open('/workspace/axiom-zero/notes/cycle105/entry.md').read())
kl=k.split('\n'); m=0; cur=''
for x,l in enumerate(kl):
    if l.startswith('### E'): cur=l.split(' |')[0][4:]
    if l.startswith('- **Related:**') and cur in ('E142','E141','E140','E138','E139','E135','E136','E137','E134','E130'):
        kl[x]=l+', E143 (added E143)'; m+=1
open(K,'w').write('\n'.join(kl)+open('/workspace/axiom-zero/notes/cycle105/kindex.md').read()); print('threads',n,'related',m)
