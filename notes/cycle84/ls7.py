# LS7: do declustered M>=7 counts hide a slow component? Compare Haar ratio F(s)/F(2) at large s to Poisson surrogates.
import numpy as np
from load import quakes
from haar import haar, scales_for
rng=np.random.default_rng(7)
y,x=quakes(); S=scales_for(len(x)); F=haar(x,S)
sims=np.array([haar(rng.poisson(x.mean(),len(x)).astype(float),S) for _ in range(2000)])
for j,s in enumerate(S):
    print(s, round(F[j],3), 'Poisson 5-95%', np.round(np.percentile(sims[:,j],[5,95]),3), 'p(sim>=obs)', round((sims[:,j]>=F[j]).mean(),3))
print('dispersion index var/mean', round(x.var()/x.mean(),2))
