import numpy as np, datetime as dt
from scipy.stats import chi2
L=open('jan76_dec20.ndk').read().splitlines()
g=[]
for i in range(0,len(L)-4,5):
    a=L[i]
    try:
        d=dt.datetime.strptime(a[5:15]+' '+a[16:24],'%Y/%m/%d %H:%M:%S').replace(tzinfo=dt.timezone.utc)
        g.append((d.timestamp()+float('0'+a[24:26].strip().lstrip(':') or 0)*0, float(a[27:33]), float(a[34:41])))
    except Exception as e: pass
G=np.array(g); G=G[np.argsort(G[:,0])]
print('GCMT events parsed',len(G), 'first',dt.datetime.utcfromtimestamp(G[0,0]),'last',dt.datetime.utcfromtimestamp(G[-1,0]))
D=np.load('arrays.npz',allow_pickle=True)
TS,LAT,LON,MAG,NET,MAIN,UT,LT,YR=[D[k] for k in ['TS','LAT','LON','MAG','NET','MAIN','UT','LT','YR']]
s=(NET=='us')&(MAG>=5.0-1e-9)&(MAG<5.5-1e-9)&(YR<=2020)
idx=np.where(s)[0]; hit=np.zeros(len(TS),float)
for i in idx:
    a=np.searchsorted(G[:,0],TS[i]-60); b=np.searchsorted(G[:,0],TS[i]+60)
    for j in range(a,b):
        la1,lo1,la2,lo2=map(np.radians,(LAT[i],LON[i],G[j,1],G[j,2]))
        c=np.sin(la1)*np.sin(la2)+np.cos(la1)*np.cos(la2)*np.cos(lo2-lo1)
        if 6371*np.arccos(min(1,max(-1,c)))<=200: hit[i]=1; break
exec(open('s2_models.py').read().split("A=(NET")[0].split("D=np.load")[0])
Y=hit
def logit(X,y,it=30):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9
        b+=np.linalg.solve(X.T@(X*W[:,None])+1e-6*np.eye(X.shape[1]),X.T@(y-p))
    p=np.clip(1/(1+np.exp(-X@b)),1e-12,1-1e-12); return -2*np.sum(y*np.log(p)+(1-y)*np.log(1-p))
H=lambda h:np.column_stack([np.cos(2*np.pi*h/24),np.sin(2*np.pi*h/24),np.cos(4*np.pi*h/24),np.sin(4*np.pi*h/24)])
def B(s):
    m=np.round(MAG[s]*10).astype(int); cols=[np.ones(s.sum())]+[(m==v).astype(float) for v in np.unique(m)[1:]]
    blk=(YR[s]-2000)//5; cols+=[(blk==k).astype(float) for k in np.unique(blk)[1:]]
    sec=((LON[s]+180)//45).astype(int)%8; cols+=[(sec==k).astype(float) for k in range(1,8)]
    return np.column_stack(cols)
for lab,ss in [('registered: us M5.0-5.5 2000-2020',s),('secondary: GK declustered',s&MAIN)]:
    y=Y[ss]; X=B(ss); pm=LT[ss]>=12
    dU=logit(np.column_stack([X,H(UT[ss])]),y); dUL=logit(np.column_stack([X,H(UT[ss]),H(LT[ss])]),y); dL=logit(np.column_stack([X,H(LT[ss])]),y)
    print(f'{lab}: n {ss.sum()} matched {y.mean():.4f} | LT|UT LR {dU-dUL:.1f} P {chi2.sf(dU-dUL,4):.3g} | UT|LT LR {dL-dUL:.1f} P {chi2.sf(dL-dUL,4):.3g} | PM {y[pm].mean():.4f} AM {y[~pm].mean():.4f}')
    for k in range(8):
        m=(LT[ss]//3).astype(int)==k; print(f'    LT {3*k:2d}h n {m.sum():5d} match {y[m].mean():.4f}')
np.save('gcmt_hit.npy',hit)
