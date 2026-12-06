
import numpy as np
T,V=np.load('/workspace/axiom-zero/notes/cycle48/merged.npy')
s=(T>=1993)&(T<2025.2); T=T[s]; V=V[s]; n=len(T)
x=T-T.mean()
Xq=np.vstack([np.ones(n),x,x**2]).T
knots=np.arange(1998.0,2020.01,0.25)
H=[np.vstack([np.ones(n),x,np.maximum(T-k,0)]).T for k in knots]
Pq=[email redacted](Xq)
Ph=[[email redacted](X) for X in H]
def stats(Y):
    # Y: (n,) or (n,m)
    rq=((Y-Pq@Y)**2).sum(0)
    rh=np.array([((Y-P@Y)**2).sum(0) for P in Ph])
    return rq, rh.min(0), knots[rh.argmin(0)]
rq,rh,kb=stats(V)
ratio_obs=rh/rq
print('obs RSS quad',round(rq,1),'best hinge',round(rh,1),'knot',kb,'ratio',round(ratio_obs,4))
cq=np.linalg.lstsq(Xq,V,rcond=None)[0]; fitq=Xq@cq; r=V-fitq
rho=np.corrcoef(r[:-1],r[1:])[0,1]; sd=r.std()
print('resid sd',round(sd,2),'rho',round(rho,3))
rng=np.random.default_rng(1)
M=4000
def ar1(M,rho,sd):
    e=rng.normal(size=(n,M)); out=np.empty((n,M)); out[0]=e[0]*sd
    a=sd*np.sqrt(1-rho**2)
    for i in range(1,n): out[i]=rho*out[i-1]+a*e[i]
    return out
def ar_p(M,p):
    # fit AR(p) to residuals by Yule-Walker
    rr=r-r.mean(); ac=np.array([np.dot(rr[:n-k],rr[k:])/n for k in range(p+1)])
    R=np.array([[ac[abs(i-j)] for j in range(p)] for i in range(p)])
    phi=np.linalg.solve(R,ac[1:p+1]); s2=ac[0]-phi@ac[1:p+1]
    burn=500; e=rng.normal(size=(n+burn,M))*np.sqrt(s2); out=np.zeros((n+burn,M))
    for i in range(p,n+burn): out[i]=e[i]+sum(phi[j]*out[i-1-j] for j in range(p))
    return out[burn:]
def phase(M):
    F=np.fft.rfft(r); out=np.empty((n,M))
    for m in range(M):
        ph=np.exp(1j*rng.uniform(0,2*np.pi,len(F))); ph[0]=1
        if n%2==0: ph[-1]=1
        out[:,m]=np.fft.irfft(F*ph,n)
    return out
def block(M,L):
    nb=int(np.ceil(n/L)); out=np.empty((n,M))
    for m in range(M):
        st=rng.integers(0,n-L,nb); out[:,m]=np.concatenate([r[s:s+L] for s in st])[:n]
    return out
res={}
for name,noise in [('AR1',ar1(M,rho,sd)),('AR5',ar_p(M,5)),('AR36',ar_p(M,36)),('phase-rand',phase(M)),('block1yr',block(M,37)),('block3yr',block(M,110))]:
    Y=fitq[:,None]+noise
    a,b,k=stats(Y)
    rt=b/a
    res[name]=rt
    print(f'{name:11s} null(quad truth): median ratio {np.median(rt):.3f}  5% {np.quantile(rt,0.05):.3f}  1% {np.quantile(rt,0.01):.3f}  P(ratio<=obs {ratio_obs:.3f}) = {(rt<=ratio_obs).mean():.4f}  knot sd {k.std():.1f}')
np.save('/workspace/axiom-zero/notes/cycle49/null_ratios.npy',np.array([res[k] for k in res]))
# power/alternative: hinge truth with same noise models: how often quadratic wins or ratio as extreme
ch=np.linalg.lstsq(H[list(knots).index(kb)],V,rcond=None)[0]; fith=H[list(knots).index(kb)]@ch
rh_res=V-fith
print('hinge fit rates',round(ch[1],3),'->',round(ch[1]+ch[2],3))
for name,noise in [('AR1',ar1(M,rho,sd)),('AR36',ar_p(M,36)),('phase-rand',phase(M))]:
    Y=fith[:,None]+noise
    a,b,k=stats(Y); rt=b/a
    print(f'{name:11s} alt(hinge truth): median ratio {np.median(rt):.3f}  P(ratio<=obs)={(rt<=ratio_obs).mean():.3f}  P(ratio>0.95)={(rt>0.95).mean():.3f}')
