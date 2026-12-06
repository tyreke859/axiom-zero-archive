import json, numpy as np
from scipy import stats
S=json.load(open('../cycle77/storms2.json'))
yrs=np.arange(1966,2026)
a=np.array([sum(1 for s in S if s['yr']==y and 2<s['dur']<=3) for y in yrs],float)
b=np.array([sum(1 for s in S if s['yr']==y and s['dur']>2) for y in yrs],float)
# share of >2d storms that are 2-3 d, by era
for lo,hi in ((1966,1989),(1990,2004),(1995,2004),(2005,2025)):
    m=(yrs>=lo)&(yrs<=hi); print(lo,hi,'share(2,3]/>2d = %.3f (n>2d %d)'%(a[m].sum()/b[m].sum(),b[m].sum()))
# binomial-logistic trend in share 1966-2025
from statsmodels.api import GLM, families, add_constant
X=add_constant((yrs-2000)/100.)
g=GLM(np.c_[a,b-a],X,family=families.Binomial()).fit(scale='X2')
print('logit share trend per century %.2f se %.2f p %.3f'%(g.params[1],g.bse[1],g.pvalues[1]))
# active-era comparison 1995-2004 vs 2005-25
bins=[0,1,2,3,4,6,10,100]
def M(lo,hi):
    n=hi-lo+1; d=np.array([s['dur'] for s in S if lo<=s['yr']<=hi]); return np.histogram(d,bins=bins)[0]/n, d
ma,da=M(1995,2004); mb,db=M(2005,2025)
print('1995-2004 vs 2005-25 per yr:', ' '.join(f'{x:.2f}->{y:.2f}' for x,y in zip(ma,mb)))
print('KS >2d durations 1966-2004 vs 2005-25:', stats.ks_2samp([s['dur'] for s in S if 1966<=s['yr']<=2004 and s['dur']>2],[s['dur'] for s in S if s['yr']>=2005 and s['dur']>2]))
