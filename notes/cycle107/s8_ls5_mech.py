import numpy as np, datetime as dt
from scipy.stats import chi2
L=open('jan76_dec20.ndk').read().splitlines()
E=[]
for i in range(0,len(L)-4,5):
    a,b,c,d,e=L[i:i+5]
    try:
        t=dt.datetime.strptime(a[5:15]+' '+a[16:24],'%Y/%m/%d %H:%M:%S').replace(tzinfo=dt.timezone.utc)
        cs=c.split(); dtc=float(cs[1]); la=float(cs[3]); lo=float(cs[5]); z=float(cs[7])
        ex=int(d.split()[0]); es=e.split(); m0=float(es[10])*10**ex
        tpl,npl,ppl=float(es[2]),float(es[5]),float(es[8])
        E.append((t.timestamp()+dtc,la,lo,z,2/3*(np.log10(m0)-16.1),tpl,npl,ppl))
    except Exception as ex_: pass
E=np.array(E); E=E[np.argsort(E[:,0])]
TS,LA,LO,Z,MW,TPL,NPL,PPL=E.T
print('parsed',len(E),'Mw range %.2f-%.2f'%(MW.min(),MW.max()))
# GK on all GCMT events
J=TS/86400; la=np.radians(LA); lo=np.radians(LO); flag=np.zeros(len(J),bool)
for i in np.argsort(-MW,kind='stable'):
    if flag[i]: continue
    m=MW[i]; Lk=10**(0.1238*m+0.983); T=10**(0.032*m+2.7389) if m>=6.5 else 10**(0.5409*m-0.547)
    a=np.searchsorted(J,J[i]); b=np.searchsorted(J,J[i]+T); idx=np.arange(a,b); idx=idx[(idx!=i)&(MW[idx]<=m)]
    if len(idx):
        cc=np.sin(la[i])*np.sin(la[idx])+np.cos(la[i])*np.cos(la[idx])*np.cos(lo[idx]-lo[i])
        flag[idx[6371*np.arccos(np.clip(cc,-1,1))<=Lk]]=True
s=(~flag)&(Z<70)&(MW>=5.3)
ut=np.array([(x%86400)/3600 for x in TS]); lt=(ut+LO/15)%24; yr=np.array([dt.datetime.utcfromtimestamp(x).year for x in TS])
thr=(TPL>=50).astype(float); nor=(PPL>=60); ss=(NPL>=60)
print('selected',s.sum(),'thrust %.3f normal %.3f strike-slip %.3f'%(thr[s].mean(),nor[s].mean(),ss[s].mean()))
def logit(X,y,it=30):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9; b+=np.linalg.solve(X.T@(X*W[:,None])+1e-6*np.eye(X.shape[1]),X.T@(y-p))
    p=np.clip(1/(1+np.exp(-X@b)),1e-12,1-1e-12); return -2*np.sum(y*np.log(p)+(1-y)*np.log(1-p))
h1=lambda h:np.column_stack([np.cos(2*np.pi*h/24),np.sin(2*np.pi*h/24)]); h2=lambda h:np.column_stack([np.cos(4*np.pi*h/24),np.sin(4*np.pi*h/24)])
y=thr[s]; cell=((LA[s]+90)//10).astype(int)*36+((LO[s]+180)//10).astype(int)%36; blk=(yr[s]-1976)//5
u,c=np.unique(cell,return_counts=True)
B=np.column_stack([np.ones(s.sum())]+[(cell==v).astype(float) for v in u[c>=30][1:]]+[(blk==k).astype(float) for k in np.unique(blk)[1:]])
d0=logit(B,y)
for lab,h in [('LT',lt[s]),('UT (control)',ut[s])]:
    d12=logit(np.column_stack([B,h1(h),h2(h)]),y); d1=logit(np.column_stack([B,h1(h)]),y)
    print(f'{lab}: LR(h1+h2) {d0-d12:.1f} P {chi2.sf(d0-d12,4):.3g} | 12-h share of LR {(d1-d12)/max(d0-d12,1e-9):.2f}')
for k in range(8):
    m=(lt[s]//3).astype(int)==k; print(f'   LT {3*k:2d}h n {m.sum():5d} thrust {y[m].mean():.3f}')
