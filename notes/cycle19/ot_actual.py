import numpy as np, fp_jun as F
Eb=13.0; M=1201; x=np.linspace(-2.2,2.2,M); h=x[1]-x[0]
def W2(p,q,n=200001):
    s=np.linspace(0.5/n,1-0.5/n,n); cp=np.cumsum(p)*h; cq=np.cumsum(q)*h; cp/=cp[-1]; cq/=cq[-1]
    return np.mean((np.interp(s,cp,x)-np.interp(s,cq,x))**2)
u1=4*Eb*(-0.5*x**2+0.25*x**4); p0=np.exp(-(u1-u1.min())); p0/=p0.sum()*h
for tau in (2.0,4.0,16.0):
    F.PST=[]; W,dF,st,pr=F.run(tau,0.5,M=M,steps=40000); p1,p4=F.PST[0],F.PST[3]
    b1=W2(p0,p1)/(4*0.25); b2=W2(p1,p4)/(4*0.75)
    print(f"tau={tau}: piecewise OT bound tau*Sigma >= {b1:.3f} (stage1) + {b2:.3f} (stages2-4) = {b1+b2:.3f}; FP actual {tau*(W-dF):.3f}; FP stage1 {tau*st[0][2]:.3f}")
