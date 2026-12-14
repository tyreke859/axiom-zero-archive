import csv,glob,numpy as np,datetime as dt
from scipy.stats import chi2
rows=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle100/glob_*.csv')):
    for r in csv.DictReader(open(f)):
        if r['type']!='earthquake' or r['net']!='us' or not r['mag']: continue
        m=float(r['mag'])
        if not (4.5<=m<5.5): continue
        t=dt.datetime.strptime(r['time'][:19],'%Y-%m-%dT%H:%M:%S')
        rows.append((t,float(r['longitude']),m,r['magType'].lower()))
print('n',len(rows))
t=[r[0] for r in rows]; lon=np.array([r[1] for r in rows]); mag=np.array([r[2] for r in rows])
y=np.array([r[3].startswith('mw') for r in rows],float)
ut=np.array([x.hour+x.minute/60 for x in t]); lt=(ut+lon/15)%24; yr=np.array([x.year for x in t])
wd=np.array([x.weekday() for x in t])
def logit(X,y,it=40):
    b=np.zeros(X.shape[1])
    for _ in range(it):
        p=1/(1+np.exp(-X@b)); W=p*(1-p)+1e-9; b+=np.linalg.solve(X.T@(X*W[:,None])+1e-6*np.eye(X.shape[1]),X.T@(y-p))
    p=np.clip(1/(1+np.exp(-X@b)),1e-12,1-1e-12); return -2*np.sum(y*np.log(p)+(1-y)*np.log(1-p))
H=lambda h:np.column_stack([np.cos(2*np.pi*h/24),np.sin(2*np.pi*h/24),np.cos(4*np.pi*h/24),np.sin(4*np.pi*h/24)])
sec=((lon+180)//45).astype(int)%8; blk=(yr-2000)//5
base=np.column_stack([np.ones(len(y)),mag]+[(blk==k).astype(float) for k in range(1,6)]+[(sec==k).astype(float) for k in range(1,8)])
d0=logit(base,y); dU=logit(np.column_stack([base,H(ut)]),y); dL=logit(np.column_stack([base,H(lt)]),y); dUL=logit(np.column_stack([base,H(ut),H(lt)]),y)
print('mw share %.3f'%y.mean())
print('UT given LT: LR %.1f P %.2e | LT given UT: LR %.1f P %.2e'%(dL-dUL,chi2.sf(dL-dUL,4),dU-dUL,chi2.sf(dU-dUL,4)))
print('UT alone LR %.1f | LT alone LR %.1f'%(d0-dU,d0-dL))
for k in range(8):
    m=(ut//3).astype(int)==k; m2=(lt//3).astype(int)==k
    print('  3h bin %2d: UT n %5d mw %.3f | LT n %5d mw %.3f'%(3*k,m.sum(),y[m].mean(),m2.sum(),y[m2].mean()))
print('weekday mw %.3f weekend %.3f'%(y[wd<5].mean(),y[wd>=5].mean()))
