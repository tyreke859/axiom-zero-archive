import re,numpy as np
def load(f): return np.array([(int(a),float(b),float(c)) for a,b,c in re.findall(r"d=(\d+) meanDev=([-\d.]+) seDev=([\d.]+)",open(f).read())])
A,B=load("runA.out"),load("runB.out")
z=(A[:,1]-B[:,1])/np.hypot(A[:,2],B[:,2]); print("A vs B per-decade diff chi2=%.1f dof=16"%np.sum(z**2))
m=A[:,0]>=6; print("corr of A,B decade patterns (d>=6): r=%.2f"%np.corrcoef(A[m,1],B[m,1])[0,1])
obs=(A[:,1]+B[:,1])/2; se=np.hypot(A[:,2],B[:,2])/2
prof={k:np.loadtxt(f)[:,1] for k,f in [("20_40","real_20_40.txt"),("40_60","real_40_60.txt")]}
NB=240; pred=[]
for d in A[:,0].astype(int):
    lo,hi=d*np.log2(10),(d+1)*np.log2(10); l=np.linspace(lo,hi,200001)[:-1]; w=2**(l-lo)
    p=prof["20_40"] if hi<=41 else prof["40_60"]
    v=p[((l-np.floor(l))*NB).astype(int)]; pred.append(np.sum(w*v)/np.sum(w))
pred=np.array(pred)
m=(A[:,0]>=6)
dev_o=obs[m]-np.average(obs[m],weights=1/se[m]**2); dev_p=pred[m]-pred[m].mean()
print("d  obs  se  pred(frac-profile)")
for d,o,s,p in zip(A[m,0].astype(int),obs[m],se[m],pred[m]): print(d,round(o,4),round(s,4),round(p,4))
print("corr obs vs pred (d>=6): r=%.2f"%np.corrcoef(obs[m],pred[m])[0,1])
r=obs[m]-(pred[m]-pred[m].mean()); w=1/se[m]**2; c=np.sum(w*r)/w.sum()
c0=np.sum(w*obs[m])/w.sum()
print("const-fit chi2 raw=%.1f, after subtracting frac-profile prediction=%.1f (dof 12)"%(np.sum(w*(obs[m]-c0)**2),np.sum(w*(r-c)**2)))
