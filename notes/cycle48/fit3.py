
import numpy as np
T,V=np.load('merged.npy')
def rates(V):
    return [round(np.polyfit(T[(T>=lo)&(T<hi)],V[(T>=lo)&(T<hi)],1)[0],2) for lo,hi in [(1993,2003),(2003,2013),(2013,2023)]]
for d in [0,1.0,1.5]:
    V2=V.copy(); s=T<1999.1; V2[s]=V[s]-d*(T[s]-1999.1); print('drift',d,'decade rates',rates(V2))
s=T>=1993; x=T[s]; y=V[s]; n=len(x)
def rss(X): c=np.linalg.lstsq(X,y,rcond=None)[0]; return ((y-X@c)**2).sum()
q=rss(np.vstack([np.ones(n),x-2009,(x-2009)**2]).T)
best=None
for k in np.arange(1998,2021,0.25):
    r=rss(np.vstack([np.ones(n),x-2009,np.maximum(x-k,0)]).T)
    if best is None or r<best[0]: best=(r,k)
print('RSS quad',round(q),'best hinge',best[1],'RSS',round(best[0]),'(same #params; hinge knot chosen post hoc)')
c=np.linalg.lstsq(np.vstack([np.ones(n),x-2009,np.maximum(x-best[1],0)]).T,y,rcond=None)[0]
print('hinge rates before/after',round(c[1],2),round(c[1]+c[2],2))
