
import numpy as np, pandas as pd
df=pd.read_csv('amp.csv'); rng=np.random.default_rng(1)
y=df.year.values.astype(float)
for col in ['A','B1yr']:
    a=df[col].values; m=np.isfinite(a); yy=y[m]; aa=a[m]
    # linear vs hinge at break k
    X1=np.c_[np.ones_like(yy),yy-1990]; b1,*_=np.linalg.lstsq(X1,aa,rcond=None); r1=aa-X1@b1; rss1=r1@r1
    best=None; out=[]
    for k in range(1975,2011):
        X=np.c_[X1,np.maximum(yy-k,0)]; b,*_=np.linalg.lstsq(X,aa,rcond=None); r=aa-X@b; rss=r@r
        out.append((k,rss,b[1],b[1]+b[2]))
        if best is None or rss<best[1]: best=(k,rss,b[1],b[1]+b[2])
    n=len(aa); F=(rss1-best[1])/(best[1]/(n-3))
    # null: linear + AR(1) noise fitted to r1, compute sup-F
    phi=np.corrcoef(r1[:-1],r1[1:])[0,1]; sd=np.std(r1)*np.sqrt(1-phi**2)
    supF=[]
    for i in range(2000):
        e=np.zeros(n); e[0]=rng.normal(0,np.std(r1))
        for j in range(1,n): e[j]=phi*e[j-1]+rng.normal(0,sd)
        z=X1@b1+e; bb,*_=np.linalg.lstsq(X1,z,rcond=None); rr=z-X1@bb; r0=rr@rr; mn=1e9
        for k in range(1975,2011):
            X=np.c_[X1,np.maximum(yy-k,0)]; b,*_=np.linalg.lstsq(X,z,rcond=None); r=z-X@b; mn=min(mn,r@r)
        supF.append((r0-mn)/(mn/(n-3)))
    p=np.mean(np.array(supF)>=F)
    # pre-specified break 1985 (Wang's 'mid-1980s')
    X=np.c_[X1,np.maximum(yy-1985,0)]; b,*_=np.linalg.lstsq(X,aa,rcond=None)
    print(f'{col}: n {n}, phi {phi:.2f}; best hinge {best[0]} slopes before {best[2]*10:.3f} after {best[3]*10:.3f} ppm/dec; supF {F:.2f} p(AR1 null, break searched) {p:.3f}; hinge1985 slopes {b[1]*10:.3f} / {(b[1]+b[2])*10:.3f}')
