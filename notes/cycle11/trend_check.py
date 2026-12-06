# Check Freedman+2025 App. B claim: 3-sigma trend of SH0ES calibrator M_B with distance modulus (R22 data).
import numpy as np, pandas as pd, statsmodels.api as sm
from scipy import odr
d=pd.read_csv('pplus.dat',sep=r'\s+'); cal=d[d.IS_CALIBRATOR==1].copy()
cal['sn']=cal.CID.str.replace('_ANU','').str.replace('_comb','')
cal['M']=cal.m_b_corr-cal.CEPH_DIST; cal['e']=cal.m_b_corr_err_DIAG
out={}
# rows, WLS with diag errors (note: diag errs include calibrator distance err? check scale)
X=sm.add_constant(cal.CEPH_DIST); r=sm.WLS(cal.M,X,weights=1/cal.e**2).fit(); out['rows_WLS']=(r.params.iloc[1],r.bse.iloc[1],len(cal))
r=sm.OLS(cal.M,X).fit(); out['rows_OLS']=(r.params.iloc[1],r.bse.iloc[1])
g=cal.groupby('sn').agg(M=('M','mean'),mu=('CEPH_DIST','first'),e=('e','mean'))
X=sm.add_constant(g.mu); r=sm.OLS(g.M,X).fit(); out['sn_OLS']=(r.params.iloc[1],r.bse.iloc[1],len(g))
r=sm.WLS(g.M,X,weights=1/g.e**2).fit(); out['sn_WLS']=(r.params.iloc[1],r.bse.iloc[1])
# ODR: y=M (err e), x=mu (err ~0.05 nominal guess)
for sx in [0.03,0.06]:
    o=odr.ODR(odr.RealData(g.mu,g.M,sx=np.full(len(g),sx),sy=g.e),odr.unilinear,beta0=[0,-19.3]).run()
    out[f'sn_ODR_sx{sx}']=(o.beta[0],o.sd_beta[0])
print('median diag err rows',cal.e.median())
for k,v in out.items(): print(k,np.round(v,4), 'z=%.2f'%(v[0]/v[1]))
