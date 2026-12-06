
import numpy as np, pandas as pd
exec(open('pause_null.py').read().split('def ar1')[0].split("obs_last=")[0])
print('linear fit at 2026: %.2f  obs 4.81; resid 2025,2026: %.2f %.2f'%((X@b)[-1],res[-2],res[-1]))
for kr in [range(1990,2022),range(1995,2012)]:
  r,k,_=hinge_rss(E,kr); print('knots',kr.start,kr.stop-1,'ratio %.3f knot %d'%(r,k))
m=~np.isin(y,[2007,2012,2020])
print('2007-2026 slope w/o 2007,2012,2020: %.3f'%slope(y[m&(y>=2007)],E[m&(y>=2007)]))
# step model: linear + step at 2007
S=np.c_[X,(y>=2007)]; c=np.linalg.lstsq(S,E,rcond=None)[0]; rs=np.sum((E-S@c)**2); rl=np.sum(res**2)
print('step2007 model: slope %.3f/dec step %.2f RSS ratio %.3f'%(c[1]*10,c[2],rs/rl))

