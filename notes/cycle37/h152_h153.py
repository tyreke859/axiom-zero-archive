
import pandas as pd, numpy as np
exec(open('../cycle36/bath.py').read().split("print('events'")[0].replace("glob.glob('cat_*.csv')","glob.glob('../cycle36/cat_*.csv')"))
t=df.t.values; la=np.radians(df.latitude.values); lo=np.radians(df.longitude.values); m=df.mag.values; mt=df.magType.str.lower().values
def dist(i,idx):
    dl=la[idx]-la[i]; dn=lo[idx]-lo[i]
    a=np.sin(dl/2)**2+np.cos(la[i])*np.cos(la[idx])*np.sin(dn/2)**2
    return 6371*2*np.arcsin(np.sqrt(np.minimum(a,1)))
tend=(pd.Timestamp('2025-12-31',tz='UTC')-pd.Timestamp('1995-01-01',tz='UTC')).total_seconds()/86400
WC=lambda M:2*10**(-2.44+0.59*M)
seqs=[]
for i in np.where(m>=7.0)[0]:
    R=WC(m[i]); T=365.
    if t[i]+T>tend: continue
    idx=np.arange(np.searchsorted(t,t[i]-T),np.searchsorted(t,t[i]+T,side='right')); idx=idx[idx!=i]
    near=idx[dist(i,idx)<=R]
    if (m[near]>=m[i]).any(): continue
    a=near[t[near]>t[i]]
    seqs.append((m[i],m[a],t[a]-t[i],mt[i],mt[a]))
print('sequences',len(seqs))
import pickle; pickle.dump(seqs,open('seqs.pkl','wb'))
rng=np.random.default_rng(1)
def analyse(tmin,Mc=5.0,label=''):
    sel=[(Mm,ma[dt>=tmin]) for Mm,ma,dt,_,_ in seqs]
    allas=np.concatenate([x[x>=Mc-1e-9] for _,x in sel])
    b=np.log10(np.e)/(allas.mean()-(Mc-0.05))
    dm=np.array([Mm-x.max() for Mm,x in sel if len(x)]); Mms=np.array([Mm for Mm,x in sel if len(x)])
    u=[];pm=[]
    for Mm,x in sel:
        x=x[x>=Mc-1e-9]; n=len(x)
        if n==0: continue
        F=lambda q:(1-10**(-b*(q-(Mc-0.05))))**n
        l,h=F(x.max()-0.05),F(x.max()+0.05); u.append(l+rng.random()*(h-l))
        if n>=5: pm.append(1-(1-10**(-b*(Mm-Mc)))**(n+1))
    u=np.array(u); N=len(u); D=np.max(np.abs(np.sort(u)-np.arange(1,N+1)/N)); pm=np.array(pm)
    sl=np.polyfit(Mms,dm,1)[0]
    print(f"{label} tmin={tmin}d Mc={Mc}: seqs w/ AS>=4.5 {len(dm)}, mean dM {dm.mean():.2f} (se {dm.std()/np.sqrt(len(dm)):.2f}) slope {sl:.2f} | b {b:.3f} nAS {len(allas)} | PIT N {N} mean {u.mean():.3f} D {D:.3f} crit {1.36/np.sqrt(N):.3f} deciles {np.histogram(u,10,(0,1))[0]} | mainshock P med {np.median(pm):.3f} frac<.05 {(pm<.05).mean():.2f} (n={len(pm)})")
    return sel,b
for tmin in [0,0.01,0.1,1.0,3.0]:
    analyse(tmin)
for tmin in [0,1.0]:
    analyse(tmin,Mc=5.3)
# H15.3: GLMs for productivity including n=0
import statsmodels.api as sm
for Mc in [5.0,5.3]:
  for tmin in [0,1.0]:
    Mm=np.array([s[0] for s in seqs]); n=np.array([((s[1]>=Mc-1e-9)&(s[2]>=tmin)).sum() for s in seqs])
    X=sm.add_constant(Mm-7)
    p=sm.GLM(n,X,family=sm.families.Poisson()).fit()
    nb=sm.NegativeBinomial(n,X).fit(disp=0)
    pos=n>0; ols=np.polyfit(Mm[pos],np.log10(n[pos]),1)[0]
    print(f"Mc {Mc} tmin {tmin}: N {len(n)} zeros {(n==0).sum()} | Poisson alpha {p.params[1]/np.log(10):.3f}±{p.bse[1]/np.log(10):.3f} | NB alpha {nb.params[1]/np.log(10):.3f}±{nb.bse[1]/np.log(10):.3f} disp {nb.params[2]:.2f} | OLS log n (n>0) {ols:.3f}")

