
import sys, warnings; sys.path.insert(0,"/workspace/axiom-zero/notes/cycle81")
warnings.filterwarnings("ignore")
exec(open("/workspace/axiom-zero/notes/cycle81/annual.py").read().split("for end in")[0])
rng=np.random.default_rng(813)
# fixed-memory sensitivity: AR(1) phi fixed at given value both in GLS and in null simulation (sd matched to residual variance)
def run_fixed(label,Y,t,cov,taus,phi,nb=1000):
    X0=np.column_stack([np.ones_like(t),t-2000]+cov); b0=np.linalg.lstsq(X0,Y,rcond=None)[0]; r=Y-X0@b0
    s2=np.var(r)*(1-phi**2)
    F,tau,b=scan(Y,X0,t,taus,phi,s2); n=len(Y); Fs=[]
    for i in range(nb):
        e=rng.normal(0,np.sqrt(s2),n+100); z=np.zeros(n+100)
        for k in range(1,n+100): z[k]=phi*z[k-1]+e[k]
        ys=X0@b0+z[100:]; Fs.append(scan(ys,X0,t,taus,phi,s2)[0])
    Fs=np.array(Fs); print(f"{label} phi={phi}: best tau {tau-0.5:.0f} post {(b[1]+b[-1])*10:.3f} supF {F:.2f} p {(np.sum(Fs>=F)+1)/(nb+1):.3f}")
for end in (2023,2025):
    taus=np.arange(1985.5,end-4+0.6,1.0); Y,t,E,Aa=annual(end)
    for phi in (0.3,0.5,0.7,0.8):
        run_fixed(f"annual 1970-{end} ENSO+AOD",Y,t,[E,Aa],taus,phi)
# leave-out: drop 2023-2024 (anomalous years) from 1970-2025 ENSO+AOD fit
Y,t,E,Aa=annual(2025); m=~np.isin(np.floor(t),[2023,2024])
X0=np.column_stack([np.ones_like(t),t-2000,E,Aa])[m]
import numpy.linalg as la
for tau in (2010.5,2014.5):
    X1=np.column_stack([X0,np.clip(t[m]-tau,0,None)]); b=la.lstsq(X1,Y[m],rcond=None)[0]; print("drop 2023-24, tau",tau-0.5,"pre",round(b[1]*10,3),"post",round((b[1]+b[-1])*10,3))
# residual of 2023, 2024 from 1970-2022 linear ENSO+AOD fit
Y2,t2,E2,A2=annual(2025); m2=t2<2023
Xa=np.column_stack([np.ones_like(t2),t2-2000,E2,A2]); b=la.lstsq(Xa[m2],Y2[m2],rcond=None)[0]; r=Y2-Xa@b
print("resid sd 1970-2022", r[m2].std().round(3), "resid 2023,2024,2025:", r[~m2].round(3))
