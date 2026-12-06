
# H30.2: trend significance under (i) AMO covariate with Newey-West SE, (ii) moving-block bootstrap null
import numpy as np, json, statsmodels.api as sm
rng=np.random.default_rng(77)
S=json.load(open('storms2.json'))
amo={}
for line in open('amo.txt').read().splitlines()[1:]:
    p=line.split()
    if len(p)==13 and p[0].isdigit():
        v=[float(x) for x in p[1:]]
        if min(v[7:10])>-90: amo[int(p[0])]=np.mean(v[7:10])   # Aug-Oct
# VK11-adjusted hurricanes (as E114)
L=open('hurdat2.txt').read().splitlines(); hu={};i=0
while i<len(L):
    h=[x.strip() for x in L[i].split(',')]; n=int(h[2]); yr=int(h[0][-4:])
    recs=[[x.strip() for x in r.split(',')] for r in L[i+1:i+1+n]]
    if any(r[3]=='HU' and int(r[6])>=64 for r in recs): hu[yr]=hu.get(yr,0)+1
    i+=1+n
vk={}
for line in open('vk11.txt'):
    p=line.split()
    if len(p)==3 and p[0].isdigit(): vk[int(p[0])]=float(p[1])-int(p[2])
cats={'long_all':lambda s:s['dur']>2,'long_TSonly':lambda s:s['dur']>2 and s['vmax']<64,
      'long_HU':lambda s:s['dur']>2 and s['vmax']>=64,'short_all':lambda s:s['dur']<=2}
def ser(k,yrs):
    if k=='HU_raw': return np.array([hu.get(y,0) for y in yrs],float)
    if k=='HU_VK11adj': return np.array([hu.get(y,0)+(vk.get(y,0) if y<=1965 else 0) for y in yrs],float)
    return np.array([sum(1 for s in S if s['yr']==y and cats[k](s)) for y in yrs],float)
def mbb_p(y,x,B=4000,bl=20):
    X=sm.add_constant(x); b=sm.OLS(y,X).fit().params[1]
    r=y-y.mean()  # null: no trend, keep low-frequency structure of the whole series (conservative: trend itself inflates variance)
    r2=y-sm.OLS(y,X).fit().fittedvalues  # alternative: detrended residuals
    out=[]
    for rr in (r,r2):
        n=len(rr); bs=[]
        for _ in range(B):
            idx=np.concatenate([np.arange(s,s+bl)%n for s in rng.integers(0,n,n//bl+1)])[:n]
            bs.append(sm.OLS(rr[idx],X).fit().params[1])
        out.append(np.mean(np.abs(bs)>=abs(b)))
    return out
print('AMO ASO years',min(amo),max(amo))
for k in ['long_all','long_TSonly','long_HU','short_all','HU_raw','HU_VK11adj']:
    for lo,hi in ((1878,2022),(1900,2022)):
        yrs=np.arange(lo,hi+1); y=ser(k,yrs); t=(yrs-yrs.mean())/100; a=np.array([amo[v] for v in yrs])
        m0=sm.OLS(y,sm.add_constant(t)).fit(cov_type='HAC',cov_kwds={'maxlags':10})
        m1=sm.OLS(y,sm.add_constant(np.column_stack([t,a]))).fit(cov_type='HAC',cov_kwds={'maxlags':10})
        p_raw,p_det=mbb_p(y,t)
        print(f'{k:11s} {lo}-{hi}: trend {m0.params[1]:+.2f} (NW10 p {m0.pvalues[1]:.3f}; MBB20 p {p_det:.3f} [demeaned-null {p_raw:.3f}]) | +AMO: trend {m1.params[1]:+.2f} (p {m1.pvalues[1]:.3f}), AMO coef {m1.params[2]:+.2f}/K (p {m1.pvalues[2]:.3f})')
