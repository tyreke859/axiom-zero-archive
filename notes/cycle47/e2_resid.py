
import numpy as np
exec(open('e1_flavour.py').read().split("for k,v in models.items()")[0])
for name in ['ONI','N34','N3','N12+N34','NCT+NWP']:
    b,r,mm,pr=run(name,models[name],verbose=False)
    res26=y[i26]-pr
    yv=ym[mm]
    def ev(a,b_): s=(yv>=a)&(yv<=b_); return r[s].max()
    pct=[(r>=v).mean() for v in res26]
    print(f'{name:8s} resid26 max {res26.max():+.3f} frac hist resid >= JAS26 {pct[1]:.4f} | max resid 1982-83 {ev(1982*12+5,1983*12+5):+.3f} 1997-98 {ev(1997*12+5,1998*12+5):+.3f} 2015-16 {ev(2015*12+5,2016*12+5):+.3f} 2023-24 {ev(2023*12+5,2024*12+5):+.3f}')
# OISST N34 vs ONI offset
ok=~np.isnan(N34)&~np.isnan(O)&(yr>=1982)
d_=N34[ok]-O[ok]; print('N34(OISST 3mo)-ONI: mean %.3f sd %.3f ; 2026 JJA/JAS/ASO'%(d_.mean(),d_.std()), np.round(N34[i26]-O[i26],2))
print('corr N3,N4 (1982-2025):', np.corrcoef(N3[ok&fit],N4[ok&fit])[0,1].round(3), ' N12,N34:',np.corrcoef(N12[ok&fit],N34[ok&fit])[0,1].round(3))

