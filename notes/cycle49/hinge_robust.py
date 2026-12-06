
import numpy as np
T0,V0=np.load('/workspace/axiom-zero/notes/cycle48/merged.npy')
s=(T0>=1993)&(T0<2025.2); T0=T0[s]; V0=V0[s]
seas=['DJF','JFM','FMA','MAM','AMJ','MJJ','JJA','JAS','ASO','SON','OND','NDJ']
ot=[];ov=[]
for l in open('/workspace/axiom-zero/notes/cycle44/oni.txt').read().split('\n')[1:]:
    p=l.split()
    if len(p)==4: ot.append(int(p[1])+(seas.index(p[0])+1.5)/12 - 1/12*0); ov.append(float(p[3]))
# center month of DJF is Jan -> yr + 0.5/12 ; index i center month = i (0=Jan) -> yr+(i+0.5)/12
ot=np.array([int(l.split()[1])+(seas.index(l.split()[0])+0.5)/12 for l in open('/workspace/axiom-zero/notes/cycle44/oni.txt').read().split('\n')[1:] if len(l.split())==4])
ov=np.array(ov)
rng=np.random.default_rng(2)
knots=np.arange(1998.0,2020.01,0.25)
def analyse(T,V,extra=None,label='',M=2000):
    n=len(T); x=T-T.mean()
    E=[] if extra is None else [extra]
    Xq=np.vstack([np.ones(n),x,x**2]+E).T
    Hs=[np.vstack([np.ones(n),x,np.maximum(T-k,0)]+E).T for k in knots]
    Pq=[email redacted](Xq); Ph=[[email redacted](X) for X in Hs]
    def st(Y):
        rq=((Y-Pq@Y)**2).sum(0); rh=np.array([((Y-P@Y)**2).sum(0) for P in Ph])
        return rq,rh.min(0),knots[rh.argmin(0)]
    rq,rh,kb=st(V); ratio=rh/rq
    cq=np.linalg.lstsq(Xq,V,rcond=None)[0]; fit=Xq@cq; r=V-fit
    F=np.fft.rfft(r); nul=np.empty((n,M))
    for m in range(M):
        ph=np.exp(1j*rng.uniform(0,2*np.pi,len(F))); ph[0]=1
        if n%2==0: ph[-1]=1
        nul[:,m]=np.fft.irfft(F*ph,n)
    a,b,k=st(fit[:,None]+nul); rt=b/a
    print(f'{label:34s} accel {2*cq[2]:.4f} ratio {ratio:.3f} knot {kb:.2f}  null5% {np.quantile(rt,0.05):.3f}  p={(rt<=ratio).mean():.4f}' + ('' if extra is None else f'  enso coef {cq[3]:.2f} mm/K'))
analyse(T0,V0,label='baseline')
for d in [-1.0,1.0,1.5]:
    V=V0-d*np.minimum(T0-1999.1,0)*(-1)*(-1)
    V=V0.copy(); m=T0<1999.1; V[m]=V0[m]-d*(T0[m]-1999.1)
    analyse(T0,V,label=f'TOPEX-A drift d={d:+.1f}')
for lag in [0,3,6]:
    on=np.interp(T0-lag/12,ot,ov)
    analyse(T0,V0,extra=on,label=f'ONI regressor lag {lag} mo')
m=~((T0>=2010.0)&(T0<2012.5))
analyse(T0[m],V0[m],label='exclude 2010.0-2012.5')
m=T0<2023.0
analyse(T0[m],V0[m],label='end 2023.0 (pre El Nino 23/24)')
m=T0>=1999.1
analyse(T0[m],V0[m],label='start 1999.1 (no TOPEX-A)')
