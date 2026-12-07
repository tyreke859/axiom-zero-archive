import numpy as np, gzip
from scipy.stats import spearmanr
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
u=th(z)/np.pi+1
def movvar(v,B):
    c=np.concatenate([[0],np.cumsum(v)]); m=(c[B:]-c[:-B])/B
    return np.var(m)/(np.var(v)/B)
W=90000; starts=list(range(10000,2001000-W,W))
rows=[]
for i0 in starts:
    s=np.diff(u[i0:i0+W+1]); tm=np.median(z[i0:i0+W]); rho=np.log(tm/(2*np.pi))/(2*np.pi); Lm=np.log(tm/(2*np.pi))/(2*np.pi*np.log(2))
    rows.append((tm,rho,Lm,s))
rhos=np.array([r[1] for r in rows]); rref=np.median(rhos); L=np.array([r[2] for r in rows])
for Bref in (300,1000,3000):
    fixed=np.array([movvar(r[3]**2,Bref) for r in rows])
    Bt=[int(round(Bref*r[1]/rref)) for r in rows]
    tun=np.array([movvar(r[3]**2,b) for r,b in zip(rows,Bt)])
    # also B*ratio (variance of block sum relative to iid) at fixed t-blocks
    print(f"Bref {Bref}: B range {min(Bt)}-{max(Bt)} | fixed-B ratio {fixed[0]:.4f}->{fixed[-1]:.4f} spearman {spearmanr(L,fixed)[0]:+.2f} | fixed-t ratio {tun[0]:.4f}->{tun[-1]:.4f} spearman {spearmanr(L,tun)[0]:+.2f} | fixed-t B*ratio spearman {spearmanr(L,tun*np.array(Bt))[0]:+.2f}")
# local B-dependence of ratio, to see what B rescale would be needed to collapse
r0=rows[0][3]; r1=rows[-1][3]
for B in (500,1000,1360,2000,4000):
    print(f"  B {B}: low-window ratio {movvar(r0**2,B):.4f}  high-window {movvar(r1**2,B):.4f}")
