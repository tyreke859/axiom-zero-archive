import json, math, random, collections, datetime as dt
import numpy as np
R=json.load(open('/workspace/axiom-zero/notes/cycle79/matches.json'))
for r in R: r['d']=dt.date.fromisoformat(r['d'])
# 1) per-season pooled
print('season GD Ydiff (all leagues; 2019-20 split pre/ghost)')
for s in sorted(set(r['s'] for r in R)):
    for e in ('pre','ghost','post',None):
        sub=[r for r in R if r['s']==s and r['era']==e]
        if len(sub)<50: continue
        gd=np.array([r['hg']-r['ag'] for r in sub]); y=np.array([r['ay']-r['hy'] for r in sub if r['hy'] is not None])
        print(s,e,len(sub),f'GD {gd.mean():+.3f}±{gd.std(ddof=1)/len(gd)**.5:.3f}', f'Y {y.mean():+.3f}' if len(y) else '')
# 2) cards per foul
print()
for e in ('pre','ghost','post'):
    sub=[r for r in R if r['era']==e and r['hf'] is not None and r['hy'] is not None]
    hy=sum(r['hy'] for r in sub); ay=sum(r['ay'] for r in sub); hf=sum(r['hf'] for r in sub); af=sum(r['af'] for r in sub)
    print(e,f'home Y/foul {hy/hf:.4f} away Y/foul {ay/af:.4f} ratio {(ay/af)/(hy/hf):.3f}  fouls H {hf/len(sub):.2f} A {af/len(sub):.2f}  Y H {hy/len(sub):.2f} A {ay/len(sub):.2f}')
# bootstrap ratio CI by match
rng=np.random.default_rng(1)
for e in ('pre','ghost','post'):
    sub=[r for r in R if r['era']==e and r['hf'] is not None and r['hy'] is not None]
    A=np.array([[r['hy'],r['ay'],r['hf'],r['af']] for r in sub])
    bs=[]
    for _ in range(2000):
        S=A[rng.integers(0,len(A),len(A))].sum(0); bs.append((S[1]/S[3])/(S[0]/S[2]))
    print(e,'Y/foul ratio 95%',np.percentile(bs,[2.5,97.5]).round(3))
# 3) regression Ydiff ~ era + Fdiff + SOTdiff + GD
import statsmodels.api as sm
sub=[r for r in R if r['era'] and r['hf'] is not None and r['hst'] is not None]
y=np.array([r['ay']-r['hy'] for r in sub])
X=np.column_stack([np.ones(len(sub)),[r['era']=='ghost' for r in sub],[r['era']=='post' for r in sub],[r['af']-r['hf'] for r in sub],[r['hst']-r['ast'] for r in sub],[r['hg']-r['ag'] for r in sub]]).astype(float)
m=sm.OLS(y,X).fit(cov_type='HC1'); print(); print('Ydiff ~ ghost post Fdiff SOTdiff GD'); print(np.round(m.params,3), np.round(m.bse,3))
m0=sm.OLS(y,X[:,:3]).fit(cov_type='HC1'); print('no controls', np.round(m0.params,3), np.round(m0.bse,3))
# GD controlling SOTdiff? (mediator, just descriptive) and market
# 4) league-season heterogeneity: ghost-season GD minus mean of non-ghost seasons, z vs season-to-season sd
print()
print('league: ghost GD, other full seasons mean, sd across seasons, z')
zs=[]
for lg in sorted(set(r['lg'] for r in R)):
    vals={}
    for s in ['1516','1617','1718','1819','2122','2223','2324']:
        g=[r['hg']-r['ag'] for r in R if r['lg']==lg and r['s']==s]; vals[s]=np.mean(g)
    gh=np.mean([r['hg']-r['ag'] for r in R if r['lg']==lg and r['s']=='2021'])
    v=np.array(list(vals.values())); z=(gh-v.mean())/v.std(ddof=1); zs.append(z)
    print(lg, f'{gh:+.3f}', f'{v.mean():+.3f}', f'{v.std(ddof=1):.3f}', f'z {z:+.2f}', 'min other', f'{v.min():+.3f}')
print('mean z',np.mean(zs).round(2))
# 5) market adaptation: HW - market implied, by month of ghost period
print()
by=collections.defaultdict(list)
for r in R:
    if r['era']=='ghost' and r['ip']:
        by[(r['d'].year,r['d'].month)].append(((r['hg']>r['ag'])-r['ip'][0], r['ip'][0]))
for k in sorted(by):
    v=np.array(by[k]); print(k,len(v),f'HW-mkt {v[:,0].mean():+.3f}±{v[:,0].std()/len(v)**.5:.3f}', f'mkt {v[:,1].mean():.3f}')
