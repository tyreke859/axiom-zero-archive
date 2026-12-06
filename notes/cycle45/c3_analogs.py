
import numpy as np, urllib.request, re
d=np.load('c2_series.npz'); ym=d['ym']; an3=d['an3']; O=d['O']
yr=ym//12; mo=ym%12
fit=(yr>=1979)&(ym<=2025*12+10)
Ol=np.roll(O,1)
m=fit&~np.isnan(an3)&~np.isnan(Ol); m[:1]=False
b,c=np.polyfit(Ol[m],an3[m],1); res=an3-(b*Ol+c)
print('lag1 fit b=%.3f c=%.3f'%(b,c))
print('residual (obs-pred) for Jun-Oct of developing strong El Nino years, and ONI(lag1):')
for y in [1982,1987,1991,1997,2009,2015,2023,2026]:
    s=[(yr==y)&(mo==k) for k in range(5,10)]
    print(y,' '.join(f'{["Jun","Jul","Aug","Sep","Oct"][j]} {res[s[j]][0]:+.2f}/{Ol[s[j]][0]:+.1f}' for j in range(5)))
# QBO
txt=urllib.request.urlopen('https://www.cpc.ncep.noaa.gov/data/indices/qbo.u30.index',timeout=60).read().decode()
open('qbo.u30.index','w').write(txt)
print(txt[:600])
