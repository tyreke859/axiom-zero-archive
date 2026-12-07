import sys; sys.path.insert(0,'/workspace/axiom-zero/notes/cycle86'); sys.path.insert(0,'.')
import numpy as np
exec(open('ls3.py').read().split("P100=primepowers")[0])
P100=primepowers(100)
def sstar_grid(x,rho_samples_per_t,Sg):
    F=haarF(x-x.mean(),Sg); ls=np.diff(np.log(F))/np.diff(np.log(Sg)); mid=np.sqrt(Sg[1:]*Sg[:-1])
    k=np.where(ls<thr)[0][0]; return np.exp(np.interp(thr,[ls[k],ls[k-1]],[np.log(mid[k]),np.log(mid[k-1])]))/rho_samples_per_t
for i0 in (I0[0],355645,I0[-1]):
    zz=z[i0:i0+W]; tm=np.median(zz); rho=np.log(tm/(2*np.pi))/(2*np.pi)
    tu=np.linspace(zz[0],zz[-1],W)            # uniform, same density
    a=sstar(model(tu,P100),rho)
    m=4; tu4=np.linspace(zz[0],zz[-1],m*W)    # 4x oversampled, fine window grid
    b=sstar_grid(model(tu4,P100),m*rho,np.arange(2,241,2))
    print(f't~{tm:.0f}: M100 uniform-sampled s*_t {a:.3f}; 4x-oversampled fine-grid {b:.3f}',flush=True)
