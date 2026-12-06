
import numpy as np
exec(open('drift_null.py').read().split('m=(Y>=1990)')[0])
from scipy.stats import rankdata
rng=np.random.default_rng(632)
m=(Y>=1990)
T=trend_seas(31); R=A-T; sd=R.std(0)
RK=np.column_stack([rankdata(R[:,j],method='ordinal')-1 for j in range(365)]).astype(int)
def setmean(G,K=40):
    return np.mean([recs(clim+T+G[rng.permutation(N)],1)[m].sum() for _ in range(K)])
for mode in ['shared','monthly','percolumn']:
    vals=[]
    for s in range(16):
        if mode=='shared':
            q=np.sort(rng.standard_normal(N)); Q=np.repeat(q[:,None],365,1)
        elif mode=='monthly':
            qs={mm:np.sort(rng.standard_normal(N)) for mm in range(1,13)}; Q=np.column_stack([qs[mon[j]] for j in range(365)])
        else:
            Q=np.sort(rng.standard_normal((N,365)),0)
        G=np.take_along_axis(Q,RK,0); G=(G-G.mean(0))/G.std(0)*sd
        vals.append(setmean(G))
    vals=np.array(vals)
    print('%-10s Gaussian random sets, rank copula: across-set mean %.1f sd %.1f min %.1f max %.1f'%(mode,vals.mean(),vals.std(),vals.min(),vals.max()))

