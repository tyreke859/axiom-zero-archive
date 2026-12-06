
import numpy as np, pandas as pd
exec(open('/workspace/axiom-zero/notes/cycle11/subset_h0.py').read().split("rng=np.random")[0])
print(cal[['sn','m_b_corr_err_DIAG','m_b_corr_err_RAW','m_b_corr_err_VPEC']].head(6))
cal['w']=1/cal.m_b_corr_err_RAW**2
g=cal.groupby('sn').apply(lambda x: pd.Series({'M':(x.w*x.M).sum()/x.w.sum(),'e':x.w.sum()**-0.5,'mu':x.CEPH_DIST.iloc[0],'emu':x.CEPH_DIST_ERR.iloc[0] if 'CEPH_DIST_ERR' in x else np.nan}))
g['et']=np.sqrt(g.e**2+np.nan_to_num(g.emu)**2+0.1**2)
cchp=['2011fe','2012fr','2015F','2011by','2007sr','2012cg','1981B','1990N','2013aa','2017cbv','2013dy']
def ivw(s): w=1/s.et**2; return (w*s.M).sum()/w.sum()
near=g.mu<=31.81
print('cols with DIST:',[c for c in cal.columns if 'DIST' in c or 'CEPH' in c])
print('full ivw H0 %.2f cchp %.2f near %.2f far %.2f'%(H0(ivw(g)),H0(ivw(g.loc[cchp])),H0(ivw(g[near])),H0(ivw(g[~near]))))
X=g.mu.values;Y=g.M.values;W=1/g.et.values**2
A=np.vstack([np.ones_like(X),X-X.mean()]).T; C=np.linalg.inv(A.T@(A*W[:,None])); b=C@(A.T@(W*Y))
print('WLS slope M vs mu %.4f +- %.4f'%(b[1],np.sqrt(C[1,1])), 'median et near %.3f far %.3f'%(g[near].et.median(),g[~near].et.median()))

