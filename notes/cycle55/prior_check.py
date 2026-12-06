
import numpy as np
rng=np.random.default_rng(1)
s=(2800/6371.2)**3
g0=-426.33*s; aDP=28.66*s; tau=183.22   # uT at surface; alpha treated as prior sd
rho=lambda d:(1+d/tau)*np.exp(-d/tau)
r=rho(100.0); print('surface prior mean g10 %.2f uT, sd per coef %.2f uT, rho(100)=%.3f'%(g0,aDP,r))
n=400000
def pair():
    x0=rng.standard_normal((n,3)); x1=r*x0+np.sqrt(1-r*r)*rng.standard_normal((n,3))
    G0=aDP*x0; G1=aDP*x1; G0[:,0]+=g0; G1[:,0]+=g0
    return np.linalg.norm(G0,axis=1),np.linalg.norm(G1,axis=1)
m0,m1=pair(); c=(m1/m0-1)*100
print('prior 100-yr %%change pctiles 1/5/50/95/99',np.round(np.percentile(c,[1,5,50,95,99]),2),' P(<=-6.03)=%.4f'%(c<=-6.03).mean())
print('prior mean M (1e22):',(4*np.pi/(4e-7*np.pi))*6371.2e3**3*np.mean(m0)*1e-6/1e22)
# alt reading: alpha is variance in uT^2? then sd=sqrt(alpha)*s -- report too
aDP2=np.sqrt(28.66)*s; print('if alpha were variance: surface sd %.3f uT'%aDP2)
