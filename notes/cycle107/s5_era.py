# POST HOC: era localisation of the morning deficit; declustered; drop Japan (lat 30-45, lon 135-150) and Chile (lat -45..-30, lon -80..-65)
import numpy as np
from scipy.stats import chi2
D=np.load('arrays.npz',allow_pickle=True); hit=np.load('gcmt_hit.npy')
TS,LAT,LON,MAG,Y,NET,MAIN,UT,LT,YR=[D[k] for k in ['TS','LAT','LON','MAG','Y','NET','MAIN','UT','LT','YR']]
jp=(LAT>30)&(LAT<45)&(LON>135)&(LON<150); ch=(LAT>-45)&(LAT<-30)&(LON>-80)&(LON<-65)
A=(NET=='us')&(MAG>=4.5)&(MAG<5.5)
def z(a,b):
    p=(a.sum()+b.sum())/(len(a)+len(b)); return (a.mean()-b.mean())/np.sqrt(p*(1-p)*(1/len(a)+1/len(b)))
for lab,base in [('M4.5-5.5 declustered',A&MAIN),('M4.5-5.5 decl, no JP/CL',A&MAIN&~jp&~ch),('M5.0-5.5 decl',A&MAIN&(MAG>=4.95)),('M5.0-5.5 all, no JP/CL',A&(MAG>=4.95)&~jp&~ch)]:
    print(lab)
    for a,b in [(2000,2006),(2007,2013),(2014,2020),(2021,2025)]:
        ss=base&(YR>=a)&(YR<=b); mo=(LT[ss]>=3)&(LT[ss]<9)
        print(f'   {a}-{b}: n {ss.sum():6d} Mw morning {Y[ss][mo].mean():.4f} rest {Y[ss][~mo].mean():.4f} z {z(Y[ss][mo],Y[ss][~mo]):+.2f}')
# per-year morning-minus-rest, M5.0-5.5 decl
ss0=A&MAIN&(MAG>=4.95)
print('per-year M5.0-5.5 decl morning-rest:',' '.join(f"{Y_}:{Y[ss0&(YR==Y_)&(LT>=3)&(LT<9)].mean()-Y[ss0&(YR==Y_)&~((LT>=3)&(LT<9))].mean():+.3f}" for Y_ in range(2000,2026)))
