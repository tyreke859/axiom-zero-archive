import re
J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'; D='/workspace/axiom-zero/notes/cycle108/'
j=open(J).read(); k=open(K).read()
open(D+'journal.bak','w').write(j); open(D+'kindex.bak','w').write(k)
assert '### E146' not in j
L=j.split('\n')
i=[x for x,l in enumerate(L[:200]) if l.startswith('| E145 |')][0]
L.insert(i+1,"| E146 | 2026-12-14 | Cycle 108: T41 diagnostic validated in simulation (within vs compositional separated in 100% of worlds, stated limits) and applied: CNEOS PM excess of velocity solutions is within-stratum along era×longitude×energy×latitude (r 1.14, bootstrap 95% 0.62–2.12), unlike ComCat; peak altitude predicts speed availability (−0.045/km) but mediates only 10% of the PM excess (LS3 fails); mammal BMR exponent does not fall at finer taxonomic strata (within-order 0.699, family 0.711, genus 0.70; LS4 fails) | T41, T39, T06 |")
def app(tid,status,date,text):
    n=0
    for x,l in enumerate(L):
        if l.startswith('| '+tid+' |'):
            c=l.split(' | ')
            if status: c[2]=status
            if date: c[3]=date
            L[x]=' | '.join(c).rstrip().rstrip('|').rstrip()+' '+text+' |'; n+=1
    assert n==1,tid
app('T41','active (opened E145; diagnostic validated in simulation E146 with stated limits; CNEOS within-stratum, T06 no composition)','2026-12-14 (E145–E146)',"**Cycle 108 (E146, notes/cycle108/s1_sim.py (zstat/zinj: analytic within-strata permutation z + marginal-difference injection; nested-strata worlds W/C1/C2), s2_cneos.py, s3_kleiber_boot.py (stratified/marginal ratio bootstrap)):** F1 passes: finest-scheme r W 1.00 (IQR 0.90–1.12), C1/C2 0.01; small-N (888) W 0.99, C 0.01. r is conditional on the marginal difference — get its uncertainty by event bootstrap, not from injected z. Blind spot: composition along unmeasured variables. CNEOS r 1.06/1.07/1.18/1.14 (era → ×sector → ×E tertile → ×|lat|), bootstrap 0.62–2.12. Mammal BMR (T06) slope 0.709 pooled / 0.699 order / 0.711 family / 0.70 genus: no composition. Next (unordered): H41.1 clustered-world simulation (aftershock-like clusters with per-cluster time-of-day phase) to see whether declustering + r separate residual clustering from within-stratum effects; then E095 lunar earthquakes (cycle57 code) and E080 births (expected null).")
app('T39',None,'2026-12-14 (E140–E146)',"**Cycle 108 (E146, notes/cycle108/s2_cneos.py, s4_alt_posthoc.py, fireball_velcomp.json):** API unchanged (1,074; newest 2026-10-04). PM excess within-stratum along era×sector×E tertile×|lat| (r 1.14, power 0.82). LS3 fails: altitude coef −0.045 ± 0.009/km (speed share 0.80 <25 km → 0.45 ≥40 km; PM median 33.3 vs AM 36.3 km) but PM coef shrinks only 10% (0.81 → 0.73). Post hoc H39.9 (weak): PM coef heaped-altitude +1.04 ± 0.32 vs non-heaped +0.35 ± 0.33 (2012.56+). Open: is altitude computed from the same solution as speed (common cause in processing)? Needs CNEOS field documentation. Next unchanged otherwise (H39.7 terminator, held-out H39.1/H39.4 when new events appear).")
app('T06',None,None,"**E146 note (cross-domain long shot via T41, notes/cycle108/s3_kleiber_boot.py):** OLS fixed-effects slope at order/family/genus levels 0.699 ± 0.009 / 0.711 ± 0.013 / 0.70 ± 0.03 (genus bootstrap 0.59–0.81) vs pooled 0.709: no compositional fall (registered LS4 'genus ≤0.675' fails, weakly). OLS within-order 0.699 differs from the PGLS order-specific-λ 0.725 (model difference, not contradiction).")
L.append(open(D+'entry.md').read().rstrip('\n'))
open(J,'w').write('\n'.join(L)+'\n')
# related links
K2=k.split('\n'); cur=None
targets={'E033','E034','E035','E038','E041','E042','E130','E141','E142','E143','E144','E145'}
for x,l in enumerate(K2):
    m=re.match(r'### (E\d+) ',l)
    if m: cur=m.group(1)
    elif cur in targets and l.startswith('- **Related:**'):
        K2[x]=l.rstrip()+', E146 (added E146)'; targets.discard(cur)
print('related not found:',targets)
rec='''
### E146 | 2026-12-14 | T41, T39, T06, T40
- **Subject:** validation of the T41 strata-fineness diagnostic (observed within-stratum z ÷ z under injected marginal effect) in simulated nested-strata catalogs; application to the CNEOS PM excess of velocity solutions; long shots: peak altitude as mediator of the PM excess (H39.8), compositional fall of the mammal BMR exponent at finer taxonomic strata
- **Key findings (final):** F1 sim (N 20,000; 5/50/500 strata; 100 worlds each): finest r W 1.00 (IQR 0.90–1.12), C1 0.01, C2 0.01 (C1 coarse 0.77, medium 0.38; C2 medium 0.92); small-N (888/60 strata) W 0.99, C 0.01. CNEOS (888 located; PM 0.458/AM 0.357, z 3.05): r era 1.06, ×sector 1.07, ×E tertile 1.18, ×|lat| 1.14 (power 0.82); stratified/marginal ratio 1.02, bootstrap 95% 0.62–2.12. LS3 (578, 2005+ with alt): alt coef −0.0447 ± 0.0092/km (P≈3e-7), speed share <25/25–32/32–40/≥40 km 0.804/0.724/0.612/0.447; PM coef 0.809 → 0.727 (10% shrink); heaped-alt PM +1.04 ± 0.32 vs non-heaped +0.35 ± 0.33 (post hoc). LS4 (638 spp., 24 orders/103 families/377 genera): pooled 0.7087, within-order 0.6988 ± 0.0094, family 0.7109 ± 0.0128, genus 0.7015 ± 0.0312 (bootstrap 0.587–0.805); dilution check 0.721 (range 0.3–0.6) vs 0.696 (≥0.6). Verdicts: F1 pass, F2 pass (point estimate), LS3 fail, LS4 fail (weak).
- **Structures:** SELECT NULL (pooled vs within-stratum / Simpson structure across domains; injection-calibrated ratio; provenance co-occurrence of catalog fields)
- **Methods / data on box:** notes/cycle108: prereg.md, s1_sim.py (zstat = analytic within-strata permutation z; zinj = marginal-difference injection; nested worlds — reusable for any binary label × binary covariate × strata), s2_cneos.py (F2, LS3, small-N sim), s3_kleiber_boot.py (taxonomic fixed-effects slopes, genus bootstrap, CNEOS ratio bootstrap), s4_alt_posthoc.py, fireball_velcomp.json (2026-12-14 fetch), *.out, entry.md; reuses notes/session_kleiber/bas_mammals_used.csv + gbif_orders.csv
- **Open / unexplained:** clustered-world validation (H41.1); unmeasured-strata blind spot; altitude–speed common cause in CNEOS processing; H39.9 heaped-altitude PM concentration; genus-level exponent precision.
- **Related:** E145,E144,E143,E142,E141,E130,E033,E034,E035,E038,E041,E042,E095,E080
'''
open(K,'w').write('\n'.join(K2).rstrip('\n')+'\n'+rec)
print('ok')
