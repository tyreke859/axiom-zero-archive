
import sys, warnings; sys.path.insert(0,"/workspace/axiom-zero/notes/cycle81")
warnings.filterwarnings("ignore")
from load import *
from statsmodels.tsa.arima.model import ARIMA
rng=np.random.default_rng(812)
# annual means
def annual(endyear, cov=True):
    y,t,e,a=build(end=(endyear,11))
    yrs=np.floor(t).astype(int); U=np.unique(yrs)
    Y=np.array([y[yrs==u].mean() for u in U]); E=np.array([e[yrs==u].mean() for u in U]); Aa=np.array([a[yrs==u].mean() for u in U])
    return Y,U+0.5,E,Aa
def ar1cov(phi,s2,n): return s2/(1-phi**2)*phi**np.abs(np.subtract.outer(np.arange(n),np.arange(n)))
def scan(y,X0,t,taus,phi,s2):
    L=linalg.cholesky(ar1cov(phi,s2,len(y)),lower=True); W=lambda M: linalg.solve_triangular(L,M,lower=True)
    yw=W(y); X0w=W(X0); r0=[email redacted](X0w,yw,rcond=None)[0]; ss0=r0@r0; best=(-1,None,None)
    for tau in taus:
        X1=np.column_stack([X0,np.clip(t-tau,0,None)]); X1w=W(X1); b=np.linalg.lstsq(X1w,yw,rcond=None)[0]; r1=yw-X1w@b; ss1=r1@r1
        F=(ss0-ss1)/(ss1/(len(y)-X1.shape[1]))
        if F>best[0]: best=(F,tau,b)
    return best
def fit_ar1(r):
    m=ARIMA(r,order=(1,0,0),trend='n').fit(); return m.params[0],m.params[1]
def run(label,Y,t,cov,taus,nb=1000):
    X0=np.column_stack([np.ones_like(t),t-2000]+cov); b0=np.linalg.lstsq(X0,Y,rcond=None)[0]; phi,s2=fit_ar1(Y-X0@b0)
    F,tau,b=scan(Y,X0,t,taus,phi,s2); n=len(Y); Fs=[]
    for i in range(nb):
        e=rng.normal(0,np.sqrt(s2),n+100); z=np.zeros(n+100)
        for k in range(1,n+100): z[k]=phi*z[k-1]+e[k]
        ys=X0@b0+z[100:]; bb=np.linalg.lstsq(X0,ys,rcond=None)[0]
        p2=fit_ar1(ys-X0@bb); Fs.append(scan(ys,X0,t,taus,*p2)[0])
    Fs=np.array(Fs)
    print(f"{label}: n={n} phi={phi:.2f} sd={np.sqrt(s2):.3f} slope {b0[1]*10:.3f} | best tau {tau-0.5:.0f}: pre {b[1]*10:.3f} post {(b[1]+b[-1])*10:.3f} | supF {F:.2f} p {(np.sum(Fs>=F)+1)/(nb+1):.3f}")
for end in (2022,2023,2025):
    taus=np.arange(1985.5,end-4+0.6,1.0)
    Y,t,E,Aa=annual(end); run(f"annual 1970-{end} no cov",Y,t,[],taus); run(f"annual 1970-{end} ENSO+AOD",Y,t,[E,Aa],taus)
