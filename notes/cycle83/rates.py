
exec(open('poisson_tests.py').read().split("mode=sys.argv")[0])
from scipy.stats import poisson, binom
keep=np.load('keepAS.npy')
yr=1900+t/365.2425
for mth in [7.0,7.5,8.0,8.5]:
  sel=keep&(M>=mth)
  a=(sel&(t<=Lss)).sum(); b=(sel&(t>Lss)).sum()
  L1=Lss/365.2425; L2=(Lall-Lss)/365.2425
  exp=a/L1*L2
  # conditional binomial test given total: P(b' >= b) and <=
  n=a+b; q=L2/(L1+L2)
  print(f"M>={mth}: 1900-2011.6 {a} ({a/L1:.3f}/yr); 2011.6-2026.9 {b} ({b/L2:.3f}/yr), expected {exp:.1f}; P(>=) {binom.sf(b-1,n,q):.3f} P(<=) {binom.cdf(b,n,q):.3f}")
# decade counts M>=8 declustered
sel=keep&(M>=8)
print('M>=8 AS per decade', np.histogram(yr[sel],bins=np.arange(1900,2031,10))[0])
print('M>=8 AS since 2004:', [(round(y,2),m) for y,m in zip(yr[sel],M[sel]) if y>=2004])
# rate 2004.9-2011.2 vs after
for (a0,a1) in [(2004.97,2011.2),(2011.2,2026.93)]:
  c=((yr>=a0)&(yr<a1)&sel).sum(); print(a0,a1,c,round(c/(a1-a0),3),'per yr; long-run',round(sel.sum()/126.93,3))
import collections
for d0 in range(1900,2030,20):
  w=(yr>=d0)&(yr<d0+20)&(M>=7)
  print(d0, collections.Counter([mt[i] for i in np.where(w)[0]]).most_common(4))
