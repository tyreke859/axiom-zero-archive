import numpy as np
from s1 import *
rng=np.random.default_rng(9606)
def doyof(a): return np.array([a[i,1]-(np.datetime64(f'{int(a[i,0])}-01-01')-np.datetime64('1900-01-01')).astype(int) for i in range(len(a))])
ep=arr(gen(EP,'G0')); ep=ep[(ep[:,3]>-140)&(ep[:,0]>=1966)&(ep[:,0]<=2025)]; ed=doyof(ep)
na=arr(gen(NA,'G0')); na=na[(na[:,3]<=-75)&(na[:,0]>=1966)&(na[:,0]<=2025)]; nd=doyof(na)
def F1(days,y0=1966,y1=2025):
    c=np.zeros(2)
    for y in range(y0,y1+1):
        m=ep[:,0]==y; s=ep[m]; d=days[m]
        if len(s)<2: continue
        i,j=np.triu_indices(len(s),1); dist=hav(s[i,2],s[i,3],s[j,2],s[j,3]); c+= [np.sum((np.abs(d[i]-d[j])<2)&(dist<1500)),np.sum((np.abs(d[i]-d[j])<2)&(dist>=1500))]
    return c
def draw(a,dd):
    out=dd.copy()
    for y in np.unique(a[:,0]):
        m=a[:,0]==y; out[m]=rng.choice(dd[~m],m.sum(),replace=False)
    return out
for y0,y1 in ((1966,2025),(1988,2025),(1966,1987)):
    sel=(ep[:,0]>=y0)&(ep[:,0]<=y1)
    o=F1(ed,y0,y1); S=np.array([F1(draw(ep,ed),y0,y1) for _ in range(2000)]); m=S.mean(0)
    print(f'F1 EP {y0}-{y1} |dt|<2d near {o[0]:.0f}/{m[0]:.1f}={o[0]/m[0]:.2f} P<={np.mean(S[:,0]<=o[0]):.4f} | far>=1500 {o[1]:.0f}/{m[1]:.1f}={o[1]/m[1]:.2f} P<={np.mean(S[:,1]<=o[1]):.4f}',flush=True)
def F2(e,n,y0,y1):
    c=0
    for y in range(y0,y1+1):
        a=e[ep[:,0]==y]; b=n[na[:,0]==y]
        if len(a) and len(b): c+=np.sum(np.abs(a[:,None]-b[None,:])<2)
    return c
for y0,y1 in ((1966,2025),(1988,2025),(1966,1987)):
    o=F2(ed,nd,y0,y1); S=np.array([F2(draw(ep,ed),draw(na,nd),y0,y1) for _ in range(2000)])
    print(f'F2 EP x NA(W75) {y0}-{y1} |dt|<2d {o}/{S.mean():.1f}={o/S.mean():.2f} P<={np.mean(S<=o):.4f}',flush=True)
