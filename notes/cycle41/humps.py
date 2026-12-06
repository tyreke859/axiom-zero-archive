
import numpy as np
exec(open('flip.py').read().split('\nfor lab,f')[0])
f=sm13
def humps(t,y,c):
    i0=np.argmin(np.abs(t-offmin[c-1])); i1=np.argmin(np.abs(t-offmin[c]))if c<25 else len(t)-1
    seg=y[i0:i1]; ts=t[i0:i1]; m=np.nanmax(seg)
    loc=[k for k in range(1,len(seg)-1) if seg[k]>=seg[k-1] and seg[k]>=seg[k+1] and seg[k]>=0.85*m]
    # merge maxima within 1 yr
    out=[]
    for k in loc:
        if out and ts[k]-ts[out[-1]]<1.0:
            if seg[k]>seg[out[-1]]: out[-1]=k
        else: out.append(k)
    return ' '.join(f"{ts[k]:.1f}({seg[k]/m:.2f})" for k in out)
for c in range(12,24):
    print(c,'| aN',humps(tN,f(xN),c),'| aS',humps(tSo,f(xSo),c),'| aT',humps(tM,f(xM),c),'| hN',humps(tB,f(hN),c),'| hS',humps(tB,f(hS),c),'| SN',humps(tS,f(xS),c))

