
import numpy as np
rng=np.random.default_rng(2)
s=(2800/6371.2)**3
def run(label,g0_surf,a_R,tau,n=400000):
    a=a_R*s; rho=lambda d:(1+d/tau)*np.exp(-d/tau); r=rho(100.0)
    x0=rng.standard_normal((n,3)); x1=r*x0+np.sqrt(1-r*r)*rng.standard_normal((n,3))
    G0=a*x0; G1=a*x1; G0[:,0]+=g0_surf; G1[:,0]+=g0_surf
    m0=np.linalg.norm(G0,axis=1); m1=np.linalg.norm(G1,axis=1); c=(m1/m0-1)*100
    print(f'{label}: surf sd {a:.3f} uT, rho50/100/200 {rho(50):.3f}/{r:.3f}/{rho(200):.3f}, sd(dg10,100y) {a*np.sqrt(2*(1-r)):.3f} uT; %dM pct 1/5/50/95/99',np.round(np.percentile(c,[1,5,50,95,99]),2),' P(<=-6.03)=%.4f'%(c<=-6.03).mean(), ' sd %.2f'%c.std())
run('paper Table 2 (E093 reading)', -426.33*s, 28.66, 183.22)
run('ArchKalmag14k.r (paleokalmag ex.4)', -38.00, 39.00, 171.34)
# sensitivity: .r prior but mean at era-typical posterior g10 levels
for g in (-31.77,-34.91,-36.60,-35.20):
    run(f'.r prior, mean g10 {g}', g, 39.00, 171.34)
# alt convention check: if alpha_dip were at surface (implausible) 
