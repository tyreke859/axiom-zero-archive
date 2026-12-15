import numpy as np
from scipy.optimize import minimize
def model(r,g0,r0,b): return g0+(1-g0)*(1-np.exp(-(r/r0)**b))
def nll(p,r,o,e):
    g0=1/(1+np.exp(-p[0])); r0=np.exp(p[1]); b=np.exp(p[2])
    mu=np.clip(e*model(r,g0,r0,b),1e-9,None); return np.sum(mu-o*np.log(mu))
def fit(r,o,e,r0g):
    best=None
    for g in (-3,-1,0.5):
        for b in (0.5,1,2,4,8):
            res=minimize(nll,[g,np.log(r0g),np.log(b)],args=(r,o,e),method='Nelder-Mead',options=dict(maxiter=4000,xatol=1e-6,fatol=1e-8))
            if best is None or res.fun<best.fun: best=res
    p=best.x; return 1/(1+np.exp(-p[0])),np.exp(p[1]),np.exp(p[2])
def boot(r,o,e,r0g,B=200,seed=1):
    rng=np.random.default_rng(seed); out=[]
    for _ in range(B): out.append(fit(r,rng.poisson(o),e,r0g))
    return np.array(out)
def report(lab,r,o,e,r0g,B=200):
    g0,r0,b=fit(r,o,e,r0g); bs=boot(r,o,e,r0g,B)
    q=lambda j:np.percentile(bs[:,j],[2.5,50,97.5])
    print(f'{lab}: g0 {g0:.3f} {np.round(q(0),3)} r0 {r0:.2f} {np.round(q(1),2)} beta {b:.2f} {np.round(q(2),2)}',flush=True)
    return g0,r0,b,bs
if __name__=='__main__':
    r=np.arange(0.5,12,1.0); e=np.full(len(r),400.0)*r/6  # expected grows ~r
    rng=np.random.default_rng(5)
    for lab,g in [('beta2',model(r,0.0,5.0,2.0)),('step+blur',np.array([0.5*(1+__import__("math").erf((x-5)/(1.0*np.sqrt(2)))) for x in r])),('floor0.4',model(r,0.4,5,2.0)),('linear',np.clip(r/6,0,1))]:
        report('synthetic '+lab,r,rng.poisson(e*g),e,4.0,B=100)
