
import numpy as np
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
from scipy.stats import norm
T=trend_seas(31); R=A-T; sd=R.std(0)
x=np.linspace(-8,8,1601)
m=(Y>=1990); m2=(Y>=2016)
tot_h=np.zeros(N); tot_l=np.zeros(N)
for j in range(365):
    mu=T[:,j]/sd[j]
    # cumulative product of CDFs
    lc=np.zeros_like(x); ll=np.zeros_like(x)
    for i in range(N):
        pdf=norm.pdf(x-mu[i])
        tot_h[i]+=np.trapezoid(pdf*np.exp(lc),x); tot_l[i]+=np.trapezoid(pdf*np.exp(ll),x)
        lc+=norm.logcdf(x-mu[i]); ll+=norm.logsf(x-mu[i])
print('Gaussian+seasonal MA31 drift: 1990-25 hi %.1f lo %.1f ; 2016-25 hi %.1f lo %.1f ; iid exp %.1f / %.1f'%(tot_h[m].sum(),tot_l[m].sum(),tot_h[m2].sum(),tot_l[m2].sum(),(365/np.arange(1,N+1))[m].sum(),(365/np.arange(1,N+1))[m2].sum()))
print('trend slope 1990-2025 (deg/decade, annual):', np.polyfit(Y[m],A.mean(1)[m],1)[0]*10, ' median daily sd', np.median(sd))

