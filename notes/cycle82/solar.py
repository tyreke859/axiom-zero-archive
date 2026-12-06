
import sys, numpy as np, warnings; warnings.filterwarnings("ignore")
sys.path.insert(0,"/workspace/axiom-zero/notes/cycle81")
from load import build
SN={}
for l in open("/workspace/axiom-zero/notes/cycle82/SN_m_tot_V2.0_fetched20261206.csv"):
    p=l.split(';'); SN[(int(p[0]),int(p[1])-1)]=float(p[3])
exec(open("/workspace/axiom-zero/notes/cycle82/lr_longmem.py").read().split("nrep=200")[0].split("print(\"observed")[0])
def annualS(end,lag):
    y,tt,e,a=build(end=(end,11)); yrs=np.floor(tt).astype(int); U=np.unique(yrs)
    s=np.array([SN[((yy*12+int(round((x-yy)*12-0.5))-lag)//12,(yy*12+int(round((x-yy)*12-0.5))-lag)%12)] for x,yy in zip(tt,yrs)])
    f=lambda v: np.array([v[yrs==u].mean() for u in U]); return f(s)
out=[]
for lag in (0,6,12,24):
    S_=annualS(2025,lag); X=np.column_stack([X0,S_]); b=np.linalg.lstsq(X,Y,rcond=None)[0]; r=Y-X@b
    out.append((np.sum(r**2),lag)); print(f"SN lag {lag}m: coef {b[-1]*100:.4f} C per 100 SN, RSS {np.sum(r**2):.4f}")
lag=min(out)[1]; S_=annualS(2025,lag)
X0s=np.column_stack([X0,S_])
Xhs=[np.column_stack([X0s,np.clip(t-tau,0,None)]) for tau in taus]
def LRs(y,fam):
    l0,_=prof(X0s,y,fam); return 2*(max(prof(X,y,fam)[0] for X in Xhs)-l0)
obs_s=LRs(Y,'ar1'); ll,phi=prof(X0s,Y,'ar1')
best=max(range(len(taus)),key=lambda k:prof(Xhs[k],Y,'ar1')[0]); bh=np.linalg.lstsq(Xhs[best],Y,rcond=None)[0]
print(f"with SN lag {lag}: null phi {phi:.2f}, LR {obs_s:.2f}, best hinge {taus[best]-0.5:.0f}, pre {bh[1]*10:.3f} post {(bh[1]+bh[-1])*10:.3f} C/dec, SN coef {bh[-2]*100:.4f}/100SN")
bh0=np.linalg.lstsq(Xh[best],Y,rcond=None)[0]; print(f" same hinge without SN: pre {bh0[1]*10:.3f} post {(bh0[1]+bh0[-1])*10:.3f}")
R=R_ar1(phi); Lc=np.linalg.cholesky(R); Xw=np.linalg.solve(Lc,X0s); yw=np.linalg.solve(Lc,Y); b=np.linalg.lstsq(Xw,yw,rcond=None)[0]; rr=yw-Xw@b; s2=rr@rr/n
sims=[X0s@b+np.sqrt(s2)*[email redacted](size=n) for _ in range(200)]
L=np.array([LRs(y,'ar1') for y in sims]); print(f" AR1 null p {(np.sum(L>=obs_s)+1)/201:.3f}")
ll,d=prof(X0s,Y,'fd'); R=R_fd(d); Lc=np.linalg.cholesky(R); Xw=np.linalg.solve(Lc,X0s); yw=np.linalg.solve(Lc,Y); b=np.linalg.lstsq(Xw,yw,rcond=None)[0]; rr=yw-Xw@b; s2=rr@rr/n
sims=[X0s@b+np.sqrt(s2)*[email redacted](size=n) for _ in range(200)]
L=np.array([LRs(y,'ar1') for y in sims]); print(f" fd null d {d:.2f} p {(np.sum(L>=obs_s)+1)/201:.3f}")
