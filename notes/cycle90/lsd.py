# LS-D (post hoc, prediction written in prereg.md addendum before running): zeros' R2 overshoot >1 near x~0.95 vs height
import numpy as np, gzip
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
u=z/(2*np.pi)*np.log(z/(2*np.pi*np.e))+7/8
Q=4; n=len(u); L=1.57314
for q in range(Q):
    sl=slice(q*n//Q,(q+1)*n//Q); uu=u[sl]; T=np.median(z[sl])
    x=np.concatenate([(uu[k:]-uu[:-k]) for k in range(1,8)]); x=x[x<3]
    def R(a,b): return np.sum((x>=a)&(x<b))/(len(uu)*(b-a))
    Neff=np.log(T/(2*np.pi))/np.sqrt(12*L)
    yy=np.linspace(0.9,1.0,1001); cue=(1-(np.sin(np.pi*yy)/(Neff*np.sin(np.pi*yy/Neff)))**2).mean()
    se=np.sqrt(R(0.9,1.0)*len(uu)*0.1)/(len(uu)*0.1)
    print(f'Q{q} median t {T:.0f}: R2[0.9,1.0) {R(0.9,1.0):.4f} +- {se:.4f} (Poisson se, approx)  R2[1.8,1.9) {R(1.8,1.9):.4f}  R2[1.3,1.4) {R(1.3,1.4):.4f}  core[0,0.5) {R(0,0.5):.4f}  CUE_Neff({Neff:.2f}) [0.9,1.0) {cue:.4f}',flush=True)
