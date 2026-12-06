
import numpy as np, re
from scipy.interpolate import BSpline
def load(fn):
    t=open(fn,encoding='latin-1').read().split('\n')
    v=[float(x.replace('D','E')) for x in re.findall(r'[-+]?\d*\.?\d+(?:[EeDd][-+]?\d+)?', '\n'.join(t[1:]))]
    lmax,nspl=int(v[0]),int(v[2]); knots=np.array(v[3:3+nspl+4]); c=np.array(v[3+nspl+4:])
    n=lmax*(lmax+2)
    if len(c)==2*nspl*n: c=c[:nspl*n]
    assert len(c)==nspl*n,(fn,len(c),nspl*n)
    c=c.reshape(nspl,n)
    rng=[float(x) for x in t[0].split()[:2]]
    return BSpline(knots,c[:,:3],3,extrapolate=False), rng
K=1e7*(6371.2e3)**3*1e-9/1e22   # nT -> 1e22 A m^2
out={}
for fn in ['gufm1','CALS10k.2','ARCH10k.1','HFM.OL1.A1']:
    s,rng=load(fn)
    t=np.arange(rng[0],rng[1]+0.1,1.0)
    g=s(t); M=K*np.sqrt((g**2).sum(1))
    dg=s.derivative()(t); dM=K*(g*dg).sum(1)/np.sqrt((g**2).sum(1))
    rate=100*dM/M  # %/century instantaneous
    out[fn]=(t,M,rate,g)
    print(fn,rng,'g10(1990)=%.1f'%s(np.array([1990.]))[0,0] if rng[1]>=1990 else '', 'M1900=%.3f'%M[t==1900][0] if (t==1900).any() else '')
np.save('series.npy',{k:(v[0],v[1],v[2]) for k,v in out.items()},allow_pickle=True)
for fn,(t,M,rate,g) in out.items():
    for lo,hi,lab in [(t[0],1590,'pre-1590'),(1590,1840,'1590-1840'),(1840,1990,'1840-1990')]:
        m=(t>=max(lo,t[0]))&(t<hi)
        if m.sum()<10: continue
        r=rate[m]
        # finite 100-yr change
        idx=np.where(m)[0]; idx=idx[idx+100<len(t)]
        d100=100*(M[idx+100]/M[idx]-1)
        print(f"{fn:11s} {lab:10s} inst rate min {r.min():6.2f} med {np.median(r):6.2f} max {r.max():6.2f} | frac(inst<=-5) {np.mean(r<=-5):.3f} frac(<=-6.3) {np.mean(r<=-6.3):.3f} | 100yr chg min {d100.min():6.2f} frac<=-5 {np.mean(d100<=-5):.3f} frac<=-7.6 {np.mean(d100<=-7.6):.3f}")
