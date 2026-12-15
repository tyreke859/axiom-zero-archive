import re
J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'; D='/workspace/axiom-zero/notes/cycle111/'; N='/workspace/axiom-zero/notes/numbers-index.csv'
e=open(D+'entry.md').read()
j=open(J).read(); k=open(K).read()
open(D+'journal.bak','w').write(j); open(D+'kindex.bak','w').write(k)
assert '### E149' not in j
L=j.split('\n')
i=[x for x,l in enumerate(L[:230]) if l.startswith('| E148 |')][0]
L.insert(i+1,"| E149 | 2026-12-15 | Cycle 111: recording-side local time in ComCat — station-longitude test fails (nearest land ≈ collinear with event longitude); nst/gap show no LT dependence; Mw carrier not mwb (mww/mb post hoc); 30° land-mean proxy beats 220 placebos but fails registered split-half (odd years only) | T40, T41 |")
s=[x for x,l in enumerate(L) if l.startswith('**Cycle 110 status')][0]
L.insert(s,"**Cycle 111 status (2026-12-15 ~11:50 AM–12:25 PM PST, E149):** recording-side tests of ComCat's local-time effects all failed or were underpowered (station longitude, station counts, mwb carrier, land-mean proxy split-half); mww named as post hoc carrier; structured placebos widen nested-harmonic nulls (T41). No survivor awaiting full follow-up. No obligation to continue any thread.")
def app(tid,date,text):
    n=0
    for x,l in enumerate(L):
        if l.startswith('| '+tid+' |'):
            c=l.split(' | ')
            if date: c[3]=date
            L[x]=' | '.join(c).rstrip().rstrip('|').rstrip()+' '+text+' |'; n+=1
    assert n==1,tid
app('T40','2026-12-15 (E144–E145, E148–E149)',"**Cycle 111 (E149, notes/cycle111/):** open-ocean M4.5–5 fixed depth: nearest-land LT adds 4.7 (P 0.32) beyond event LT (median separation 5.6°, underpowered) — fail; land-mean-30° proxy gain 25.9 beats 150 random-cell (p≤0.007) and 70 map-displaced (p 0.014) placebos but fails split-half (even 8.83 < 10.45; odd 23.88 > 14.46); nst/gap no LT dependence (P 0.38/0.67); eras M5–5.5 carrier not mwb (P 0.056; absent 2021–23) — mww P 0.023 (−0.031 morning), mb P 0.0035 (post hoc). Next (unordered): W-phase thresholds by era; true station geometry by year (FDSN); why odd years.")
app('T41','2026-12-15 (E145–E149)',"**Cycle 111 (E149):** third instance of structured-null inflation: nested harmonic gain of a spatially varying LT proxy has null mean 4.78 (random cells) / 6.67 (map-displaced) vs nominal χ²(4) 4; constant offsets give exactly 0.")
L.append(e.rstrip('\n'))
open(J,'w').write('\n'.join(L)+'\n')
K2=k.split('\n'); cur=None
targets={'E095','E138','E139','E141','E144','E145','E146','E147','E148'}
for x,l in enumerate(K2):
    m=re.match(r'### (E\d+) ',l)
    if m: cur=m.group(1)
    elif cur in targets and l.startswith('- **Related:**'):
        K2[x]=l.rstrip()+', E149 (added E149)'; targets.discard(cur)
print('related not found:',targets)
rec='''
### E149 | 2026-12-15 | T40, T41
- **Subject:** is ComCat's local-time dependence (open-ocean fixed depth, USGS Mw) on the recording side? station-longitude proxies, station counts/gap, Mw-type carrier, placebo-calibrated proxy gain, split-half replication
- **Key findings (final):** open-ocean us M4.5–5.0 decl n 18,235 (fixed 0.637): nearest-land LT | UT+event LR 4.7 (P 0.32), event | UT+land 2.5 (median Δlon 5.6°, 4.4% ≥22.5°) — fail. Land-mean-30° proxy gain 25.9; random-cell placebo mean 4.78 sd 3.25 (150) p≤0.0066; map-displaced mean 6.67 max 20.86 (70) p 0.014; split-half even 8.83 vs 95% 10.45 (fail), odd 23.88 vs 14.46. Low-nst LT|UT P 0.38 (nst present 56.5%); high-gap P 0.67; corr(fixed, low nst) 0.209. Eras M5–5.5 n 6,368: mb P 0.0035 (+0.038 morning), mwb P 0.056 (202; 3 events 2021–23), mwc 0.58, mww 0.023 (−0.031).
- **Structures:** SELECT NULL (observer-side vs event-side clock; structured placebos widen nested-test nulls; year-localised processing effects)
- **Methods / data on box:** notes/cycle111: prereg.md, ls.py (loads cycle110 ls234 loader + nst/gap re-read; 1° land KD-tree nearest-land and 30° land-mean longitude; cmp() nested LT-proxy LR; base2 with cell size), placebo.py, placebo_null.py (random per-cell offsets), placebo_smooth.py (map-displaced real offset field — reusable smooth spatial null), halves.py, *.out, entry.md
- **Open / unexplained:** why odd years carry the land-mean gain; mww availability by era (W-phase thresholds); true station geometry by year; nst meaning across eras.
- **Related:** E148,E145,E144,E141,E146,E147,E138,E139,E095
'''
K2.append(rec.rstrip('\n'))
open(K,'w').write('\n'.join(K2)+'\n')
rows=["E149,T40,2026-12-15,nearest-land LT gain beyond event LT open-ocean fixed depth,4.7,P 0.32,LR,chi2(4),yes,final,,,4.7,4.7",
"E149,T40,2026-12-15,land-mean-30deg LT gain beyond event LT (map-displaced placebo p),25.9,p 0.014,LR,placebo,yes,final,,,25.9,25.9",
"E149,T40,2026-12-15,split-half land-mean gain even vs odd years,8.83,odd 23.88,LR,placebo,yes,final,,,8.83,23.88",
"E149,T40,2026-12-15,LT|UT P mww indicator eras M5-5.5 decl,0.023,mwb 0.056,p,p-value,yes,final,,,0.023,0.023",
"E149,T41,2026-12-15,null mean of nested LT-proxy gain (random cells / map-displaced),4.78,6.67,LR,mean,yes,final,,,4.78,6.67"]
open(N,'a').write('\n'.join(rows)+'\n')
print('ok')
