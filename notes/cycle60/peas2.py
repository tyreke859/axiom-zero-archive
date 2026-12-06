
import numpy as np, pandas as pd
from scipy import stats as st
rng=np.random.default_rng(601)
d=pd.read_csv('koi.csv')
d=d[(d.koi_disposition!='FALSE POSITIVE')&d.koi_prad.notna()&d.koi_model_snr.notna()&d.koi_period.notna()]
d=d[(d.koi_prad>0.3)&(d.koi_prad<=10)&(d.koi_model_snr>=7.1)].copy()
d['kk']=d.koi_model_snr/(d.koi_prad**2*d.koi_period**(-1/3))
mult=d[d.groupby('kepid').kepid.transform('size')>=2].sort_values(['kepid','koi_period'])
S=[(s.koi_period.values, np.log10(s.koi_prad.values), np.median(s.kk.values)) for _,s in mult.groupby('kepid')]
obs_lr=np.concatenate([s[1] for s in S])
def radj(sl, mink=2):
    a=[];b=[]
    for P,lr,k in sl:
        if len(lr)<mink: continue
        a+=list(lr[:-1]); b+=list(lr[1:])
    return np.corrcoef(a,b)[0,1]
def rskip(sl):
    a=[];b=[]
    for P,lr,k in sl:
        a+=list(lr[:-2]); b+=list(lr[2:])
    return np.corrcoef(a,b)[0,1]
def icc(sl):
    # one-way ANOVA ICC of log R across systems
    groups=[lr for P,lr,k in sl]; N=sum(len(g) for g in groups); G=len(groups)
    gm=np.concatenate(groups).mean()
    msb=sum(len(g)*(g.mean()-gm)**2 for g in groups)/(G-1)
    msw=sum(((g-g.mean())**2).sum() for g in groups)/(N-G)
    n0=(N-sum(len(g)**2 for g in groups)/N)/(G-1)
    return (msb-msw)/(msb+(n0-1)*msw)
print('observed: r_adj(all) %.3f r_adj(>=3) %.3f r_skip(>=3) %.3f ICC %.3f'%(radj(S),radj(S,3),rskip(S),icc(S)))
# exchangeability within >=3 systems: mean |dlogR| adjacent minus skip, vs within-system shuffle
def dd(sl):
    a=[];s=[]
    for P,lr,k in sl:
        if len(lr)<3: continue
        a+=list(np.abs(np.diff(lr))); s+=list(np.abs(lr[2:]-lr[:-2]))
    return np.mean(a)-np.mean(s), np.mean(a), np.mean(s)
o=dd(S); pr=np.array([dd([(P,rng.permutation(lr),k) for P,lr,k in S])[0] for _ in range(3000)])
print('|dlogR| adj %.4f skip %.4f diff %.4f; shuffle diff mean %.4f sd %.4f; P(<=obs) %.4f'%(o[1],o[2],o[0],pr.mean(),pr.std(),np.mean(pr<=o[0])))
# universal power-law null: dN/dlnR ∝ R^-alpha on [0.5,10], truncated below at star/period threshold
lo,hi=0.5,10.0
def draw(alpha,rmin):
    rmin=max(rmin,lo)
    if rmin>=hi: return np.nan
    u=rng.random()
    if abs(alpha)<1e-9: return np.exp(np.log(rmin)+u*(np.log(hi)-np.log(rmin)))
    a,b=rmin**(-alpha),hi**(-alpha)
    return (a+u*(b-a))**(-1/alpha)
for alpha in [-0.5,0,0.5,1,1.5,2,3]:
    rs=[];ks=[];ic=[]
    for it in range(100):
        sl=[]
        for P,lr,k in S:
            rr=np.array([draw(alpha,np.sqrt(7.1*p**(1/3)/k)) for p in P])
            if np.any(np.isnan(rr)): continue
            sl.append((P,np.log10(rr),k))
        rs.append(radj(sl)); ic.append(icc(sl))
        if it<10: ks.append(st.ks_2samp(np.concatenate([s[1] for s in sl]),obs_lr).statistic)
    print('alpha %4.1f null r_adj %.3f±%.3f ICC %.3f KS-D vs observed radii %.3f'%(alpha,np.mean(rs),np.std(rs),np.mean(ic),np.mean(ks)))
