# H3.2 quick test: does plain orthogonal regression (equal x/y weights) inflate the M_B-vs-mu slope?
import numpy as np, pandas as pd, warnings; warnings.filterwarnings('ignore')
from scipy import odr
d=pd.read_csv('pplus.dat',sep=r'\s+'); cal=d[d.IS_CALIBRATOR==1].copy()
cal['sn']=cal.CID.str.replace('_ANU','').str.replace('_comb',''); cal['M']=cal.m_b_corr-cal.CEPH_DIST
g=cal.groupby('sn').agg(M=('M','mean'),mu=('CEPH_DIST','first'))
for name,df in [('per_SN',g),('per_row',cal.rename(columns={'CEPH_DIST':'mu'}))]:
    o=odr.ODR(odr.Data(df.mu,df.M),odr.unilinear,beta0=[0,-19.3]).run()
    print(name,'orthogonal slope %.4f +- %.4f  n=%d'%(o.beta[0],o.sd_beta[0],len(df)))
