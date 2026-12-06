# How much does the sample's mass distribution set the exponent? Binned fits (Savage-style) and reweighting.
import numpy as np, pandas as pd, statsmodels.api as sm
m=pd.read_csv('bas_mammals_used.csv'); x=np.log10(m.M.values); y=np.log10(m.W.values)
def slope(x,y,w=None):
    X=sm.add_constant(x); r=(sm.WLS(y,X,weights=w) if w is not None else sm.OLS(y,X)).fit(); return r.params[1],r.bse[1]
print('species per log10-mass decade:',np.histogram(x,bins=np.arange(0,6.5,1))[0])
# Savage et al. 2004-style: bin log mass, average within bins, OLS on bin means
for width in [0.1,0.2,0.25,0.5]:
    edges=np.arange(np.floor(x.min()),x.max()+width,width); idx=np.digitize(x,edges)
    bx=[];by=[]
    for k in np.unique(idx):
        s=idx==k; bx.append(x[s].mean()); by.append(y[s].mean())
    b,se=slope(np.array(bx),np.array(by)); print(f'binned width {width}: nbins {len(bx)} slope {b:.4f} ± {se:.4f}')
# inverse-density weighting so each 0.5-decade band has equal total weight
edges=np.arange(0,6.01,0.5); idx=np.digitize(x,edges); cnt=np.bincount(idx); w=1/cnt[idx]
b,se=slope(x,y,w); print(f'equal-weight-per-0.5-decade WLS slope {b:.4f}')
# truncation experiments: lower/upper mass cutoffs
for lo,hi in [(0,3),(0,4),(1,5.7),(2,5.7),(3,5.7),(0,5.7)]:
    s=(x>=lo)&(x<=hi); b,se=slope(x[s],y[s]); print(f'mass 10^{lo}-10^{hi} g: n={s.sum()} slope {b:.3f} ± {se:.3f}')
