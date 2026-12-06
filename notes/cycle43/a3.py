
import numpy as np
z=np.load('eop.npz'); yr,mo,ut,lod=z['yr'],z['mo'],z['ut'],z['lod']
print('UT1-UTC annual extrema (s):')
for y in range(2018,2027):
  s=yr==y; i=np.argmax(ut[s]); j=np.argmin(ut[s]); w=np.where(s)[0]
  print(y,'max',round(ut[w[i]],4),f"{mo[w[i]]}/{z['dy'][w[i]]}",'min',round(ut[w[j]],4),f"{mo[w[j]]}/{z['dy'][w[j]]}")
# required mean LOD to reach thresholds
days=lambda y0,y1:(y1-y0)*365.25
for thr in [0.5,0.6,0.9]:
  for (start,u0,end) in [(2026.80,ut[-1],2029.5),(2026.80,ut[-1],2030.0),(2026.80,ut[-1],2035.0)]:
    print(f'reach {thr} by {end}: mean LOD needed {-(thr-u0)/days(start,end)*1e3:.3f} ms')
# naive analogue: linear fit to annual mean LOD 1972-2023, extrapolate
ys=np.arange(1972,2024); m=np.array([lod[yr==y].mean() for y in ys]); p=np.polyfit(ys,m,1); print('linear fit 1972-2023 slope ms/yr',p[0],'pred 2024,25,26',np.polyval(p,[2024,2025,2026]))
ys2=np.arange(2000,2024); m2=np.array([lod[yr==y].mean() for y in ys2]); p2=np.polyfit(ys2,m2,1); print('linear fit 2000-2023 slope',p2[0],'pred',np.polyval(p2,[2024,2025,2026]))
print('observed annual 2024,2025, 2026(Jan-Oct)',[round(lod[yr==y].mean(),3) for y in (2024,2025,2026)])
# integrate naive extrapolation from start of 2024 using UT1-UTC at 2024-01-01
u=ut[np.where(yr==2024)[0][0]]
for P,name in [(p,'1972-2023'),(p2,'2000-2023')]:
  uu=u; t=2024.0
  while t<2040 and uu<0.5:
    uu+= -np.polyval(P,t+0.5)*365.25e-3; t+=1
  print(name,'naive: UT1-UTC reaches 0.5 around',t if uu>=0.5 else 'not by 2040', round(uu,3))

