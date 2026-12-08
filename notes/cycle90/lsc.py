# LS-C zeros core/shell (prereg.md)
import numpy as np, gzip
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
def N(t): return t/(2*np.pi)*np.log(t/(2*np.pi*np.e))+7/8
u=N(z); x=[]
K=12
for k in range(1,K+1):
    s=u[k:]-u[:-k]; x.append(s[s<3])
x=np.concatenate(x)
# density of separations per unit x per zero (uniform Poisson = 1)
for lo,hi in ((0,0.5),(1.0,2.0),(0.5,1.0),(1.0,1.5),(1.5,2.0),(2.0,3.0)):
    print(f'R2 mean on [{lo},{hi}): {np.sum((x>=lo)&(x<hi))/(len(u)*(hi-lo)):.4f}')
# GUE reference
g=lambda y: 1-(np.sinc(y))**2
for lo,hi in ((0,0.5),(1.0,2.0)):
    yy=np.linspace(lo,hi,20001); print(f'GUE mean on [{lo},{hi}): {g(yy).mean():.4f}')
h,e=np.histogram(x,bins=np.arange(0,3.0001,0.1)); 
print('max binned R2 (0.1 bins):',(h/(len(u)*0.1)).max().round(4),'at',e[np.argmax(h)])
