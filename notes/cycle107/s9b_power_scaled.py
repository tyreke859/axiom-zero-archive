# POST HOC power check for s7: inject an LT pattern equal to the observed declustered 3-h bin deviations (F1) into synthetic labels
# generated from stratum means, and measure the morning(03-09) residual z under each stratum scheme
import numpy as np
rng=np.random.default_rng(9)
D=np.load('arrays.npz',allow_pickle=True)
LAT,LON,MAG,Y,NET,MAIN,LT,YR=[D[k] for k in ['LAT','LON','MAG','Y','NET','MAIN','LT','YR']]
s=(NET=='us')&(MAG>=4.5)&(MAG<5.5)&MAIN
y=Y[s]; lt=LT[s]; cell=((LAT[s]+90)//10).astype(int)*36+((LON[s]+180)//10).astype(int)%36
mb=np.round(MAG[s]*10).astype(int); blk=(YR[s]-2000)//5; yr=YR[s]
bins=np.array([0.1793,0.1816,0.1688,0.1820,0.1908,0.1841,0.1855,0.1846]); dev=0.52*(bins-bins.mean())  # scaled so block-only expected residual matches observed mag-residualised -61 events
mo=((lt>=3)&(lt<9)).astype(float)
schemes=[('cell x block x mag',(cell*10+blk)*100+mb),('cell x block',cell*10+blk),('cell',cell),('cell x year',cell*100+(yr-2000)),('block only',blk)]
fine=(cell*10+blk)*100+mb; u,inv=np.unique(fine,return_inverse=True); pbase=(np.bincount(inv,y)/np.bincount(inv))[inv]
pbase=np.clip(0.5*pbase+0.5*y.mean(),0.01,0.99)  # shrink stratum means toward global (avoid 0/1 strata)
p=np.clip(pbase+dev[(lt//3).astype(int)],0.001,0.999)
for lab,grp in schemes:
    uu,ii=np.unique(grp,return_inverse=True); cnt=np.bincount(ii)
    zs=[]
    for k in range(60):
        ys=(rng.random(len(p))<p).astype(float)
        o=((ys-(np.bincount(ii,ys)/cnt)[ii])*mo).sum()
        idx=np.argsort(ii,kind='stable'); nl=[]
        for j in range(40):
            perm=np.argsort(ii*1e6+rng.random(len(ys))); v=np.empty_like(ys); v[idx]=ys[perm]; nl.append(((v-(np.bincount(ii,v)/cnt)[ii])*mo).sum())
        zs.append(o/np.std(nl))
    zs=np.array(zs); print(f'{lab:20s} injected F1-size pattern: median z {np.median(zs):+.2f}, frac z<-1.96 {(zs<-1.96).mean():.2f}')
