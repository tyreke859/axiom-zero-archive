import numpy as np
from s1 import *
rng=np.random.default_rng(9602)
# LS1
for B,lab,y0 in ((NA,'NA',1966),(EP,'EP',1971)):
    g={x[4]:x for x in gen(B,'G0')}
    rows=[(g[s['sid']][0],max(f[5] for f in s['fx'])) for s in B if s['sid'] in g and g[s['sid']][0]>=y0 and g[s['sid']][0]<=2025 and (lab=='NA' or g[s['sid']][3]>-140)]
    yr=np.array([r[0] for r in rows]); w=np.array([r[1] for r in rows],float)
    def gap(w):
        G=[]
        for y in np.unique(yr):
            v=np.sort(w[yr==y])
            if len(v)>=2: G.append(v[-1]-v[-2])
        return np.mean(G)
    o=gap(w); sims=np.array([gap(rng.permutation(w)) for _ in range(4000)])
    print(f'LS1 {lab} {y0}-2025 n={len(w)} mean top-2 gap obs {o:.2f} kt perm {sims.mean():.2f} P(>=) {np.mean(sims>=o):.4f} P(<=) {np.mean(sims<=o):.4f}')
# LS2
for B,lab in ((NA,'NA'),(EP,'EP')):
    a=arr(gen(B,'G0')); 
    if lab=='EP': a=a[a[:,3]>-140]
    a=a[(a[:,0]>=1966)&(a[:,0]<=2025)]
    doy=np.array([a[i,1]-(np.datetime64(f'{int(a[i,0])}-01-01')-np.datetime64('1900-01-01')).astype(int) for i in range(len(a))])
    grid=np.arange(0,367,0.25); dens=np.exp(-0.5*((grid[:,None]-doy[None,:])/7)**2).sum(1); F=np.cumsum(dens); F/=F[-1]
    u=np.interp(doy,grid,F)
    def cv(groups):
        G=[]
        for v in groups:
            v=np.sort(v); n=len(v)
            if n>=3: G.extend(np.diff(v)*(n+1))
        G=np.array(G); return G.std()/G.mean()
    groups=[u[a[:,0]==y] for y in np.unique(a[:,0])]
    o=cv(groups); sims=np.array([cv([rng.random(len(gp)) for gp in groups]) for _ in range(4000)])
    print(f'LS2 {lab} 1966-2025 n={len(a)} CV obs {o:.3f} sim {sims.mean():.3f} P(<=) {np.mean(sims<=o):.4f}')
# LS3
tracks={s['sid']:np.array([f[1:2]+f[3:5] for f in s['fx']],float) for s in NA}
g0=[x for x in gen(NA,'G0') if 1988<=x[0]<=2025 and x[3]<=-75]
dw=[]
for x in g0:
    t=tracks[x[4]]; m=(t[:,0]>=x[1])&(t[:,0]<=x[1]+7)&(t[:,1]>=8)&(t[:,1]<=30)&(t[:,2]>=-100)&(t[:,2]<=-75); dw.append(m.sum())
dw=np.array(dw); med=np.median(dw); print('LS3 dwell median',med,'range',dw.min(),dw.max())
ep=arr(gen(EP,'G0')); ep=ep[ep[:,3]>-140]; Y=np.arange(1988,2026)
for lab,sel in (('high',dw>med),('low',dw<=med)):
    tr=arr([x for x,s in zip(g0,sel) if s]); o,m,p=directional(tr,ep,Y,rng)
    print(f'LS3 {lab} n={sel.sum()} after {o[0]:.0f}/{m[0]:.1f}={o[0]/m[0]:.2f} P<={p[0]:.4f} before {o[1]/m[1]:.2f}')
