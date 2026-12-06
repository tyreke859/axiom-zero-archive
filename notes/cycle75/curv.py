# Is the rise of fixed-xmin Hill zeta at the top of UAs consistent with a pure PL (zeta .718 above 6068) or with the fitted tLN?
import numpy as np, math
from scipy import stats
ua=np.load('ua.npy'); rng=np.random.default_rng(1); xm0=6068; n0=(ua>=xm0).sum()
def hill(x,xm):
    s=x[x>=xm]; return n0 if False else (len(s)/np.sum(np.log(s/xm)) if len(s)>3 else np.nan)
obs={q:hill(ua,q) for q in [402000,191000,100000]}
print('obs',{k:round(v,3) for k,v in obs.items()})
for name in ['PL','tLN']:
    res={q:[] for q in obs}
    for b in range(4000):
        if name=='PL': sim=xm0*(1-rng.random(n0))**(-1/0.718)
        else:
            m,s=-8.419,5.281; lo=stats.norm.cdf(math.log(5000),m,s); u=lo+(1-lo)*rng.random(2386); sim=np.exp(stats.norm.ppf(u,m,s))
        for q in obs: res[q].append(hill(sim,q))
    print(name,' '.join('@%d: mean %.3f, P(>=obs) %.4f'%(q,np.nanmean(v),np.mean(np.array(v)>=obs[q])) for q,v in res.items()))
