
import numpy as np, datetime
d=np.loadtxt('eopc04.txt',comments='#')
yr,mo,dy=d[:,0].astype(int),d[:,1].astype(int),d[:,2].astype(int); ut=d[:,7]; lod=d[:,12]*1e3; mjd=d[:,4]
doy=np.array([datetime.date(a,b,c).timetuple().tm_yday for a,b,c in zip(yr,mo,dy)])
print('Jan1-Oct21 window mean LOD (ms):')
for y in range(2010,2027):
  s=(yr==y)&(doy<=294); print(y, round(lod[s].mean(),3))
# running 365-day mean
k=365; rm=np.convolve(lod,np.ones(k)/k,mode='valid'); end=np.arange(k-1,len(lod))
for target in [2019,2020,2021,2022,2022.5,2023,2023.5,2024,2024.5,2025,2025.5,2026,2026.5]:
  pass
s=yr>=2017
j=np.argmax(ut[s]); idx=np.where(s)[0][j]; print('max UT1-UTC since 2017', ut[idx], yr[idx],mo[idx],dy[idx])
print('min 365d running mean LOD', rm.min(), 'ending', yr[end[rm.argmin()]],mo[end[rm.argmin()]],dy[end[rm.argmin()]])
for e in np.where((dy==21)&(yr>=2019)&((mo==4)|(mo==10)))[0]:
  print('365d mean ending',yr[e],mo[e],dy[e], round(rm[e-(k-1)],3))
np.savez('eop.npz',yr=yr,mo=mo,dy=dy,ut=ut,lod=lod,mjd=mjd,doy=doy)

