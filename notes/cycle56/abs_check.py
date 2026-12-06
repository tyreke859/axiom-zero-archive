
import numpy as np, glob
fs=glob.glob('/workspace/axiom-zero/notes/cycle55/ak/Ensembles/ARCHEO_CORE_ENS_*.txt')
T=[];G=[]
for f in fs:
    a=open(f).read().split('\n'); T.append(float(a[0])); G.append(np.vstack([np.array(r.split(),float) for r in a[1:4]]))
o=np.argsort(T); T=np.array(T)[o]; G=np.array(G)[o]/1000.0   # uT, (nt,3,256)
np.save('G.npy',G); np.save('T.npy',T)
s=(2800/6371.2)**3; aDP=28.66*s; tau=183.22; g0=-426.33*s
rho=lambda d:(1+d/tau)*np.exp(-d/tau)
print('prior surface: mean g10 %.3f, sd %.3f uT; rho(50)=%.3f rho(100)=%.3f; sd(dg10,100y)=%.3f uT'%(g0,aDP,rho(50),rho(100),aDP*np.sqrt(2*(1-rho(100)))))
idx={t:i for i,t in enumerate(T)}
eras=[(-6000,-3000),(-3000,0),(0,1000),(1000,1500),(1500,1850),(1850,1950)]
for a,b in eras:
    st=[t for t in np.arange(a,b,50) if t+100<=1950 and t in idx and t+100 in idx]
    ws=[];ms=[];dsd=[];dmean=[];eq=[]
    for t in st:
        g=G[idx[t]]; g2=G[idx[t+100]]
        ws.append(g[0].std()); ms.append(g[0].mean()); eq.append(np.sqrt(g[1]**2+g[2]**2).mean())
        d=g2[0]-g[0]; dsd.append(d.std()); dmean.append(d.mean())
    for c in range(3):
        pass
    print(f'{a:6d}..{b:5d}: mean g10 {np.mean(ms):7.2f}  post sd g10 {np.mean(ws):.3f} (prior {aDP:.3f})  within-ens sd dg10 {np.sqrt(np.mean(np.square(dsd))):.3f} (prior {aDP*np.sqrt(2*(1-rho(100))):.3f}) max {np.max(dsd):.3f}  sd of ens-mean dg10 {np.std(dmean):.3f}  mean|eq| {np.mean(eq):.2f}')
# also g11/h11 posterior sd early
for c,nm in ((1,'g11'),(2,'h11')):
    i=idx[-6000]; print(nm,'sd at -6000',G[i,c].std().round(3),' at 1000',G[idx[1000],c].std().round(3))
# lag corr of deviations of g10
D=G[:,0,:]-G[:,0,:].mean(1,keepdims=True)
sel=(T>=-6000)&(T<=1500)
for lag in (50,100,200):
    k=int(np.where(T==T[0]+lag)[0][0]) if (T[0]+lag) in idx else None
    # T step
    step=np.median(np.diff(T)); L=int(round(lag/step))
    a=D[:-L][sel[:-L]]; b=D[L:][sel[:-L]]
    print('g10 dev lag',lag,'corr %.3f'%np.corrcoef(a.ravel(),b.ravel())[0,1],' prior %.3f'%rho(lag))
print('T step',np.median(np.diff(T)))
