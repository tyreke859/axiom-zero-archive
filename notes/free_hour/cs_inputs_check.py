# E019: re-check of CODATA-2014 Cs inputs (fetched 2026-10-31) -- alpha^-1 from h/m(Cs) Parker 2018
from mpmath import mp, mpf, sqrt
mp.dps=30
c=mpf(299792458); hm=mpf('3.0023694721e-9')
def ainv(R,Are,ArX): return 1/sqrt(2*R/c*ArX/Are*hm)
R14=mpf('10973731.568508'); Are14=mpf('5.48579909070e-4')   # fetched codata2014_allascii.txt
for lab,ar in [("recalled 132.9054519615",mpf('132.9054519615')),("AME2016 132.905451961(8)",mpf('132.905451961'))]:
    print(f"{lab:28s} alpha^-1 = {mp.nstr(ainv(R14,Are14,ar),13)}")
print("published Parker: 137.035999046(27)")
print("shift from Ar 5e-10 u: rel", mp.nstr(mpf('5e-10')/mpf('132.905')/2,3),"in alpha")
