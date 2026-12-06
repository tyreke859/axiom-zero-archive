# Toy: Monte Carlo of an integrand with a steep (integrable, infinite-variance) negative spike.
# f(x) = 4 - x^-0.7 on (0,1); exact integral = 4 - 1/0.3 = 0.6667. Variance is infinite.
# Question: do typical runs overshoot, and are the reported errors honest?
import numpy as np
rng=np.random.default_rng(1)
exact=4-1/0.3
for N in [10**4,10**6]:
    est=[];err=[]
    for r in range(98):            # 98 'integrals', like the 98 AHKN diagrams
        x=rng.random(N); f=4-x**-0.7
        est.append(f.mean()); err.append(f.std(ddof=1)/np.sqrt(N))
    est=np.array(est);err=np.array(err)
    pulls=(est-exact)/err
    print(f"N={N:>8}: frac overshooting={np.mean(est>exact):.2f}  median pull={np.median(pulls):+.2f}  "
          f"sum of 98 deviations={np.sum(est-exact):+.4f} vs quoted sqrt(sum err^2)={np.sqrt(np.sum(err**2)):.4f}  "
          f"frac |pull|>2: {np.mean(abs(pulls)>2):.2f}")
