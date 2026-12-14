# POST HOC sensitivity of s6: stratum definitions; morning (3-9h LT) residual in events, permutation null within strata
import numpy as np
rng=np.random.default_rng(7)
D=np.load('arrays.npz',allow_pickle=True)
LAT,LON,MAG,Y,NET,MAIN,LT,YR=[D[k] for k in ['LAT','LON','MAG','Y','NET','MAIN','LT','YR']]
s=(NET=='us')&(MAG>=4.5)&(MAG<5.5)&MAIN
y=Y[s]; lt=LT[s]; cell=((LAT[s]+90)//10).astype(int)*36+((LON[s]+180)//10).astype(int)%36
mb=np.round(MAG[s]*10).astype(int); blk=(YR[s]-2000)//5; yr=YR[s]
mbm=np.bincount(mb-45,y)/np.bincount(mb-45); yres=y-mbm[mb-45]   # remove global mag-bin mean
for win,(a,b) in [('morning 3-9',(3,9)),('6-9',(6,9))]:
  mo=((lt>=a)&(lt<b)).astype(float)
  for lab,grp,yy in [('cell x block x mag',(cell*10+blk)*100+mb,y),('cell x block (mag-resid)',cell*10+blk,yres),('cell (mag-resid)',cell,yres),('cell x year (mag-resid)',cell*100+(yr-2000),yres),('block only (mag-resid)',blk,yres)]:
    u,inv=np.unique(grp,return_inverse=True); cnt=np.bincount(inv)
    def st(v): return ((v-(np.bincount(inv,v)/cnt)[inv])*mo).sum()
    o=st(yy); idx=np.argsort(inv,kind='stable'); nl=[]
    for k in range(300):
        perm=np.argsort(inv*1e6+rng.random(len(yy))); v=np.empty_like(yy); v[idx]=yy[perm]; nl.append(st(v))
    nl=np.array(nl)
    print(f'{win:12s} {lab:26s} strata {len(u):5d} singletons {(cnt==1).sum():5d} | resid {o:+7.1f} null sd {nl.std():5.1f} z {o/nl.std():+.2f}')
