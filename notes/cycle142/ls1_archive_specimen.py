#!/usr/bin/env python3
"""E180 LS-1 (H47.1): the archive itself as a specimen.
Extract every reported z-score / sigma value and p-value from journal.md (entries only),
test (a) caliper bunching just above |z|=1.96 and 3.0 and p just below 0.05,
(b) drift of reported |z| magnitude with entry number, (c) excess of exact-threshold claims.
Assumptions: regexes catch the dominant reporting formats ('z = x', 'x sigma'); duplicates across
summary/index sections are reduced by only reading text after the first entry header."""
import re, math, collections, json, sys
import numpy as np
from scipy import stats
txt=open('/workspace/axiom-zero/journal.md',encoding='utf-8').read()
# split into entries
hdr=re.compile(r'^(?:##|###) (E\d{3})\b',re.M)
pos=[(m.start(),m.group(1)) for m in hdr.finditer(txt)]
# keep first occurrence of each entry id that has substantial text
ent={}
for i,(s,eid) in enumerate(pos):
    e=pos[i+1][0] if i+1<len(pos) else len(txt)
    body=txt[s:e]
    if len(body)>ent.get(eid,('',0))[1] if False else True:
        ent.setdefault(eid,'')
        ent[eid]+=body
num=r'([+\-\u2212]?\d+(?:\.\d+)?)'
zpat=[re.compile(r'\bz(?:_\w+)?\s*[=≈]\s*`?'+num), re.compile(num+r'\s*σ')]
ppat=re.compile(r'\b[pP]\s*[=]\s*`?(0\.\d+|\d(?:\.\d+)?e-?\d+)')
rows=[]
for eid,body in ent.items():
    n=int(eid[1:])
    for pat in zpat:
        for m in pat.finditer(body):
            v=m.group(1).replace('\u2212','-')
            try: x=abs(float(v))
            except: continue
            rows.append((n,'z',x,m.group(0)))
    for m in ppat.finditer(body):
        try: rows.append((n,'p',float(m.group(1)),m.group(0)))
        except: pass
Z=np.array([r[2] for r in rows if r[1]=='z']); ZN=np.array([r[0] for r in rows if r[1]=='z'])
P=np.array([r[2] for r in rows if r[1]=='p'])
print('entries parsed',len(ent),'z values',len(Z),'p values',len(P))
def caliper(arr,c,w):
    lo=((arr>=c-w)&(arr<c)).sum(); hi=((arr>=c)&(arr<c+w)).sum()
    bt=stats.binomtest(int(hi),int(lo+hi),0.5,alternative='greater') if lo+hi>0 else None
    return int(lo),int(hi),(bt.pvalue if bt else float('nan'))
Zs=Z[(Z>0)&(Z<1000)]
for c in (1.96,2.0,3.0,5.0):
    for w in (0.1,0.2,0.4):
        lo,hi,p=caliper(Zs,c,w); print(f'z caliper c={c} w={w}: below={lo} above={hi} P(hi excess)={p:.3g}')
for c,w in ((0.05,0.01),(0.05,0.005),(0.01,0.002)):
    lo=((P>=c)&(P<c+w)).sum(); hi=((P<c)&(P>=c-w)).sum()
    bt=stats.binomtest(int(hi),int(lo+hi),0.5,alternative='greater') if lo+hi else None
    print(f'p caliper c={c} w={w}: just-significant={hi} just-not={lo} P={bt.pvalue if bt else float("nan"):.3g}')
# smooth-density null: fit kernel density on |z| in [1,4] excluding nothing; compare expected ratio
sub=Zs[(Zs>1)&(Zs<4)]
kde=stats.gaussian_kde(np.log(sub),bw_method=0.3)
def mass(a,b):
    xs=np.linspace(np.log(a),np.log(b),200); return np.trapezoid(kde(xs),xs)*len(sub)
for c,w in ((1.96,0.2),(3.0,0.3)):
    print(f'KDE-smoothed expectation c={c}: below {mass(c-w,c):.1f} above {mass(c,c+w):.1f}')
# magnitude drift over entries
med=collections.defaultdict(list)
for n,x in zip(ZN,Z):
    if 0<x<1e4: med[n].append(x)
ns=sorted(med); mm=[np.median(med[n]) for n in ns]
rho=stats.spearmanr(ns,mm)
print('entries with z:',len(ns),'Spearman(entry, median|z|)=',round(rho.statistic,3),'p=',f'{rho.pvalue:.2g}')
for a,b in ((1,60),(61,120),(121,160),(161,174),(175,179)):
    v=np.concatenate([med[n] for n in ns if a<=n<=b]) if any(a<=n<=b for n in ns) else np.array([])
    if len(v): print(f'E{a:03d}-E{b:03d}: n={len(v)} median|z|={np.median(v):.2f} frac>5={np.mean(v>5):.2f} frac in[2,3)={np.mean((v>=2)&(v<3)):.2f}')
# share of p values reported below 0.05
print('p<0.05 share',np.mean(P<0.05).round(3),'n',len(P))
json.dump({'z':Zs.tolist(),'zn':ZN.tolist()},open('/workspace/axiom-zero/notes/cycle142/ls1_values.json','w'))

# ---- refinement: only values written with >=2 decimals and not x.00 (removes stated thresholds like '3σ', '5.0σ')
import re as _re
rows2=[]
for eid,body in ent.items():
    n=int(eid[1:])
    for pat in zpat:
        for m in pat.finditer(body):
            v=m.group(1).replace('\u2212','-')
            if not _re.search(r'\.\d\d',v): continue
            x=abs(float(v))
            if abs(x-round(x))<1e-9: continue
            if abs(x-1.96)<1e-9: continue
            rows2.append((n,x,body[max(0,m.start()-60):m.end()+10].replace('\n',' ')))
Z2=np.array([r[1] for r in rows2]); N2=np.array([r[0] for r in rows2])
print('\nREFINED: z values (2-decimal, non-round)',len(Z2))
for era,(a,b) in {'all':(1,999),'E001-E160':(1,160),'E161-E179':(161,179)}.items():
    s=Z2[(N2>=a)&(N2<=b)]
    for c in (1.96,3.0,5.0):
        for w in (0.1,0.2,0.4):
            lo,hi,p=caliper(s,c,w); print(f'  {era} c={c} w={w}: below={lo} above={hi} P={p:.3g}')
# placebo thresholds: calipers at non-threshold cut points, to see if 'above>below' is generic
import itertools
res=[]
for c in np.arange(1.5,6.01,0.1):
    if any(abs(c-t)<0.15 for t in (1.96,2.0,3.0,5.0)): continue
    lo,hi,p=caliper(Z2,c,0.1); res.append((round(c,2),lo,hi))
ratios=[(hi+0.5)/(lo+0.5) for c,lo,hi in res]
print('placebo cut points n=',len(res),'median above/below ratio',np.median(ratios).round(2),'90th pct',np.percentile(ratios,90).round(2))
for c in (1.96,3.0,5.0):
    lo,hi,p=caliper(Z2,c,0.1); r=(hi+0.5)/(lo+0.5); print(f'  real c={c} ratio {r:.2f} rank among placebo: {np.mean(np.array(ratios)>=r):.3f}')
# print contexts just above 3.0 and 5.0 to inspect
for c in (3.0,5.0):
    print('--- contexts in [%.1f,%.1f)'%(c,c+0.1))
    for n,x,ctx in rows2:
        if c<=x<c+0.1: print('  E%03d %.2f | %s'%(n,x,ctx[-90:]))

# ---- dedup (entry, value) pairs: the same number is often repeated in summary/self-evaluation
seen=set(); Zd=[]; Nd=[]
for n,x,ctx in rows2:
    if (n,round(x,2)) in seen: continue
    seen.add((n,round(x,2))); Zd.append(x); Nd.append(n)
Zd=np.array(Zd); Nd=np.array(Nd)
print('\nDEDUP unique (entry,value) z values:',len(Zd))
for c in (1.96,3.0,5.0):
    lo,hi,p=caliper(Zd,c,0.2); print(f'  dedup c={c} w=0.2: below={lo} above={hi} P={p:.3g}')
for a,b in ((1,160),(161,179)):
    s=Zd[(Nd>=a)&(Nd<=b)]; print(f'  dedup E{a:03d}-E{b:03d}: n={len(s)} median={np.median(s):.2f} frac>5={np.mean(s>5):.2f}')
