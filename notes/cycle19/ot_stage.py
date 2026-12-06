# Lower bound on dissipation of stages 2-4 (duration 3tau/4) given the stage-1 end state:
# Sigma >= W2^2/(Dt * Delta t) (overdamped OT bound, kT=1), Dt=4 in these units.
# Compare: whole-cycle bound W2^2(p0 -> p_final)/(Dt*tau).
import numpy as np, sys
sys.path.insert(0,'.')
import fp_jun as F
Eb=13.0
x=np.linspace(-2.2,2.2,4001); h=x[1]-x[0]
def eq(u): p=np.exp(-(u-u.min())); return p/(p.sum()*h)
u1=4*Eb*(-0.5*x**2+0.25*x**4)
p0=eq(u1)
pfin=np.where(x>0,p0,0); pfin/=pfin.sum()*h
pg0=eq(4*Eb*0.25*x**4)   # equilibrated state at g=0, f=0
def W2(p,q,n=200001):
    s=np.linspace(0.5/n,1-0.5/n,n)
    cp=np.cumsum(p)*h; cq=np.cumsum(q)*h; cp/=cp[-1]; cq/=cq[-1]
    return np.mean((np.interp(s,cp,x)-np.interp(s,cq,x))**2)
w_all=W2(p0,pfin); w_23=W2(pg0,pfin); w_1=W2(p0,pg0)
print(f"W2^2 p0->pfin = {w_all:.4f}; slow-limit tau*Sigma_min(whole cycle) = {w_all/4:.4f}")
print(f"W2^2 p(g=0 eq)->pfin = {w_23:.4f}; tau*Sigma_min(stages 2-4, 3tau/4) = {w_23/(4*0.75):.4f}")
print(f"W2^2 p0->p(g=0 eq) = {w_1:.4f}; tau*Sigma_min(stage 1, tau/4) = {w_1/(4*0.25):.4f}")
# Use actual FP state at end of stage 1 for tau=4 and 16
for tau in (4.0,16.0):
    # rerun stage 1 only
    import numpy as np
    M=1201; xx=np.linspace(-2.2,2.2,M); hh=xx[1]-xx[0]
    W,dF,st,pr=F.run(tau,0.5,M=M,steps=40000)
    print(f"tau={tau}: FP stage tau*Sigma = {[round(tau*s[2],3) for s in st]}; stages2-4 sum = {tau*sum(s[2] for s in st[1:]):.3f}")
