
import numpy as np, pandas as pd
exec(open('/workspace/axiom-zero/notes/cycle11/subset_h0.py').read().split("rng=np.random")[0])
mx=31.81; near=sn.host_mu<=mx+1e-9
hn,hf_=H0(sn[near].M.mean()),H0(sn[~near].M.mean())
dM=sn[near].M.mean()-sn[~near].M.mean()
rng=np.random.default_rng(5); M=sn.M.values; nn=near.sum()
perm=np.array([ (lambda p: M[p[:nn]].mean()-M[p[nn:]].mean())(rng.permutation(len(M))) for _ in range(100000)])
print('near n',nn,'H0 %.2f far n %d H0 %.2f dM %.3f perm two-sided p %.3f'%(hn,len(M)-nn,hf_,dM,np.mean(np.abs(perm)>=abs(dM))))
# per-SN M scatter and error-weighted version using per-SN mean error
e=cal.groupby('sn').m_b_corr_err_DIAG.min()
sn['e']=e
for nm,sub in [('near',sn[near]),('far',sn[~near])]:
  w=1/sub.e**2; print(nm,'ivw H0 %.2f'%H0((w*sub.M).sum()/w.sum()), 'median err %.3f'%sub.e.median(), 'sd M %.3f'%sub.M.std())
# scan of the cut
for cut in [30.9,31.5,31.7,31.9,32.1,32.5]:
  a=sn[sn.host_mu<=cut]; b=sn[sn.host_mu>cut]
  pm=np.array([ (lambda p: M[p[:len(a)]].mean()-M[p[len(a):]].mean())(rng.permutation(len(M))) for _ in range(20000)])
  d=a.M.mean()-b.M.mean(); print('cut',cut,len(a),'H0near %.2f far %.2f p %.3f'%(H0(a.M.mean()),H0(b.M.mean()),np.mean(np.abs(pm)>=abs(d))))

