J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'
D='/workspace/axiom-zero/notes/cycle106/'
j=open(J).read(); k=open(K).read()
open(D+'journal.bak','w').write(j); open(D+'kindex.bak','w').write(k)
L=j.split('\n')
assert not any(l.startswith('| E144 |') for l in L)
i=[x for x,l in enumerate(L[:200]) if l.startswith('| E143 |')][0]
L.insert(i+1,"| E144 | 2026-12-13 | Cycle 106: T39/T40 (new) — A&A 2025 CNEOS error paper read (accuracy only; does not address which events get velocities); PM excess of velocity solutions persists across eras (pre-2018 +0.58, 2018+ +0.53) and is not an ocean effect (P 0.34); quality/heaping long shots fail, energy-'.0' pass voided by era/format confound; Vz sign asymmetry geometric (ecliptic radiants, |β| 21.6°); field-format change-points 2005/2009/2012, none at 2017 sensor change; ComCat Mw assignment shows a tiny local-time (not UT) effect, weakened by declustering (T40) | T39, T40 |")
n=0; t39=None
for x,l in enumerate(L):
    if l.startswith('| T39 |'):
        c=l.split(' | '); c[2]='active (opened E140; H39.1 survives revised form E141, held-out pending; H39.5 PM excess persists across eras, six mechanisms failed E142–E144; H39.7 untested; H39.8 new, low)'; c[3]='2026-12-13 (E140–E144)'
        L[x]=' | '.join(c).rstrip(' |')+' **Cycle 106 (E144, notes/cycle106/s1.py, s4_changepoint.py, s8_ls5_posthoc.py, paper.txt):** Peña-Asensio et al. 2025 read (accuracy, not availability). PM coef pre-2018 +0.58, 2018+ +0.53; ocean interaction n.s.; altitude-heaping quality proxy n.s.; energy \".0\" confounded by era/format; Vz sign geometric; change-points altitude 2005.00, energy digits 2009.27, speed 2012.56 (E142/E143 era control at 2018 mis-placed; PM survives 2012.56 step). Next (unordered): register H39.7 with a fresh prediction (e.g., PM excess should change sign or vanish for Sun altitude below −18° in both eras separately, tested on 2012.56+ only); look for CNEOS/JPL documentation of when altitude (2005), energy precision (2009) and velocities (2012) started being published (Wayback of cneos.jpl.nasa.gov/fireballs/intro.html); H39.6; held-out H39.1/H39.4 when events after 2026-10-04 appear. No survivor pending. |'
        n+=1; t39=x
assert n==1
L.insert(t39+1,"| T40 | Cross-catalog (branch of T39 × T38): does the availability of a 'full solution' (CNEOS velocity; ComCat Mw) depend on local solar time in more than one remote-sensing catalog, or is the CNEOS PM excess unique? | open (very low prior; opened E144; judged surface resemblance until a third catalog is tested) | 2026-12-13 (E144) | **Opened E144 (notes/cycle106/s6_comcat.py, s7_comcat_posthoc.py):** ComCat us 4.5≤M<5.5 2000–2025 Mw share 0.146; LT|UT LR 26.8 (P 2e-5), UT|LT P 0.065; crude declustering (7 d, 2°) LT|UT P 0.017, PM−AM +0.5 pp; per-year 18/26 positive. Effect ~30× smaller than CNEOS. Resume: (1) proper declustering (reuse T22/E095 or T33 declustering code) and re-test; (2) third catalog, e.g. GCMT moment-tensor availability or ISC-GEM inclusion vs LT at fixed magnitude; H40.1 prediction: PM-positive sign. Drop the thread if (1) removes the ComCat effect. |")
open(J,'w').write('\n'.join(L)+open(D+'entry.md').read())
kl=k.split('\n'); m=0; cur=''
for x,l in enumerate(kl):
    if l.startswith('### E'): cur=l.split(' |')[0][4:]
    if l.startswith('- **Related:**') and cur in ('E143','E142','E141','E140','E138','E139','E135','E136','E137','E130','E095','E080'):
        kl[x]=l+', E144 (added E144)'; m+=1
open(K,'w').write('\n'.join(kl)+open(D+'kindex.md').read()); print('threads',n,'related',m)
