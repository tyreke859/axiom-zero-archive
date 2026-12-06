
import numpy as np, warnings
warnings.filterwarnings("ignore")
exec(open("/workspace/axiom-zero/notes/cycle82/lr_longmem.py").read().split("nrep=200")[0].split("print(\"observed")[0])
obs=LR(Y,'ar1')
# profile ML of AR1 phi under linear model
for phi in (0.47,0.6,0.7,0.8):
    print(f"linear AR1 phi {phi}: conc ML {conc_ml(X0,R_ar1(phi),Y):.2f}")
for phi in (0.6,0.7,0.8):
    R=R_ar1(phi); Lc=np.linalg.cholesky(R); Xw=np.linalg.solve(Lc,X0); yw=np.linalg.solve(Lc,Y); b=np.linalg.lstsq(Xw,yw,rcond=None)[0]; r=yw-Xw@b; s2=r@r/n
    sims=[X0@b+np.sqrt(s2)*[email redacted](size=n) for _ in range(150)]
    L=np.array([LR(y,'ar1') for y in sims]); print(f" AR1 null phi {phi} (test re-estimates phi): p {(np.sum(L>=obs)+1)/151:.3f}",flush=True)
# OOS with parameter uncertainty, hinge 2014 fit <=2022, phi~0 so OLS
m=t<2023; X=np.column_stack([X0,np.clip(t-2014.5,0,None)])
Xs=X[m]; b=np.linalg.lstsq(Xs,Y[m],rcond=None)[0]; r=Y[m]-Xs@b; s2=r@r/(m.sum()-X.shape[1])
C=np.linalg.inv(Xs.T@Xs)
for k in np.where(~m)[0]:
    x=X[k]; sd=np.sqrt(s2*(1+x@C@x)); print(f" {t[k]-0.5:.0f}: obs-pred {Y[k]-x@b:+.3f} sd {sd:.3f} z {(Y[k]-x@b)/sd:.2f}")
# joint: mean of 3 residuals with full covariance
xs=X[~m]; V=s2*(np.eye(3)+xs@C@xs.T); e=Y[~m]-xs@b; chi=[email redacted](V,e); 
from scipy.stats import chi2; print(" joint chi2(3)",round(chi,2),"p",chi2.sf(chi,3))
w=np.ones(3)/3; print(" mean resid", round(w@e,3),"sd",round(np.sqrt(w@V@w),3))
