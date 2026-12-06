# Effect of the tenth-order QED coefficient A1^(10) on alpha inferred from electron g-2.
# a_e(QED, mass-indep) = sum C_{2n} (alpha/pi)^n ; only the derivative and the C10 term matter here.
import numpy as np
ainv0 = 137.035999166          # Fan et al. 2023 headline, uses AHKN2019 C10 = 6.737
a = 1/ainv0; x = a/np.pi
C = {1:0.5, 2:-0.328478965579193, 3:1.181241456587, 4:-1.912245764, 5:6.737}
# d a_e / d alpha  (mass-dependent, hadronic, weak terms change derivative negligibly)
dadal = sum(n*c*x**(n-1)/np.pi for n,c in C.items())
dadainv = -dadal * a**2          # d a_e / d(alpha^-1)
def shift_ainv(C10_new, C10_old=6.737):
    dae = (C10_new-C10_old)*x**5   # change in theory a_e at fixed alpha
    # need theory unchanged at measured a_e -> alpha^-1 shifts by -dae / dadainv
    return -dae/dadainv
cases = {"Volkov2019 total (CODATA's alt)":5.863, "CODATA2022 compromise":6.08,
         "AHKN2024 revised: 6.800-0.93042":6.800-0.93042, "Volkov2024 total":5.891}
print(f"(alpha/pi)^5 = {x**5:.4e};  a_e per unit C10 = {x**5:.3e}")
res={}
for k,v in cases.items():
    d=shift_ainv(v); res[k]=ainv0+d
    print(f"{k:38s} C10={v:.3f}  d(alpha^-1)={d*1e9:+.2f}e-9  -> alpha^-1 = {ainv0+d:.9f}  ({d/ainv0*1e9:+.3f} ppb)")
# tensions vs Cs, Rb (sigma of g-2 route kept at 15e-9; C10 unc adds ~0.128*x^5 -> small)
Cs=(137.035999046,27e-9); Rb=(137.035999206,11e-9); sg=15e-9
for k,val in [("Fan headline (AHKN2019)",ainv0)]+list(res.items()):
    t=lambda m:(val-m[0])/np.hypot(m[1],sg)
    print(f"{k:38s}  vs Cs {t(Cs):+.1f} sigma   vs Rb {t(Rb):+.1f} sigma")
