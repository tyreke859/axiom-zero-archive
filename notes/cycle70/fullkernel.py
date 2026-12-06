
import numpy as np, json
from numpy.polynomial.legendre import leggauss
d0=np.load("gue_p0p1.npz"); sg=d0["s"]; p0=d0["p0"]; p1=d0["p1"]; h=sg[1]-sg[0]
xg,wg=leggauss(40)
def E(s,N):
    if s==0: return 1.0
    x=(xg+1)*s/2; w=wg*s/2; d=x[:,None]-x[None,:]
    with np.errstate(invalid='ignore',divide='ignore'):
        K=np.where(np.abs(d)<1e-12,1.0,np.sin(np.pi*d)/(N*np.sin(np.pi*d/N)))
    return np.linalg.det(np.eye(len(x))-np.sqrt(w)[:,None]*K*np.sqrt(w)[None,:])
def pN(N):
    Ev=np.array([E(s,N) for s in sg]); return np.gradient(np.gradient(Ev,h),h)
# validate: integer N Toeplitz det (BBLM eq 22) vs kernel, N=3
def Etoep(s,N):
    j=np.arange(N); D=j[:,None]-j[None,:]
    with np.errstate(invalid='ignore',divide='ignore'):
        M=np.where(D==0, s/N, np.sin(np.pi*s/N*D)/(np.pi*np.where(D==0,1,D)))
    return np.linalg.det(np.eye(N)-M)
print("kernel vs Toeplitz N=3:",[ (round(E(s,3),8), round(Etoep(s,3),8)) for s in (0.5,1.0,2.0)])
W=json.load(open("windows.json"))
Lam=1.573151; C=1.472107
edges=np.arange(0,3.0001,0.05)
def binavg(f):
    fi=np.interp(np.linspace(0,3,3001),sg,f); return np.array([fi[i*50:(i+1)*50+1].mean() for i in range(60)])
for key,Nmean,al in [("100000",2.370,1.1432),("500000",2.575,1.1316),("1000000",2.721,1.1246)]:
    w=W[key]; d=np.array(w["d"]); err=np.maximum(np.array(w["err"]),1e-4)
    full=pN(Nmean)-p0
    variants={"pert(1/N^2,alpha)":np.array(w["pred"]),
              "fullCUE_Neff":binavg(full),
              "fullCUE_Neff_alpha":binavg(np.interp(al*sg,sg,full,right=0)),
              "fullCUE_N0":binavg(pN(Nmean*np.sqrt(12*Lam))-p0)}
    for k,v in variants.items():
        A=np.sum(d*v/err**2)/np.sum(v**2/err**2)
        print(key,k,"chi2(A=1)",round(np.sum(((d-v)/err)**2),1),"A_fit",round(A,3),"chi2(Afit)",round(np.sum(((d-A*v)/err)**2),1))
    # best-fit effective N for full kernel, no alpha
    best=min(((np.sum(((d-binavg(pN(N)-p0))/err)**2),N) for N in np.arange(2.4,5.01,0.2)))
    print(key,"best N (full kernel, no alpha):",round(best[1],2),"chi2",round(best[0],1))
