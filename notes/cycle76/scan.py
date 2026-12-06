
import numpy as np
exec(open('hu.py').read().split('for lo,hi')[0])
for lo in range(1878,1951,8):
    yrs=np.arange(lo,2026)
    raw=np.array([hu.get(y,0) for y in yrs],float)
    ad=raw+np.array([adj.get(y,0) if y<=1965 else 0 for y in yrs])
    lg=np.array([np.sum((A[:,0]==y)&(A[:,1]>2)) for y in yrs],float)
    a=santer(ad,yrs); l=santer(lg,yrs)
    print(lo,'adjHU %+.2f (p %.3f) | rawLongTS %+.2f (p %.3f)'%(a[0],a[1],l[0],l[1]))
