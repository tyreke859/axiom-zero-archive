
import numpy as np, pandas as pd
d=pd.read_pickle('births.pkl'); d=d[~d.hol].reset_index(drop=True)
def dummies(s): 
    s=pd.Categorical(s); return np.eye(len(s.categories))[s.codes][:,1:]
ym=d.year.astype(str)+'-'+d.month.astype(str); yd=d.year.astype(str)+'-'+d.day_of_week.astype(str)
X0=np.column_stack([np.ones(len(d)),dummies(ym),dummies(yd),d.d13.values.astype(float), (d.d13&(d.day_of_week==5)).values.astype(float)])
y=d.y.values
beta,*_=np.linalg.lstsq(X0,y,rcond=None); res=y-X0@beta
print('baseline resid sd %.4f (log units)'%res.std())
lag1=np.corrcoef(res[:-1],res[1:])[0,1]; print('resid lag1 autocorr %.3f'%lag1)
# 8 phase bins (centered: bin0 = new moon, bin4 = full)
bins=np.floor((d.phase.values*8+0.5))%8
for k in range(8): print('bin',k,'n',int((bins==k).sum()),'mean resid %+.4f%%'%(100*res[bins==k].mean()))
fm=d.fullday.values
print('full-moon day mean resid %+.4f%% (n %d), others %+.4f%%'%(100*res[fm].mean(),fm.sum(),100*res[~fm].mean()))
# harmonic amplitude at period P days (t in days)
t=(d.date-d.date.min()).dt.days.values.astype(float)

Q,_=np.linalg.qr(X0)
def resid(x): return x-Q@(Q.T@x)
def fitamp(th):
    Z=np.column_stack([resid(np.cos(th)),resid(np.sin(th))]); bb,*_=np.linalg.lstsq(Z,res,rcond=None); return np.hypot(*bb),bb
A,bb=fitamp(2*np.pi*d.phase.values); print('lunar 1st harmonic amp %.3f%% (peak at phase %.2f)'%(100*A,(np.arctan2(bb[1],bb[0])/2/np.pi)%1))
A2,_=fitamp(4*np.pi*d.phase.values); print('lunar 2nd harmonic amp %.3f%%'%(100*A2))
Ps=np.r_[np.linspace(20,29.0,400),np.linspace(30.1,40,400)]
null=np.array([fitamp(2*np.pi*t/P)[0] for P in Ps]); null2=np.array([fitamp(4*np.pi*t/P)[0] for P in Ps])
for nm,a_,nl in (('1st',A,null),('2nd',A2,null2)):
    print('%s placebo: median %.3f%% 95th %.3f%% max %.3f%%; frac>=lunar %.3f'%(nm,100*np.median(nl),100*np.percentile(nl,95),100*nl.max(),(nl>=a_).mean()))
# also exact-sinusoid period 29.53 (mean synodic) vs ephem phase
print('mean-synodic sinusoid amp %.3f%%'%(100*fitamp(2*np.pi*t/29.530589)[0]))
fm=d.fullday.values.astype(float); z=resid(fm); eff=(z@res)/(z@z)
# placebo for full-moon-day: same indicator shifted by k days (k=3..26)
sh=[]
for k in range(3,27):
    zz=resid(np.roll(fm,k)); sh.append((zz@res)/(zz@zz))
sh=np.array(sh); print('full-moon-day effect %+.3f%%; shifted-indicator placebo sd %.3f%%, range %+.3f..%+.3f%%, frac |shift|>=|eff| %.2f'%(100*eff,100*sh.std(),100*sh.min(),100*sh.max(),(np.abs(sh)>=abs(eff)).mean()))
# yearly split for consistency of full moon effect
for y0,y1 in ((1994,2000),(2001,2007),(2008,2014)):
    w=(d.year>=y0)&(d.year<=y1); print(y0,y1,'fullday diff %+.3f%%'%(100*(res[w&(fm>0)].mean()-res[w&(fm==0)].mean())))
top=np.argsort(null)[-5:]; print('top placebo periods',[(round(Ps[i],2),round(100*null[i],3)) for i in top])
keep=~((Ps>30.0)&(Ps<31.6)); print('excl 30-31.6: n %d 95th %.3f%% frac>=lunar %.3f'%(keep.sum(),100*np.percentile(null[keep],95),(null[keep]>=A).mean()))
# injection: add +1% on full-moon days, re-estimate
y2=res+0.01*fm; print('inject +1.000%% -> est %+.3f%%'%(100*(z@y2)/(z@z)))
