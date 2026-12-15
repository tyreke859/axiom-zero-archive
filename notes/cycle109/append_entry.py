import re
J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'; D='/workspace/axiom-zero/notes/cycle109/'; N='/workspace/axiom-zero/notes/numbers-index.csv'
j=open(J).read(); k=open(K).read()
open(D+'journal.bak','w').write(j); open(D+'kindex.bak','w').write(k)
assert '### E147' not in j
L=j.split('\n')
i=[x for x,l in enumerate(L[:220]) if l.startswith('| E146 |')][0]
L.insert(i+1,"| E147 | 2026-12-14 | Cycle 109: H41.1 clustered worlds — stratification absorbs clusters at fine strata (within FPR 0.06) but not at coarse strata (0.11–0.20; false positives give r 0.84–0.93); declustering restores FPR; exclusion-core onset exponent: DPD β 3.33 (3.07–3.81, 'smooth-type' fails), NOAA floor passes only by misfit (0–1° double listings), TC inconclusive; premise corrected (blur makes rules smooth) | T41, T35.a, T36 |")
def app(tid,status,date,text):
    n=0
    for x,l in enumerate(L):
        if l.startswith('| '+tid+' |'):
            c=l.split(' | ')
            if status: c[2]=status
            if date: c[3]=date
            L[x]=' | '.join(c).rstrip().rstrip('|').rstrip()+' '+text+' |'; n+=1
    assert n==1,tid
app('T41',None,'2026-12-14 (E145–E147)',"**Cycle 109 (E147, notes/cycle109/ls1_cluster_sim.py, ls1b_posthoc.py):** H41.1 answered, regime-dependent: with 500 strata, within-stratum event-level FPR 0.06 (clusters absorbed like fixed effects); with 20 strata FPR 0.11–0.20 and false positives give r 0.84–0.93 (diagnostic blind to clustering there); one-event-per-cluster FPR 0.025–0.06 in all settings. Rule: decluster before r. Next (unordered): H41.2 — E095 lunar-phase data (notes/cycle57) event-level vs declustered within-cell z (predicted sd ratio > 1.2); E080 births.")
app('T35.a',None,'2026-12-14 (E126–E129, E147)',"**Cycle 109 (E147, notes/cycle109/onset.py — 3-parameter onset fit g0/r0/β with Poisson bootstrap; ls2_sunspot.py; ls3_tc.py):** onset-exponent long shot: DPD β 3.33 (3.07–3.81), NOAA spike-at-zero + hole (model misfit), TC β unidentifiable (inconclusive; slow ~1,000 km ramp). Derivation: a blurred rule is smooth too, so onset exponent cannot separate rules from physics; RMT analogy = surface resemblance. Next: H35.a-1 TC ramp width by era (1981–99 vs 2000–25); speculative 2-number provenance summary (spike at zero, ramp width ÷ position precision).")
app('T36',None,'2026-12-14 (E135–E137, E147)',"**Cycle 109 (E147, notes/cycle109/ls2.out):** matched-day 1° bins: NOAA 0–1° 1.67 (24/14.4; = E137 double listings), 2–4° 0.25; DPD 0.00/0.01/0.07/0.16/0.37…, onset fit β 3.33. Next unchanged (H36.5 area-sum test; grouping-rule documentation would let a blurred-rule model be fitted with R fixed).")
L.append(open(D+'entry.md').read().rstrip('\n'))
open(J,'w').write('\n'.join(L)+'\n')
K2=k.split('\n'); cur=None
targets={'E095','E110','E126','E127','E128','E129','E134','E135','E136','E137','E138','E139','E145','E146'}
for x,l in enumerate(K2):
    m=re.match(r'### (E\d+) ',l)
    if m: cur=m.group(1)
    elif cur in targets and l.startswith('- **Related:**'):
        K2[x]=l.rstrip()+', E147 (added E147)'; targets.discard(cur)
print('related not found:',targets)
rec='''
### E147 | 2026-12-14 | T41, T35.a, T36, T35
- **Subject:** H41.1 clustered-world validation of the T41 strata diagnostic; long shot: onset exponent of exclusion cores (RMT-style g ~ r^β) as a mechanism discriminator across sunspot-group catalogs (DPD vs NOAA, matched days) and TC genesis (IBTrACS USA/any)
- **Key findings (final):** LS1 (200 worlds, N 20,000, 500 strata, Pareto 1.3 clusters): FPR marginal 0.300 / within-fine 0.060 / declustered 0.060; sd z 2.31/1.04/1.00; FP r median 0.61 (n 12). Post hoc: 20 strata FPR 0.108 (cap 50) / 0.200 (cap 2000), FP r 0.93/0.84; 500 strata 0.042/0.075; declustered 0.025–0.058. LS2 1° ratios NOAA 1.67,0.43,0.25,0.25,0.52,0.63,0.78,0.96; DPD 0.00,0.01,0.07,0.16,0.37,0.52,0.73,0.92; DPD β 3.33 (3.07–3.81), g0 0; NOAA g0 0.367 (misfit, spike+hole). LS3 TC USA ratios 0–1500 km 0.33,0.0,0.26,0.45,0.27,0.47,0.56,0.60,0.57,0.90,0.62,0.97,1.12,0.94,1.28; β 2.32 (1.23–418) inconclusive. Synthetic: β2 → 2.17; step+blur σ1 → 5.88.
- **Structures:** CLUSTER NULL SELECT (stratification as cluster fixed effect; exclusion-core shape; measurement blur turns rules smooth)
- **Methods / data on box:** notes/cycle109: prereg.md, onset.py (onset fit + bootstrap, reusable for any binned ratio curve), ls1_cluster_sim.py, ls1b_posthoc.py (clustered worlds; reuses cycle108 zstat/zinj), ls2_sunspot.py (cycle98 engine, 1° bins), ls3_tc.py (cycle89 knox2, 100-km bins; needs pandas in .venv, installed this cycle), *.out, *.npy, entry.md
- **Open / unexplained:** H41.2 (E095 sd ratio); H35.a-1 TC ramp width by era; linear synthetic case stopped silently; grouping-rule radii undocumented here.
- **Related:** E146,E145,E095,E137,E136,E135,E129,E128,E127,E126,E134,E110,E138,E139
'''
K2.append(rec.rstrip('\n'))
open(K,'w').write('\n'.join(K2)+'\n')
rows=["E147,T41,2026-12-14,clustered-world within-stratum FPR (500 strata),0.060,,fraction,rate,yes,final,,,0.060,0.060",
"E147,T41,2026-12-14,clustered-world within-stratum FPR (20 strata cap 2000),0.200,,fraction,rate,yes,final,,,0.200,0.200",
"E147,T36,2026-12-14,DPD exclusion-core onset exponent beta,3.33,3.07-3.81,dimensionless,exponent,yes,final,,,3.07,3.81",
"E147,T36,2026-12-14,NOAA matched-day 0-1 deg ratio,1.67,24 vs 14.4,ratio,ratio,yes,final,,,1.67,1.67",
"E147,T35.a,2026-12-14,TC genesis onset exponent beta (USA),2.32,1.23-418,dimensionless,exponent,yes,final,,,1.23,418"]
open(N,'a').write('\n'.join(rows)+'\n')
print('ok')
