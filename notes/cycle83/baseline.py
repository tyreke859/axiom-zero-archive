
exec(open('poisson_tests.py').read().split("mode=sys.argv")[0])
from scipy.stats import binom
keep=np.load('keepAS.npy'); yr=1900+t/365.2425
E=2026.93; S=2011.62
for base0 in [1900,1918,1950,1976,1990]:
  out=[]
  for mth in [7.0,7.5,8.0]:
    sel=keep&(M>=mth)
    a=(sel&(yr>=base0)&(yr<S)).sum(); b=(sel&(yr>=S)).sum()
    q=(E-S)/(E-base0); n=a+b
    out.append(f"M{mth}: {a/(S-base0):.2f} -> {b/(E-S):.2f} ratio {b/(E-S)/(a/(S-base0)):.2f} P>= {binom.sf(b-1,n,q):.3f}")
  print(base0,' | '.join(out))
# 5-yr block counts M>=7 AS to see trend
sel=keep&(M>=7)
h=np.histogram(yr[sel],bins=np.arange(1900,2031,5))[0]; print('5yr M7 AS',list(h))
sel=keep&(M>=7.5); print('5yr M7.5 AS',list(np.histogram(yr[sel],bins=np.arange(1900,2031,5))[0]))
