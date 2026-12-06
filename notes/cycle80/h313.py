
import json, math, random, datetime as dt, collections, statistics as st
M=json.load(open('/workspace/axiom-zero/notes/cycle79/matches.json'))
import csv, glob
# red cards: reread CSVs
red={}
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle79/data/*.csv')):
    lg,s=f.split('/')[-1][:-4].split('_')
    for r in csv.DictReader(open(f,encoding='latin-1')):
        try:
            d=r['Date']; d=dt.datetime.strptime(d,'%d/%m/%Y' if len(d.split('/')[-1])==4 else '%d/%m/%y').date()
            red[(lg,d.isoformat(),r['HomeTeam'],r['AwayTeam'])]=(float(r['HR']),float(r['AR']),int(r['FTHG']),int(r['FTAG']))
        except Exception: pass
for m in M: m['D']=dt.date.fromisoformat(m['d'])
GD=lambda m:m['hg']-m['ag']
YD=lambda m:None if m['hy'] is None else m['ay']-m['hy']
def mse(v):
    v=[x for x in v if x is not None]; n=len(v); mu=sum(v)/n; sd=st.stdev(v); return mu,sd/math.sqrt(n),n
# ---- H31.3: per-league ghost effect = ghost mean - mean(pre+post), with SE; DerSimonian-Laird
def dl(effs):
    y=[e for e,s in effs]; w=[1/s**2 for e,s in effs]
    fe=sum(wi*yi for wi,yi in zip(w,y))/sum(w)
    Q=sum(wi*(yi-fe)**2 for wi,yi in zip(w,y)); k=len(y)
    c=sum(w)-sum(wi**2 for wi in w)/sum(w); tau2=max(0,(Q-(k-1))/c)
    wr=[1/(s**2+tau2) for e,s in effs]; re=sum(wi*yi for wi,yi in zip(wr,y))/sum(wr); se=1/math.sqrt(sum(wr))
    from math import erf
    # chi2 p via Wilson-Hilferty
    z=((Q/(k-1))**(1/3)-(1-2/(9*(k-1))))/math.sqrt(2/(9*(k-1))); p=0.5*(1-erf(z/math.sqrt(2)))
    I2=max(0,(Q-(k-1))/Q) if Q>0 else 0
    return fe,re,se,tau2,Q,p,I2
lgs=sorted(set(m['lg'] for m in M))
for name,f in (('GD',GD),('YD',YD)):
    effs=[]
    for lg in lgs:
        g=mse([f(m) for m in M if m['lg']==lg and m['era']=='ghost'])
        b=mse([f(m) for m in M if m['lg']==lg and m['era'] in ('pre','post')])
        # season-level noise beyond match noise: inflate by between-season sd of baseline season means
        effs.append((g[0]-b[0], math.sqrt(g[1]**2+b[1]**2)))
        print(name,lg,f'{g[0]-b[0]:+.3f} ± {math.sqrt(g[1]**2+b[1]**2):.3f} (n_ghost {g[2]})')
    fe,re,se,tau2,Q,p,I2=dl(effs)
    print(f'{name}: FE {fe:+.3f}  RE {re:+.3f}±{se:.3f}  tau {math.sqrt(tau2):.3f}  Q {Q:.1f} (df {len(effs)-1}) p≈{p:.3f} I2 {I2:.2f}')
# Null for GD heterogeneity including season-to-season noise: same DL on a placebo 'season' (each non-ghost full season vs rest)
print('placebo Q for GD, each full non-ghost season vs the league\'s other seasons:')
for s in ('1516','1617','1718','1819','2122','2223','2324'):
    effs=[]
    for lg in lgs:
        g=mse([GD(m) for m in M if m['lg']==lg and m['s']==s]); b=mse([GD(m) for m in M if m['lg']==lg and m['s']!=s and m['era'] in ('pre','post')])
        effs.append((g[0]-b[0], math.sqrt(g[1]**2+b[1]**2)))
    fe,re,se,tau2,Q,p,I2=dl(effs); print(f' {s}: Q {Q:.1f} p≈{p:.3f} tau {math.sqrt(tau2):.3f}')
json.dump(None,open('/dev/null','w'))
# ---- red cards
def rc(m):
    k=None
    return m
R=[]
for m in M:
    # match by league/date/goals (team names not in matches.json)
    pass
reds=collections.defaultdict(list)
for (lg,d,h,a),(hr,ar,hg,ag) in red.items():
    D=dt.date.fromisoformat(d)
    e='pre' if D<dt.date(2020,3,15) else ('ghost' if dt.date(2020,5,16)<=D<=dt.date(2021,5,31) else ('post' if D>=dt.date(2021,8,1) else None))
    if e: reds[e].append((hr,ar))
for e in ('pre','ghost','post'):
    v=reds[e]; n=len(v); h=sum(x for x,y in v)/n; a=sum(y for x,y in v)/n
    d=mse([y-x for x,y in v]); print(f'reds {e}: home {h:.4f} away {a:.4f} away-home {d[0]:+.4f}±{d[1]:.4f} n {n}')
