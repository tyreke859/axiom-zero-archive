
import numpy as np
d=np.load('c2_series.npz'); ym=d['ym']; an3=d['an3']
yr=ym//12; t=yr+(ym%12)/12
fit=(yr>=1979)&(ym<=2025*12+10)&~np.isnan(an3)
p=np.polyfit(t[fit],an3[fit],1); dt=an3-np.polyval(p,t)
ok=(yr>=1979)&~np.isnan(dt)
o=np.argsort(-np.where(ok,dt,-9))[:12]
print('top detrended 3-mo anomalies (ms; x1e25 via /0.17):')
for i in o: print(f' {yr[i]}-{ym[i]%12+1:02d} {dt[i]:+.3f} ms  {dt[i]/0.17:.2f}e25')
