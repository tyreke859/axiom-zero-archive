
import numpy as np
exec(open('hemi.py').read().split("for lab,f in")[0])
for lab,f in [('13mo',sm13),('g12',lambda x:gauss(x,12))]:
    yN,yS_,yT,ySN=f(xN),f(xSo),f(xM),f(xS)
    CN=cyc(tN,yN,12,23); CSo=cyc(tSo,yS_,12,23); CT=cyc(tM,yT,12,23); CS=cyc(tS,ySN,12,23)
    hs=np.array([abs(a[3]-b[3]) for a,b in zip(CN,CSo)]); dd=np.array([abs(c[3]-d[3]) for c,d in zip(CT,CS)])
    # which hemisphere is the total area peak closer to vs SN peak
    near=lambda p,a,b: 'N' if abs(p-a[3])<abs(p-b[3]) else 'S'
    print(lab,'r(|N-S|,|area-SN|)=%.2f'%np.corrcoef(hs,dd)[0,1], 'spearman', '%.2f'%__import__('scipy.stats').stats.spearmanr(hs,dd)[0])
    print('  cyc |N-S| |A-SN| area~ SN~ ', ' '.join(f"{a[0]}:{h:.1f}/{x:.1f}/{near(c[3],a,b)}{near(d[3],a,b)}" for a,b,c,d,h,x in zip(CN,CSo,CT,CS,hs,dd)))
    # ratio of hemispheric amplitudes at the two humps: is total area peak where the larger hemisphere peaks?

