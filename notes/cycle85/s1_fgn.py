import numpy as np, sys
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle84')
from load import ALL
from haar import haar, scales_for
rng=np.random.default_rng(85)
y,x=ALL['GISTEMP'](); n=len(x); t=np.arange(n); S=scales_for(n)
def Habove(z):
    F=haar(z,S); i=np.argmin(F)
    return np.polyfit(np.log(S[i:]),np.log(F[i:]),1)[0] if len(S)-i>=3 else np.nan
obs=Habove(x); print('observed H_above',round(obs,3),'n',n,'scales',S.tolist())
def arfima(d,n,burn=2000):
    m=n+burn; k=np.arange(1,m); psi=np.concatenate([[1],np.cumprod((k-1+d)/k)])
    e=rng.normal(size=2*m); z=np.convolve(e,psi)[m:2*m]  # MA(inf) truncated at m
    return z[-n:]
for deg in [1,2]:
    fit=np.polyval(np.polyfit(t,x,deg),t); sd=(x-fit).std()
    for d in ([0.2,0.3,0.36,0.45] if deg==1 else [0.36]):
        H=[]
        for _ in range(1000):
            e=arfima(d,n); e=(e-e.mean())/e.std()*sd
            H.append(Habove(fit+e))
        H=np.array(H); f=np.nanmean(H>=obs)
        print(f"deg {deg} + ARFIMA d={d}: H_above median {np.nanmedian(H):.2f} 5-95% {np.round(np.nanpercentile(H,[5,95]),2)}; frac>=obs {f:.3f}; nan {np.isnan(H).mean():.3f}")
# no-trend pure long memory: what d would be needed to reach 0.53 at all?
sd=(x-x.mean()).std()
for d in [0.45,0.49]:
    H=np.array([Habove((lambda e:(e-e.mean())/e.std()*sd)(arfima(d,n))) for _ in range(500)])
    print(f"no trend ARFIMA d={d}: median {np.nanmedian(H):.2f}, frac>=obs {np.nanmean(H>=obs):.3f}, nan {np.isnan(H).mean():.2f}")
