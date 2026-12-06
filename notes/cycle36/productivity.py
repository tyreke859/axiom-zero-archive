
exec(open('gr_test.py').read().split("for Mc in")[0].split("# foreshock")[0])
import numpy as np
seqs=[]
for i in np.where(m>=7.0)[0]:
    R=WC(m[i]); T=365.
    if t[i]+T>tend: continue
    idx=np.arange(np.searchsorted(t,t[i]-T),np.searchsorted(t,t[i]+T,side='right')); idx=idx[idx!=i]
    near=idx[dist(i,idx)<=R]
    if (m[near]>=m[i]).any(): continue
    a=near[t[near]>t[i]]; seqs.append((m[i],m[a],t[a]-t[i]))
for Mc in [5.0,5.3]:
    Mm=np.array([s[0] for s in seqs]); n=np.array([(s[1]>=Mc).sum() for s in seqs])
    ok=n>0; c=np.polyfit(Mm[ok],np.log10(n[ok]),1)
    # bootstrap slope
    rng=np.random.default_rng(1); bs=[]
    I=np.where(ok)[0]
    for _ in range(2000):
        k=rng.choice(I,len(I)); bs.append(np.polyfit(Mm[k],np.log10(n[k]),1)[0])
    # Poisson-ish binned: mean n by Mm bin
    bins=[7,7.3,7.6,8,9.5]; mb=[ (Mm[(Mm>=bins[j])&(Mm<bins[j+1])].mean(), n[(Mm>=bins[j])&(Mm<bins[j+1])].mean()) for j in range(4)]
    cb=np.polyfit([x[0] for x in mb],np.log10([x[1] for x in mb]),1)
    print(f"Mc={Mc}: OLS slope log10 n vs Mm (n>0, {ok.sum()} seqs) = {c[0]:.2f} [boot 95% {np.percentile(bs,2.5):.2f},{np.percentile(bs,97.5):.2f}]; zero-count seqs {(~ok).sum()}; slope of log mean-n by bin = {cb[0]:.2f}", [(round(a,2),round(b_,1)) for a,b_ in mb])
