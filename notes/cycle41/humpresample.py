
import numpy as np, itertools
exec(open('flip.py').read().split('\nfor lab,f')[0])
f=sm13
def humplist(t,y,c,thr):
    i0=np.argmin(np.abs(t-offmin[c-1])); i1=np.argmin(np.abs(t-offmin[c]))
    seg=y[i0:i1]; ts=t[i0:i1]; m=np.nanmax(seg)
    loc=[k for k in range(1,len(seg)-1) if seg[k]>=seg[k-1] and seg[k]>=seg[k+1] and seg[k]>=thr*m]
    out=[]
    for k in loc:
        if out and ts[k]-ts[out[-1]]<1.0:
            if seg[k]>seg[out[-1]]: out[-1]=k
        else: out.append(k)
    return t[i0], [ts[k] for k in out], m
for name,t,y in [('area',tM,f(xM)),('SN',tS,f(xS))]:
  for thr in [0.9,0.85]:
    rows=[humplist(t,y,c,thr) for c in range(12,24)]
    A=np.array([r[2] for r in rows]); opts=[[p-r[0] for p in r[1]] for r in rows]
    rs=[np.corrcoef(np.array(T),A)[0,1] for T in itertools.product(*opts)]
    base=np.corrcoef([ (r[1][int(np.argmax([y[np.argmin(np.abs(t-p))] for p in r[1]]))]-r[0]) for r in rows],A)[0,1]
    print(name,'thr',thr,'n combos',len(rs),'argmax r %.2f'%base,'range %.2f..%.2f'%(min(rs),max(rs)),'IQR %.2f..%.2f'%tuple(np.percentile(rs,[25,75])))

