
exec(open('s5_hail.py').read().split("eras=")[0])
import numpy as np
eras=[(y,y) for y in range(1980,2000)]


acc=collections.defaultdict(lambda: np.zeros(8))
for k,L in g.items():
    if len(L)<2: continue
    A=np.array(L); y=int(A[0,0])
    if not 1980<=y<2000: continue
    t=A[:,1]; D=hav(A[:,2][:,None],A[:,3][:,None],A[:,2][None,:],A[:,3][None,:])
    iu=np.triu_indices(len(L),1); d=D[iu]; dt=np.abs(t[:,None]-t[None,:])[iu]
    f15=np.mean(dt<15); f30=np.mean((dt>=15)&(dt<30)); near=d<16
    acc[y]+=np.array([np.sum(near&(dt<15)),near.sum()*f15,np.sum(near&(dt>=15)&(dt<30)),near.sum()*f30,0,0,0,len(L)])
for y in sorted(acc):
    a=acc[y]; print(y,f'core {a[0]:.0f}/{a[1]:.1f}={a[0]/a[1]:.2f} ctl {a[2]/a[3]:.2f} core/ctl {(a[0]/a[1])/(a[2]/a[3]):.2f}')
