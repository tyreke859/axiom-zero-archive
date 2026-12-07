import numpy as np, gzip
from scipy.stats import spearmanr
from sv import primepowers
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1; dl=u-np.arange(1,len(z)+1)
def movvar(v,B):
    c=np.concatenate([[0],np.cumsum(v)]); m=(c[B:]-c[:-B])/B
    return np.var(m)/(np.var(v)/B)
pp=primepowers(100)
W=90000; starts=list(range(10000,2001000-W,W)); R=[]
for i0 in starts:
    zz=z[i0:i0+W+1]; d=dl[i0:i0+W+1]
    M=(np.sin(np.outer(zz,pp[:,0]))*pp[:,1]).sum(1)/np.pi
    s=1+np.diff(d); s2=1+np.diff(d-M); Lm=np.log(np.median(zz)/(2*np.pi))/(2*np.pi*np.log(2))
    R.append((Lm,movvar(s**2,1000),movvar(s2**2,1000),movvar(s**2,100),movvar(s2**2,100),np.var(s),np.var(s2)))
R=np.array(R); hi=R[:,0]>2.6
for j,lab in ((1,'s^2@1000 original'),(2,'s^2@1000 small-primes removed'),(3,'s^2@100 original'),(4,'s^2@100 removed')):
    print(f"{lab:32s} w1 {R[0,j]:.4f} hi-mean {R[hi,j].mean():.4f} diff {R[hi,j].mean()-R[0,j]:+.4f} spearman {spearmanr(R[:,0],R[:,j])[0]:+.2f}")
print('var(s) w1 %.4f -> %.4f removed; high-mean %.4f -> %.4f'%(R[0,5],R[0,6],R[hi,5].mean(),R[hi,6].mean()))
