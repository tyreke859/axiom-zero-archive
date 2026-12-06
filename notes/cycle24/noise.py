import numpy as np, math
LB=np.log10(1+1/np.arange(1,10))
# expected MAD of a size-N sample drawn from exact Benford (folded normal approx)
c=np.mean(np.sqrt(2/math.pi)*np.sqrt(LB*(1-LB)))
print('E[MAD_null] ~ %.4f/sqrt(N)'%c)
rng=np.random.default_rng(5)
for N in [355,1000,10**4]:
    m=[np.mean(np.abs(rng.multinomial(N,LB)/N-LB)) for _ in range(4000)]
    print(N,'sim',np.mean(m),'approx',c/math.sqrt(N))
# N at which lognormal mean-phase MAD equals null-MAD scale
for s,madv in [(0.3,2.254e-2),(0.4,5.661e-3),(0.5,9.58e-4),(0.6,1.092e-4)]:
    print(s,'N* = %.3g'%((c/madv)**2))
