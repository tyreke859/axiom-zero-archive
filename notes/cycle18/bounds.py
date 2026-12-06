# Cycle 18 (T09/H9.2): Proesmans-Ehrich-Bechhoefer 2020 finite-time bounds for Jun 2014's potential.
# V0(x) = Eb*((x/xm)^2-1)^2, Eb in kT. Units: lengths in xm.
import numpy as np, json
from scipy.integrate import quad
from scipy.interpolate import interp1d
def stats(Eb):
    x=np.linspace(-2.2,2.2,400001); w=np.exp(-Eb*(x**2-1)**2); w/=np.trapezoid(w,x)
    var=np.trapezoid(w*x**2,x)
    F0=np.cumsum(w)*(x[1]-x[0]); F0/=F0[-1]
    # local-equilibrium target: 2*p0 on x<0, CDF Fleq = min(2F0,1)
    # optimal 1D map Gamma = Fleq^{-1}(F0(x)); W2^2 = int_0^1 (Q0(u)-Qleq(u))^2 du
    u=np.linspace(1e-7,1-1e-7,200001)
    Q0=np.interp(u,F0,x)
    Qleq=np.interp(u/2,F0,x)   # Fleq(y)=2F0(y) for y<0 -> Qleq(u)=Q0(u/2)
    W2=np.trapezoid((Q0-Qleq)**2,u)
    return var, W2
out={}
for Eb in [4,8,10,12,13,20,50]:
    var,W2=stats(Eb)
    out[Eb]=dict(var_over_xm2=var, W2_over_xm2=W2, slow_coef_in_Var_over_Dtau=W2/var)
    print(f"Eb={Eb}: Var/xm^2={var:.5f}  W2^2/xm^2={W2:.5f}  slow-limit (W-ln2)*Dtau/Var={W2/var:.4f}")
# Jun 2014 Table I: <W>/kT = ln2 + a/tau, tau in tau0=(2xm)^2/D, a=1.39
var13=out[13]['var_over_xm2']
a=1.39
coef=a*4/var13
print(f"Jun a=1.39 (tau0 units) -> coefficient in Var/(D tau) units = {coef:.3f} (Proesmans Table I: 5.67)")
print(f"ratio to slow-limit optimum = {coef/out[13]['slow_coef_in_Var_over_Dtau']:.3f} (Proesmans: 3.11)")
# Express optimum in Jun's tau0 units: a_opt = W2^2/xm^2 /4
print(f"optimal a in tau0 units = {out[13]['W2_over_xm2']/4:.4f}; fast-limit lower bound a = Var/(2*4xm^2)= {var13/8:.4f}")
json.dump(out,open('bounds.json','w'),indent=1)
