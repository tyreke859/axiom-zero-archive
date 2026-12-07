import sys; sys.path.insert(0,'/workspace/axiom-zero/notes/cycle86')
import numpy as np
from sv import z, dl, haarF, primepowers, W, I0
S=np.arange(2,61,2); thr=-0.40
def sstar(x,rho):
    F=haarF(x-x.mean(),S); ls=np.diff(np.log(F))/np.diff(np.log(S)); mid=np.sqrt(S[1:]*S[:-1])
    k=np.where(ls<thr)[0]
    if len(k)==0: return np.nan
    k=k[0]; return np.exp(np.interp(thr,[ls[k],ls[k-1]],[np.log(mid[k]),np.log(mid[k-1])]))/rho
def model(zz,pp):
    M=np.zeros(len(zz))
    for j in range(0,len(pp),200):
        b=pp[j:j+200]; M+=(np.sin(np.outer(zz,b[:,0]))*b[:,1]).sum(1)
    return M/np.pi
P100=primepowers(100); P4=primepowers(1e4)
extra=np.linspace(I0[0],I0[1],8).astype(int)[1:-1]
starts=sorted(set(list(I0)+list(extra)))
print('window_start  t_median  s*_t zeros  s*_t M100  s*_t M1e4')
rows=[]
for i0 in starts:
    zz=z[i0:i0+W]; tm=np.median(zz); rho=np.log(tm/(2*np.pi))/(2*np.pi)
    sz=sstar(dl[i0:i0+W],rho); sm=sstar(model(zz,P100),rho)
    s4=sstar(model(zz,P4),rho) if i0 in (I0[0],I0[-1],extra[0],I0[1]) else np.nan
    rows.append((i0,tm,sz,sm,s4)); print(f'{i0:9d} {tm:10.0f} {sz:9.3f} {sm:9.3f} {s4:9.3f}',flush=True)
r=np.array(rows)
from scipy.stats import spearmanr
first8=r[:8]; print('Spearman s*_t zeros vs log t, first 8 windows:', round(spearmanr(np.log(first8[:,1]),first8[:,2])[0],3))
print('ratio w1/w12 zeros', round(r[0,2]/r[-1,2],3), 'M100', round(r[0,3]/r[-1,3],3), 'M1e4', round(r[0,4]/r[-1,4],3))
