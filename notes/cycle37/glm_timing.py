
import numpy as np, pickle
from scipy.optimize import minimize
from scipy.special import gammaln
seqs=pickle.load(open('seqs.pkl','rb'))
Mm=np.array([s[0] for s in seqs])
def fit(n,x):
    X=np.c_[np.ones_like(x),x]
    nllp=lambda p:-(n*(X@p)-np.exp(X@p)-gammaln(n+1)).sum()
    rp=minimize(nllp,[1,2],method='BFGS')
    def nllnb(q):
        mu=np.exp(X@q[:2]); r=np.exp(q[2])
        return -(gammaln(n+r)-gammaln(r)-gammaln(n+1)+r*np.log(r/(r+mu))+n*np.log(mu/(r+mu))).sum()
    rn=minimize(nllnb,[rp.x[0],rp.x[1],0],method='BFGS')
    return rp.x[1]/np.log(10),np.sqrt(rp.hess_inv[1,1])/np.log(10),rn.x[1]/np.log(10),np.sqrt(rn.hess_inv[1,1])/np.log(10),np.exp(rn.x[2])
rng=np.random.default_rng(0)
for Mc in [5.0,5.3]:
  for tmin in [0,1.0]:
    n=np.array([((s[1]>=Mc-1e-9)&(s[2]>=tmin)).sum() for s in seqs])
    a,ae,b,be,r=fit(n,Mm-7)
    bs=[fit(n[k],Mm[k]-7)[2] for k in (rng.integers(0,len(n),len(n)) for _ in range(200))]
    pos=n>0; ols=np.polyfit(Mm[pos],np.log10(n[pos]),1)[0]
    print(f"Mc {Mc} tmin {tmin}: zeros {(n==0).sum()}/{len(n)} | Poisson a {a:.3f}±{ae:.3f} | NB a {b:.3f}±{be:.3f} (boot 95% {np.percentile(bs,2.5):.2f}-{np.percentile(bs,97.5):.2f}) NB shape r {r:.2f} | OLS log n>0 {ols:.3f}")
# where is the largest aftershock in time, and early share of counts, by Mm bin
bins=[(7.0,7.3),(7.3,7.6),(7.6,8.0),(8.0,9.5)]
for lo,hi in bins:
    S=[s for s in seqs if lo<=s[0]<hi and len(s[1])]
    f1=np.mean([s[2][np.argmax(s[1])]<1 for s in S])
    f01=np.mean([s[2][np.argmax(s[1])]<0.1 for s in S])
    sh=[((s[1]>=5)&(s[2]<1)).sum()/max(((s[1]>=5)).sum(),1) for s in S if (s[1]>=5).sum()>=3]
    # b in first day vs later, pooled within bin
    def bval(x,Mc=5.0):
        x=x[x>=Mc-1e-9]; return np.log10(np.e)/(x.mean()-(Mc-0.05)), len(x)
    e=np.concatenate([s[1][s[2]<1] for s in S]); l=np.concatenate([s[1][s[2]>=1] for s in S])
    print(f"Mm[{lo},{hi}) N {len(S)}: largest AS within 0.1 d {f01:.2f}, within 1 d {f1:.2f}; median share of n(>=5) in day 1 {np.median(sh):.2f}; b day1 {bval(e)[0]:.2f} (n {bval(e)[1]}) b later {bval(l)[0]:.2f} (n {bval(l)[1]})")
# Omori expectation for share in first day: K/(t+c)^p, c=0.05d, p=1.1, T=365
for c,p in [(0.01,1.0),(0.05,1.1),(0.2,1.1)]:
    from scipy.integrate import quad
    f=lambda t:(t+c)**-p
    print(f"Omori c={c} p={p}: share in first day {quad(f,0,1)[0]/quad(f,0,365,limit=200)[0]:.2f}")

