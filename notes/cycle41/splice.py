
import numpy as np
a=np.genfromtxt('../cycle40/sunspot_area.txt',skip_header=1); m=np.genfromtxt('sunspot_area_msfc.txt',skip_header=1)
n=len(m); t=m[:,0]+(m[:,1]-.5)/12; r=a[:n,2]/np.where(m[:,2]>0,m[:,2],np.nan); d=a[:n,2]-m[:,2]
for lo,hi in [(1874,1900),(1900,1950),(1950,1976),(1976,1977),(1977,1990),(1990,2000),(2000,2017)]:
    k=(t>=lo)&(t<hi)&(m[:,2]>50)
    print(lo,hi,'median ratio cyc40/msfc %.3f'%np.nanmedian(r[k]),'frac months differing %.2f'%np.mean(np.abs(d[(t>=lo)&(t<hi)])>0.15))
k=np.where(np.abs(d)>0.15)[0]; print('first differing', t[k[0]] if len(k) else None, 'n',len(k))

