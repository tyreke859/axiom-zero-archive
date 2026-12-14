import numpy as np
from scipy.stats import chi2
from global_land_mask import globe
D=np.load('arrays.npz',allow_pickle=True)
TS,LAT,LON,MAG,Y,NET,MAIN,UT,LT,YR=[D[k] for k in ['TS','LAT','LON','MAG','Y','NET','MAIN','UT','LT','YR']]
def logit(X,y,it=30):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9
        b+=np.linalg.solve(X.T@(X*W[:,None])+1e-6*np.eye(X.shape[1]),X.T@(y-p))
    p=np.clip(1/(1+np.exp(-X@b)),1e-12,1-1e-12); return -2*np.sum(y*np.log(p)+(1-y)*np.log(1-p)),b
H=lambda h:np.column_stack([np.cos(2*np.pi*h/24),np.sin(2*np.pi*h/24),np.cos(4*np.pi*h/24),np.sin(4*np.pi*h/24)])
def base(s,mincell=30):
    m=np.round(MAG[s]*10).astype(int); cols=[np.ones(s.sum())]
    for v in np.unique(m)[1:]: cols.append((m==v).astype(float))
    blk=(YR[s]-2000)//5
    for k in np.unique(blk)[1:]: cols.append((blk==k).astype(float))
    cell=((LAT[s]+90)//10).astype(int)*36+((LON[s]+180)//10).astype(int)%36
    u,c=np.unique(cell,return_counts=True); big=u[c>=mincell]
    for v in big[1:]: cols.append((cell==v).astype(float))
    return np.column_stack(cols)
def test(s,lab):
    y=Y[s]; B=base(s)
    dB,_=logit(np.column_stack([B,H(UT[s])]),y); dBL,b=logit(np.column_stack([B,H(UT[s]),H(LT[s])]),y)
    dL,_=logit(np.column_stack([B,H(LT[s])]),y)
    pm=LT[s]>=12
    lr=dB-dBL; lr2=dL-dBL
    print(f'{lab:34s} n {s.sum():6d} mw {y.mean():.3f} cols {B.shape[1]:3d} | LT|UT LR {lr:5.1f} P {chi2.sf(lr,4):.3g} | UT|LT LR {lr2:5.1f} P {chi2.sf(lr2,4):.3g} | PM-AM {y[pm].mean()-y[~pm].mean():+.4f}')
    return lr
A=(NET=='us')&(MAG>=4.5)&(MAG<5.5)
print('== F1')
test(A,'all (undeclustered, fine controls)')
lrF1=test(A&MAIN,'GK declustered, fine controls')
for k in range(8):
    m=A&MAIN&((LT//3).astype(int)==k); print(f'   LT {3*k:2d}-{3*k+3:2d}h n {m.sum():5d} mw {Y[m].mean():.4f}')
print('== LS-A')
for lo,hi in [(4.5,4.7),(4.7,5.0),(5.0,5.2),(5.2,5.5)]:
    m=A&MAIN&(MAG>=lo-1e-9)&(MAG<hi-1e-9)
    c=np.bincount((LT[m]//3).astype(int),minlength=8); e=c.sum()/8
    print(f'   M {lo}-{hi}: n {m.sum():6d} LT counts chi2/df {((c-e)**2/e).sum()/7:.2f}  counts {c.tolist()}')
test(A&MAIN&(MAG>=5.0-1e-9),'declustered M>=5.0')
test(A&MAIN&(MAG<5.0-1e-9),'declustered M<5.0')
print('== LS-B')
# land/near-land: any land within +-2 deg grid (step 0.5)
near=np.zeros(len(LAT),bool)
for dla in np.arange(-2,2.01,0.5):
    for dlo in np.arange(-2,2.01,0.5):
        near|=globe.is_land(np.clip(LAT+dla,-89.9,89.9),((LON+dlo+180)%360)-180)
lrL=test(A&MAIN&near,'declustered near land (<=2 deg)')
lrO=test(A&MAIN&~near,'declustered open ocean (>2 deg)')
print(f'   ratio land/ocean LR {lrL/max(lrO,1e-9):.2f}')
np.save('near.npy',near)
print('== LS-D Denver civil clock vs UT (DST)')
import datetime as dt
from zoneinfo import ZoneInfo
den=ZoneInfo('America/Denver')
s=A&MAIN; idx=np.where(s)[0]
dh=np.array([ (lambda d:(d.hour+d.minute/60))(dt.datetime.fromtimestamp(TS[i],den)) for i in idx])
y=Y[s]; B=base(s)
dU,_=logit(np.column_stack([B,H(UT[s])]),y); dD,_=logit(np.column_stack([B,H(dh)]),y); dUD,_=logit(np.column_stack([B,H(UT[s]),H(dh)]),y)
print(f'   Denver|UT LR {dU-dUD:.1f} P {chi2.sf(dU-dUD,4):.3g} | UT|Denver LR {dD-dUD:.1f} P {chi2.sf(dD-dUD,4):.3g}')
