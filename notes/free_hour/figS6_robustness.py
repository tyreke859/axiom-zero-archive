# E019: robustness of my Fig. S6 f-estimate (Parker 2018 two-beam check) to (i) error correlation rho
# between the apodized/unapodized points and (ii) my assumed unapodized total beam correction G_un.
# Inputs: my digitisation (alpha_recompute.py s8), x1e-9 on 1/alpha. G_Cs = 2.60 ppb (Parker budget, retrieved).
import math
a_m,a_s = -93.1,27.1; u_m,u_s = -50.7,46.3; G_Cs=2.60; f_close=1.168/G_Cs
dd=(u_m-a_m)/137.036
print(f"note: apodized bar {a_s} e-9 == Parker's total quoted 27e-9 -> bars likely include shared systematics (my inference)")
print(f"f needed to close gap via Cs beam term alone: {f_close:.2f}")
print(" rho  G_un |   f     sf  | z(f=0) z(f=fclose)")
for G_un in (0.6,1.13,1.6,2.0):
    for rho in (0.0,0.3,0.5,0.58):
        sd=math.sqrt(a_s**2+u_s**2-2*rho*a_s*u_s)/137.036
        dG=G_Cs-G_un; f=dd/dG; sf=sd/dG
        print(f" {rho:4.2f} {G_un:4.2f} | {f:+.2f}  {sf:.2f} | {abs(f)/sf:5.1f}  {abs(f_close-f)/sf:5.1f}")
# minimum achievable sd (rho = a_s/u_s minimises variance): sd_min = u_s*sqrt(1-rho^2)
r=a_s/u_s; print(f"min sd at rho={r:.2f}: {u_s*math.sqrt(1-r*r)/137.036:.2f} ppb (diff = {dd:.2f} ppb)")
