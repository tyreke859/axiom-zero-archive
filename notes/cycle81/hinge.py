
import sys, warnings; sys.path.insert(0,"/workspace/axiom-zero/notes/cycle81")
warnings.filterwarnings("ignore")
from load import *
from statsmodels.tsa.arima.model import ARIMA
rng=np.random.default_rng(81)
def arma_cov(phi,th,s2,n):
    g0=s2*(1+2*phi*th+th**2)/(1-phi**2); g1=s2*(1+phi*th)*(phi+th)/(1-phi**2)
    g=np.empty(n); g[0]=g0; g[1:]=g1*phi**np.arange(n-1)
    return linalg.toeplitz(g)
def fit_arma(res):
    m=ARIMA(res,order=(1,0,1),trend='n').fit(method='innovations_mle')
    return m.params[0],m.params[1],m.params[2]
def scan(y,X0,t,taus,phi,th,s2):
    L=linalg.cholesky(arma_cov(phi,th,s2,len(y)),lower=True)
    W=lambda M: linalg.solve_triangular(L,M,lower=True)
    yw=W(y); X0w=W(X0)
    r0=[email redacted](X0w,yw,rcond=None)[0]; ss0=r0@r0
    best=(-1,None,None)
    for tau in taus:
        h=np.clip(t-tau,0,None)
        X1=np.column_stack([X0,h]); X1w=W(X1)
        b=np.linalg.lstsq(X1w,yw,rcond=None)[0]; r1=yw-X1w@b; ss1=r1@r1
        F=(ss0-ss1)/(ss1/(len(y)-X1.shape[1]))
        if F>best[0]: best=(F,tau,b)
    return best
def run(label,y,t,cov,taus,nb=300):
    X0=np.column_stack([np.ones_like(t),t-2000]+cov)
    b0=np.linalg.lstsq(X0,y,rcond=None)[0]; res=y-X0@b0
    phi,th,s2=fit_arma(res)
    F,tau,b=scan(y,X0,t,taus,phi,th,s2)
    # fixed-tau F at 2010 (pre-chosen comparison, not searched)
    F10,_,b10=scan(y,X0,t,[2010.0],phi,th,s2)
    cnt=0; cnt10=0; Fs=[]
    n=len(y)
    for i in range(nb):
        # simulate ARMA(1,1)
        e=rng.normal(0,np.sqrt(s2),n+200); z=np.zeros(n+200)
        for k in range(1,n+200): z[k]=phi*z[k-1]+e[k]+th*e[k-1]
        ysim=X0@b0+z[200:]
        bb=np.linalg.lstsq(X0,ysim,rcond=None)[0]
        try: p2=fit_arma(ysim-X0@bb)
        except Exception: p2=(phi,th,s2)
        Fb,_,_=scan(ysim,X0,t,taus,*p2); Fs.append(Fb)
        Fb10,_,_=scan(ysim,X0,t,[2010.0],*p2)
        cnt+=Fb>=F; cnt10+=Fb10>=F10
    print(f"{label}: n={n} phi={phi:.3f} th={th:.3f} sd={np.sqrt(s2):.3f} | base slope {b0[1]*10:.3f} C/dec | best tau {tau:.1f}: pre {b[1]*10:.3f}, post {(b[1]+b[-1])*10:.3f} C/dec, supF {F:.2f}, boot p {(cnt+1)/(nb+1):.3f} (95th pct F {np.percentile(Fs,95):.2f}) | tau=2010 fixed: post {(b10[1]+b10[-1])*10:.3f}, F {F10:.2f}, boot p {(cnt10+1)/(nb+1):.3f}")
    return b0
mode=sys.argv[1]
taus=np.arange(1985,2020.01,1.0)
if mode=="monthly":
    for dn in (False,True):
        y,t,e,a=build(detrend_nino=dn)
        run(f"monthly 1970-2026.10 ENSO+AOD (nino detrended={dn})",y,t,[e,a],taus)
    y,t,e,a=build()
    run("monthly 1970-2026.10 no covariates",y,t,[],taus)
    m=t<2024.0
    run("monthly 1970-2023 ENSO+AOD (Beaulieu end)",y[m],t[m],[e[m],a[m]],np.arange(1985,2017.01,1.0))
