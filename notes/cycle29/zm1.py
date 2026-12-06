# Cycle 29: check Zanette-Montemurro's ZM1 prediction z = 1/nu with my Simon filler.
# New word at step t with prob = alpha*nu*t^(nu-1) (capped at 1); reuse ~ uniform previous token.
import sys, numpy as np
sys.argv=[sys.argv[0],'0']; exec(open('split.py').read().split("lists = ")[0])
for N in [200_000, 2_000_000]:
  for nu, alpha in [(0.6, 10.0), (0.6, 3.0), (0.6, 1.0), (0.8, 3.0)]:
    rng=np.random.default_rng(29); t=np.arange(1,N+1)
    p=np.minimum(1, alpha*nu*t**(nu-1.0)); new=rng.random(N)<p
    s=simon_fill(N,new,rng)
    o=stats(s.tolist(), f"ZM1 N={N} nu={nu} alpha={alpha} (pred z={1/nu:.2f})")
    f=np.array(sorted(np.bincount(s),reverse=True),float); V=len(f)
    for lo,hi in [(1,10),(10,100),(100,1000),(1000,V//10)]:
        if hi<=lo+5: continue
        r=np.arange(lo,hi+1); print(f"     slope r{lo}-{hi}: {np.polyfit(np.log(r),np.log(f[lo-1:hi]),1)[0]:.3f}", end="")
    print()
