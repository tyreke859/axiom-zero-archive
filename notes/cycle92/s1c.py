
import numpy as np, pandas as pd
def parse(fn):
    out=[];sid=None
    for line in open(fn):
        f=[x.strip() for x in line.split(',')]
        if f[0][:2] in('AL','EP','CP') and len(f)<=4: sid=f[0]; got=False; continue
        if got: continue
        date,hm=f[0],f[1]
        if hm not in('0000','0600','1200','1800'): continue
        w=int(f[6])
        if w>=34:
            lat=float(f[4][:-1])*(1 if f[4][-1]=='N' else -1); lon=float(f[5][:-1])*(-1 if f[5][-1]=='W' else 1)
            t=pd.Timestamp(date[:4]+'-'+date[4:6]+'-'+date[6:]+' '+hm[:2]+':00')
            out.append((sid,int(date[:4]),t,lat,lon)); got=True
    return pd.DataFrame(out,columns=['sid','yr','t','lat','lon'])
na=parse('hurdat2-1851-2025-092326.txt'); ep=parse('hurdat2-nepac-1949-2025-092926.txt')
for D in (na,ep): D['d']=(D.t-pd.Timestamp('1900-01-01')).dt.total_seconds()/86400
na.to_csv('na_gen.csv',index=False); ep.to_csv('ep_gen.csv',index=False)
cp=ep[ep.lon<=-140]; ep=ep[ep.lon>-140]
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 2*6371*np.arcsin(np.sqrt(a))
cells=[(0,1),(1,3),(3,7)]
def cnt(A,B,years,mp):
    c=np.zeros(len(cells))
    for y in years:
        a=A[A.yr==y]; b=B[B.yr==mp[y]]
        if len(a)==0 or len(b)==0: continue
        dist=hav(a.lat.values[:,None],a.lon.values[:,None],b.lat.values[None,:],b.lon.values[None,:])
        dt=np.abs(a.d.values[:,None]-(b.d.values[None,:]+np.round((y-mp[y])*365.2422*4)/4))
        far=dist>=1500
        for k,(lo,hi) in enumerate(cells): c[k]+=np.sum(far&(dt>=lo)&(dt<hi))
    return c
rng=np.random.default_rng(9201); NB=2000
res={}
for name,B,(y0,y1) in [('pre NA-EP',ep,(1966,1987)),('post NA-EP',ep,(1988,2025)),('pre NA-CP',cp,(1966,1987)),('post NA-CP',cp,(1988,2025)),('early-post NA-EP',ep,(1988,2006)),('late-post NA-EP',ep,(2007,2025))]:
    Y=np.arange(y0,y1+1)
    obs=cnt(na,B,Y,{y:y for y in Y})
    sims=np.array([cnt(na,B,Y,{y:rng.choice(Y[Y!=y]) for y in Y}) for _ in range(NB if 'CP' not in name and 'post-' not in name else 500)])
    res[name]=(obs,sims)
    print(name, f'nNA={len(na[na.yr.between(y0,y1)])} nB={len(B[B.yr.between(y0,y1)])}', '  '.join(f'{lo}-{hi}d: {obs[k]:.0f}/{sims[:,k].mean():.1f}={obs[k]/max(sims[:,k].mean(),1e-9):.2f} P<={np.mean(sims[:,k]<=obs[k]):.3f}' for k,(lo,hi) in enumerate(cells)),flush=True)
# LS-2 load split, post era
Y=np.arange(1988,2026); load={y:len(na[na.yr==y])+len(ep[ep.yr==y]) for y in Y}; med=np.median(list(load.values()))
for lab,Ys in [('busy',np.array([y for y in Y if load[y]>med])),('quiet',np.array([y for y in Y if load[y]<=med]))]:
    obs=cnt(na,ep,Ys,{y:y for y in Ys}); sims=np.array([cnt(na,ep,Ys,{y:rng.choice(Ys[Ys!=y]) for y in Ys}) for _ in range(1000)])
    print('LS2',lab,len(Ys),f'0-1d {obs[0]:.0f}/{sims[:,0].mean():.1f}={obs[0]/sims[:,0].mean():.2f} P<={np.mean(sims[:,0]<=obs[0]):.3f}',flush=True)
# fine dt structure post era
Y=np.arange(1988,2026); a=na[na.yr.between(1988,2025)]
from collections import Counter
C=Counter()
for y in Y:
    aa=na[na.yr==y]; bb=ep[ep.yr==y]
    if len(aa) and len(bb):
        dt=np.abs(aa.d.values[:,None]-bb.d.values[None,:]); dist=hav(aa.lat.values[:,None],aa.lon.values[:,None],bb.lat.values[None,:],bb.lon.values[None,:])
        for v in dt[(dt<2)&(dist>=1500)]: C[round(v,2)]+=1
print('post |dt| (d) counts <2 d:',sorted(C.items()))
