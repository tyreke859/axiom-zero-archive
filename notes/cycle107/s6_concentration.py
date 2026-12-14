# POST HOC: is the declustered morning deficit (M4.5-5.5, all years) diffuse or concentrated in few 10-deg cells? null = permute Mw labels within cell x 5yr block
import numpy as np
rng=np.random.default_rng(107)
D=np.load('arrays.npz',allow_pickle=True)
LAT,LON,MAG,Y,NET,MAIN,LT,YR=[D[k] for k in ['LAT','LON','MAG','Y','NET','MAIN','LT','YR']]
s=(NET=='us')&(MAG>=4.5)&(MAG<5.5)&MAIN
y=Y[s]; mo=((LT[s]>=3)&(LT[s]<9)).astype(float); cell=((LAT[s]+90)//10).astype(int)*36+((LON[s]+180)//10).astype(int)%36
mb=np.round(MAG[s]*10).astype(int)
grp=(cell*10+(YR[s]-2000)//5)*100+mb  # strata: cell x block x mag bin
u,inv=np.unique(grp,return_inverse=True)
def stat(yy):
    mean=np.bincount(inv,yy)/np.bincount(inv); r=(yy-mean[inv])*mo   # morning residual
    per=np.bincount(cell,r,minlength=18*36); tot=per.sum()
    neg=np.sort(per)[:5]; return tot, neg.sum()/tot if tot<0 else np.nan, per
tot,top5,per=stat(y)
order=np.argsort(per)[:8]
print(f'observed total morning residual {tot:.1f} events; share from 5 most-negative cells {top5:.2f}')
for c in order: print(f'   cell lat {c//36*10-90}..{c//36*10-80} lon {c%36*10-180}..{c%36*10-170}: {per[c]:+.1f}')
null=[];nt=[]
for k in range(300):
    yy=y.copy()
    for g in range(len(u)): pass
    perm=np.argsort(inv*1e6+rng.random(len(y))) # sort within strata
    idx_sorted=np.argsort(inv,kind='stable')
    yy=np.empty_like(y); yy[idx_sorted]=y[perm]
    t,sh,_=stat(yy); nt.append(t); null.append(sh)
nt=np.array(nt); print(f'null total: mean {nt.mean():+.1f} sd {nt.std():.1f}; observed z {(tot-nt.mean())/nt.std():+.2f}; P(null<=obs) {(nt<=tot).mean():.3f}')
null=np.array(null); ok=nt<0
print(f'top5 share under null when null total<0 (n {ok.sum()}): median {np.nanmedian(null[ok]):.2f}')
