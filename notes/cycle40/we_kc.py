
import numpy as np
from scipy import stats
exec(open('we_area.py').read().split("c1=24")[0])
def kc(t,y,c0,c1):
    A=[];T=[];Tp=[]
    for c in range(c0,c1+1):
        m=(t>offmin[c-1]-2.5)&(t<offmin[c-1]+2.5)&~np.isnan(y); i0=np.where(m)[0][np.argmin(y[m])]
        m=(t>offmax[c-1]-2.5)&(t<offmax[c-1]+2.5)&~np.isnan(y); i1=np.where(m)[0][np.argmax(y[m])]
        P=y[i1]; j2=i0+np.argmax(y[i0:i1+1]>=0.2*P); j8=i0+np.argmax(y[i0:i1+1]>=0.8*P)
        A.append(P); T.append(t[j8]-t[j2]); Tp.append(t[i1]-t[i0])
    A=np.array(A);T=np.array(T);Tp=np.array(Tp); n=len(A)
    def rp(x):
        r=np.corrcoef(x,A)[0,1]; tt=r*np.sqrt(n-2)/np.sqrt(1-r*r); return r,1-2*stats.t.sf(abs(tt),n-2)
    return rp(T),rp(Tp)
for a in [5,6]:
  for c1 in [23,25]:
    for nm,(t,x) in {'SN':(tS,xS),'AREA':(tA,xA)}.items():
        (r,s),(rp_,sp)=kc(t,gauss(x,a),12,c1)
        print(f"a={a} cycles12-{c1} {nm:5s} T(0.2P->0.8P) r={r:+.2f} signif={100*s:.1f}%  | peak-T r={rp_:+.2f} ({100*sp:.1f}%)")
