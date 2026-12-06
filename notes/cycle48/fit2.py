
import numpy as np
exec(open('fit1.py').read().split("for lo,hi")[0].replace("print(","(lambda *a,**k:None)("))
# inter-mission offsets in overlaps (10-day bins)
for i in range(4):
    a=m==i;b=m==i+1
    lo=max(t[a].min(),t[b].min()); hi=min(t[a].max(),t[b].max())
    sa=a&(t>=lo)&(t<=hi); sb=b&(t>=lo)&(t<=hi)
    print('offset',names[i+1],'-',names[i], round(v[sb].mean()-v[sa].mean(),2),'mm over',round(lo,2),round(hi,2))
def acc(T,V,lo=1993,hi=2025.2):
    s=(T>=lo)&(T<hi); x=T[s]-T[s].mean(); c=np.polyfit(x,V[s],2); return 2*c[0], c[1]
print('base', acc(T,V))
for d in [-2,-1.5,-1,1,1.5,2]:
    V2=V.copy(); s=T<1999.1; V2[s]=V[s]-d*(T[s]-1999.1)
    print(f'TOPEX-A drift corr {d:+} mm/yr (applied as -d*(t-1999.1) before 1999.1): accel 1993-2018 {acc(T,V2,1993,2018)[0]:.4f}, 1993-2025 {acc(T,V2)[0]:.4f}')
# decade rates
for lo,hi in [(1993,2003),(2003,2013),(2013,2023),(1993,2000),(2000,2010),(2010,2020),(2015,2025.2)]:
    s=(T>=lo)&(T<hi); c=np.polyfit(T[s],V[s],1); print(f'rate {lo}-{hi}: {c[0]:.2f} mm/yr')
# endpoint sensitivity: drop after 2023.0
print('to 2023.0', acc(T,V,1993,2023.0)); print('to 2022.0', acc(T,V,1993,2022.0))
# moving-block bootstrap of residuals from quadratic fit (block 2 yr ~73 pts, 5 yr)
s=(T>=1993); x=T[s]-T[s].mean(); c=np.polyfit(x,V[s],2); fitv=np.polyval(c,x); r=V[s]-fitv
rng=np.random.default_rng(1)
for B in [37,73,183]:
    out=[]
    for k in range(2000):
        idx=[]
        while len(idx)<len(r):
            st=rng.integers(0,len(r)-B); idx+=list(range(st,st+B))
        rb=r[np.array(idx[:len(r)])]
        out.append(2*np.polyfit(x,fitv+rb,2)[0])
    print(f'block {B} pts (~{B/36.5:.1f} yr): accel sd {np.std(out):.4f}')
# quadratic rate at 1993 and 2025 endpoints
print('rate at 1993.0', c[1]+2*c[0]*(1993-T[s].mean()), 'rate at 2025.0', c[1]+2*c[0]*(2025-T[s].mean()))
