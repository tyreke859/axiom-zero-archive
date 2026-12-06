
import json, math, datetime as dt, statistics as st
M=json.load(open('/workspace/axiom-zero/notes/cycle79/matches.json'))
for m in M: m['D']=dt.date.fromisoformat(m['d'])
D=dt.date
GD=lambda m:m['hg']-m['ag']; YD=lambda m:None if m['hy'] is None else m['ay']-m['hy']
def mse(v):
    v=[x for x in v if x is not None]; n=len(v); return sum(v)/n, st.stdev(v)/math.sqrt(n), n
a,b=D(2020,8,21),D(2020,11,1)   # union of DE/FR/IT permitted windows
res={}
for name,f in (('GD',GD),('YD',YD)):
    E=[]
    for lg in ('E0','E1','SP1','SP2'):  # closed throughout this window
        g=mse([f(m) for m in M if m['lg']==lg and a<=m['D']<=b])
        base=[]
        for y in (2015,2016,2017,2018,2021,2022,2023):
            base+=[f(m) for m in M if m['lg']==lg and D(y,a.month,a.day)<=m['D']<=D(y,b.month,b.day)]
        bb=mse(base); e=g[0]-bb[0]; s=math.hypot(g[1],bb[1]); E.append((e,s,g[2]))
        print(name,lg,f'closed early-season n{g[2]} {g[0]:+.3f} vs cal. baseline {bb[0]:+.3f}: {e:+.3f}±{s:.3f}')
    w=[1/s**2 for e,s,n in E]; p=sum(wi*e for wi,(e,s,n) in zip(w,E))/sum(w)
    print(f'{name} pooled EN/ES closed early-season effect {p:+.3f}±{1/math.sqrt(sum(w)):.3f} (n{sum(n for _,_,n in E)})')
