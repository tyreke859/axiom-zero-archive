import csv,glob,numpy as np,datetime as dt
from scipy.stats import chi2
exec(open('/workspace/axiom-zero/notes/cycle107/s2_models.py').read().split("A=(NET=='us')")[0].replace("from global_land_mask import globe","").replace("D=np.load('arrays.npz'","D=np.load('/workspace/axiom-zero/notes/cycle107/arrays.npz'"))
R=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle100/glob_*.csv')):
    for r in csv.DictReader(open(f)):
        if r['type']!='earthquake' or not r['mag']: continue
        t=dt.datetime.strptime(r['time'][:19],'%Y-%m-%dT%H:%M:%S').replace(tzinfo=dt.timezone.utc)
        R.append((t.timestamp(),float(r['depth']) if r['depth'] else np.nan,r['magSource'].lower(),r['magType'].lower(),r['depthError']))
R.sort(key=lambda x:x[0])
ts2=np.array([x[0] for x in R]); assert len(ts2)==len(TS) and np.allclose(ts2,TS)
DEP=np.array([x[1] for x in R]); MS=np.array([x[2] for x in R]); MTY=np.array([x[3] for x in R])
print('Y==mw* check:',np.mean((np.char.startswith(MTY,'mw'))==(Y>0.5)))
def lrtest(s,y,lab):
    B=base(s); dB,_=logit(np.column_stack([B,H(UT[s])]),y); dBL,b=logit(np.column_stack([B,H(UT[s]),H(LT[s])]),y)
    mo=(LT[s]>=6)&(LT[s]<12)
    lr=dB-dBL; print(f'{lab:40s} n {s.sum():6d} rate {y.mean():.4f} LT|UT LR {lr:5.1f} P {chi2.sf(lr,4):.3g} morning-rest {y[mo].mean()-y[~mo].mean():+.4f}'); return chi2.sf(lr,4)
A=(NET=='us')&(MAG>=4.5)&(MAG<5.5)&MAIN
print('== LS2 Mw source carrier (M5.0-5.5 decl)')
s=A&(MAG>=5.0-1e-9)
src=MS[s&(Y>0.5)]; u,c=np.unique(src,return_counts=True); print(dict(zip(u,c)))
lrtest(s,Y[s],'any Mw')
for S in u[c>=100]: lrtest(s,((Y>0.5)&(MS==S))[s].astype(float),'Mw from '+S)
print('-- eras 2007-13 + 2021-23 only')
se=s&(((YR>=2007)&(YR<=2013))|((YR>=2021)&(YR<=2023)))
lrtest(se,Y[se],'any Mw (eras)')
for S in u[c>=100]: lrtest(se,((Y>0.5)&(MS==S))[se].astype(float),'Mw from '+S+' (eras)')
print('== LS3 fixed depth')
fx=np.isin(np.round(DEP,2),[10.0,33.0,35.0])
print('fixed share overall',fx[A].mean())
lrtest(A,fx[A].astype(float),'fixed depth M4.5-5.5 decl')
lrtest(A&(MAG>=5.0-1e-9),fx[A&(MAG>=5.0-1e-9)].astype(float),'fixed depth M5.0-5.5 decl')
lrtest(A&(MAG<5.0-1e-9),fx[A&(MAG<5.0-1e-9)].astype(float),'fixed depth M4.5-5.0 decl')
for k in range(8):
    m=A&((LT//3).astype(int)==k); print(f'   LT {3*k:2d}-{3*k+3:2d}h fixed {fx[m].mean():.4f}  Mw {Y[m].mean():.4f}')
print('== LS4 fortnightly lunar modulation of counts')
jd=TS/86400.0+2440587.5; th=2*np.pi*(((jd-2451550.1)/29.530588853)%1.0)
for lab,m in [('M4.5-4.7',A&(MAG<4.7-1e-9)),('M4.7-5.0',A&(MAG>=4.7-1e-9)&(MAG<5.0-1e-9)),('M5.0-5.2',A&(MAG>=5.0-1e-9)&(MAG<5.2-1e-9)),('M5.2-5.5',A&(MAG>=5.2-1e-9))]:
    for k in (1,2):
        z=np.exp(1j*k*th[m]); N=m.sum(); D=abs(z.sum())**2/N
        print(f'{lab} k={k}: N {N} Schuster p {np.exp(-D):.3g} cos-coef {2*z.real.mean():+.4f} sin-coef {2*z.imag.mean():+.4f}')
