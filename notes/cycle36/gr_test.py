
import pandas as pd, numpy as np, pickle
exec(open('bath.py').read().split("GK_L=")[0])  # reuse loaders/functions
WC=lambda M:2*10**(-2.44+0.59*M)
# foreshock/doublet count: M>=7 events not preceded by a larger one but followed by a >= one within 2L,365d
nf=0; ntot=0
for i in np.where(m>=7.0)[0]:
    R=WC(m[i]); T=365.
    if t[i]+T>tend: continue
    idx=np.arange(np.searchsorted(t,t[i]-T),np.searchsorted(t,t[i]+T,side='right')); idx=idx[idx!=i]
    near=idx[dist(i,idx)<=R]
    if (m[near[t[near]<t[i]]]>=m[i]).any(): continue
    ntot+=1
    if (m[near[t[near]>t[i]]]>=m[i]).any(): nf+=1
print(f"not-preceded M>=7: {ntot}; followed by >= event (foreshock/doublet, excluded): {nf} ({nf/ntot:.1%})")
# collect aftershock mags per sequence for 2L_365d
res=pickle.load(open('res.pkl','rb'))[0] if False else None
seqs=[]
for i in np.where(m>=7.0)[0]:
    R=WC(m[i]); T=365.
    if t[i]+T>tend: continue
    idx=np.arange(np.searchsorted(t,t[i]-T),np.searchsorted(t,t[i]+T,side='right')); idx=idx[idx!=i]
    near=idx[dist(i,idx)<=R]
    if (m[near]>=m[i]).any(): continue
    a=near[t[near]>t[i]]
    seqs.append((m[i],m[a],t[a]-t[i]))
for Mc in [5.0,5.3]:
    allas=np.concatenate([s[1][s[1]>=Mc-1e-9] for s in seqs])
    b=np.log10(np.e)/(allas.mean()-(Mc-0.05))
    print(f"Mc={Mc}: pooled aftershocks {len(allas)}, Aki-Utsu b={b:.3f} +- {b/np.sqrt(len(allas)):.3f}")
    u=[];dms=[];ns=[]
    for Mm,ma,dt in seqs:
        x=ma[ma>=Mc-1e-9]; n=len(x)
        if n==0: continue
        mx=x.max()
        # discrete GR: P(max<=mx) with bins of 0.1; use randomized PIT
        F=lambda q:(1-10**(-b*(q-(Mc-0.05))))**n
        lo_,hi_=F(mx-0.05),F(mx+0.05)
        u.append(lo_+np.random.default_rng(len(u)).random()*(hi_-lo_)); dms.append(Mm-mx); ns.append(n)
    u=np.array(u); n_=len(u)
    D=np.max(np.abs(np.sort(u)-np.arange(1,n_+1)/n_))
    print(f"   sequences with n>=1: {n_}; PIT mean {u.mean():.3f} (0.5 expected, se {0.2887/np.sqrt(n_):.3f}); deciles",np.histogram(u,bins=10,range=(0,1))[0], f"KS D={D:.3f} (5% crit {1.36/np.sqrt(n_):.3f})")
# Vere-Jones: mainshock & largest AS as top-2 of same GR sample -> dM ~ Exp(b ln10)
b=1.0
dm=np.array([Mm-ma.max() for Mm,ma,dt in seqs if len(ma)])
print(f"Vere-Jones top-2 prediction mean dM = 1/(b ln10) = {1/(b*np.log(10)):.2f} for b=1 ; observed {dm.mean():.2f}")
# is mainshock an outlier relative to its own aftershock GR? P(max of n+1 draws is >= Mm) under GR fitted
Mc=5.0
bb=np.log10(np.e)/(np.concatenate([s[1][s[1]>=Mc] for s in seqs]).mean()-(Mc-0.05))
pm=[]
for Mm,ma,dt in seqs:
    n=(ma>=Mc).sum()
    if n<5: continue
    pm.append(1-(1-10**(-bb*(Mm-0.05-(Mc-0.05))))**(n+1))  # P(largest of n+1 GR draws >= Mm)
pm=np.array(pm); print(f"mainshock vs own sequence GR (n>=5, {len(pm)} seqs): median P(max of n+1 >= Mm) = {np.median(pm):.3f}; frac < 0.05: {(pm<0.05).mean():.2f}")
