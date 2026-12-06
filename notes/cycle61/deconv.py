
import numpy as np, pandas as pd
from scipy import stats as st
rng=np.random.default_rng(61)
d=pd.read_csv('../cycle60/koi.csv')
d=d[(d.koi_disposition!='FALSE POSITIVE')&d.koi_prad.notna()&d.koi_model_snr.notna()&d.koi_period.notna()]
d=d[(d.koi_prad>0.3)&(d.koi_prad<=10)&(d.koi_model_snr>=7.1)].copy()
d['kk']=d.koi_model_snr/(d.koi_prad**2*d.koi_period**(-1/3))
mult=d[d.groupby('kepid').kepid.transform('size')>=2].sort_values(['kepid','koi_period'])
S=[(s.koi_period.values, np.log10(s.koi_prad.values), np.median(s.kk.values)) for _,s in mult.groupby('kepid')]
obs_lr=np.concatenate([s[1] for s in S])
def radj(sl):
    a=[];b=[]
    for P,lr,k in sl: a+=list(lr[:-1]); b+=list(lr[1:])
    return np.corrcoef(a,b)[0,1]
# intrinsic distribution: histogram in log R on [log 0.5, log 10], NB bins, uniform within bin
NB=40; edges=np.linspace(np.log10(0.5),1.0,NB+1); cen=(edges[:-1]+edges[1:])/2; wid=edges[1]-edges[0]
# per planet slot (P,k): detection threshold in logR
thr=np.concatenate([0.5*np.log10(7.1*P**(1/3)/k) for P,lr,k in S])
# detection prob per bin per slot (fraction of bin above thr)
lo=edges[:-1][None,:]; hi=edges[1:][None,:]
pdet=np.clip((hi-np.maximum(lo,thr[:,None]))/wid,0,1)   # slots x bins
obs_h=np.histogram(np.clip(obs_lr,edges[0],edges[-1]-1e-9),edges)[0].astype(float)
w=np.ones(NB)/NB
for it in range(2000):
    # expected detected histogram: each slot draws from w truncated to detectable region (conditioned on detection, as in nulls)
    q=pdet*w[None,:]; Z=q.sum(1,keepdims=True); Z[Z==0]=1
    exp_h=(q/Z).sum(0)
    w=w*(obs_h+1e-9)/(exp_h+1e-9); w/=w.sum()
q=pdet*w[None,:]; Z=q.sum(1,keepdims=True); exp_h=(q/Z).sum(0)
print('deconvolution fit: chi2-ish %.1f over %d bins; max|obs-exp| %.1f'%(np.sum((obs_h-exp_h)**2/np.maximum(exp_h,1)),NB,np.max(np.abs(obs_h-exp_h))))
print('intrinsic w (per bin, R centers):'); print(' '.join('%.2f:%.3f'%(10**c,x) for c,x in zip(cen,w)))
np.save('w_intrinsic.npy',w)
def sim(w):
    sl=[]
    for P,lr,k in S:
        rr=[]
        for p in P:
            t=0.5*np.log10(7.1*p**(1/3)/k)
            pd_=np.clip((edges[1:]-np.maximum(edges[:-1],t))/wid,0,1); pr=w*pd_
            if pr.sum()==0: rr.append(np.nan); continue
            b=rng.choice(NB,p=pr/pr.sum()); l=max(edges[b],t); rr.append(l+rng.random()*(edges[b+1]-l))
        rr=np.array(rr)
        if np.any(np.isnan(rr)): continue
        sl.append((P,rr,k))
    return sl
rs=[];ks=[]
for i in range(200):
    sl=sim(w); rs.append(radj(sl))
    if i<20: ks.append(st.ks_2samp(np.concatenate([s[1] for s in sl]),obs_lr).statistic)
print('deconvolved-universal null: r_adj %.3f ± %.3f (max %.3f), KS D %.3f (obs r_adj %.3f)'%(np.mean(rs),np.std(rs),np.max(rs),np.mean(ks),radj(S)))
# sensitivity: S/N threshold 10 and 15 instead of 7.1 in null (detection harder => more truncation)

