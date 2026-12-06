
import numpy as np
d=np.loadtxt('eopc04.txt',comments='#')
yr,mo,dy=d[:,0],d[:,1],d[:,2]; mjd=d[:,4]; ut=d[:,7]; lod=d[:,12]*1e3
t=yr+(mjd-mjd.min())*0+0
import datetime
dec=np.array([y+(datetime.date(int(y),int(m),int(dd)).timetuple().tm_yday-0.5)/365.25 for y,m,dd in zip(yr,mo,dy)])
np.save('dec.npy',dec)
print('last',int(yr[-1]),int(mo[-1]),int(dy[-1]))
for y in range(1962,2027):
  s=yr==y
  if y%2==0 or y>=2014: print(y, round(lod[s].mean(),3), 'min',round(lod[s].min(),3), 'UT1-UTC start',round(ut[s][0],3),'end',round(ut[s][-1],3))
i=np.argsort(lod)[:12]
print('shortest days:'); 
for k in i: print(int(yr[k]),int(mo[k]),int(dy[k]),round(lod[k],4))

