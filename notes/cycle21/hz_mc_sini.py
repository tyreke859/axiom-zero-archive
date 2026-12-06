#!/usr/bin/env python3
"""Variants on hz_mc.py: (C) Msini planets get isotropic inclination, M=Msini/sin i, R from
Chen & Kipping 2017 piecewise mean relation (terran 0.279 below 2.04 Me, neptunian 0.589 above,
continuous), plus CK intrinsic scatter (terran 4.03%, neptunian 14.6% in R; from CK 2017 Table 1 as
recalled, NOT re-verified this cycle -> also run with zero scatter). Other planets as variant A.
(D) Teff floor lowered 2600->2500 K (extrapolates Kopparapu formula; shows TRAPPIST-1 effect)."""
import csv, numpy as np
rng=np.random.default_rng(7)
HZ={"rg":(1.107,1.332e-4,1.580e-8,-8.308e-12,-1.931e-15),"mg":(0.356,6.171e-5,1.698e-9,-3.198e-12,-5.575e-16),
    "rv":(1.776,2.136e-4,2.533e-8,-1.332e-11,-3.097e-15),"em":(0.320,5.547e-5,1.526e-9,-2.874e-12,-5.011e-16)}
def s(k,T):
    s0,a,b,c,d=HZ[k];t=T-5780.;return s0+a*t+b*t**2+c*t**3+d*t**4
C1=10**0.00346; MT=2.04; C2=C1*MT**0.279/MT**0.589
def ck(M): return np.where(M<MT,C1*M**0.279,C2*M**0.589)
def f(x):
    try: return float(x)
    except: return None
rows=list(csv.DictReader(open("arch.csv"))); N=4000
def sn(v,e1,e2):
    if v is None: return None
    if e1 is None and e2 is None: return np.full(N,v)
    e1=abs(e1 if e1 is not None else e2); e2=abs(e2 if e2 is not None else e1); z=rng.standard_normal(N); return v+np.where(z>0,z*e1,z*e2)
def run(sini=False,scatter=False,tfloor=2600):
    tot={k:np.zeros(N) for k in("c","o","cb")}; per=[]
    for r in rows:
        R=f(r["pl_rade"]);T=f(r["st_teff"])
        if R is None or T is None: continue
        if sini and r["pl_bmassprov"]=="Msini" and r["pl_radeerr1"]=="":
            Ms=sn(f(r["pl_bmasse"]),f(r.get("pl_bmasseerr1")),None) if False else np.full(N,f(r["pl_bmasse"]))
            cosi=rng.uniform(0,1,N); Mt=Ms/np.sqrt(1-cosi**2)
            Rs=ck(Mt)
            if scatter: Rs=Rs*(1+np.where(Mt<MT,0.0403,0.146)*rng.standard_normal(N))
        else: Rs=sn(R,f(r["pl_radeerr1"]),f(r["pl_radeerr2"]))
        Ts=sn(T,f(r["st_tefferr1"]),f(r["st_tefferr2"]))
        I=f(r["pl_insol"])
        if I is not None and I>0: Is=sn(I,f(r["pl_insolerr1"]),f(r["pl_insolerr2"]))
        else:
            L=f(r["st_lum"]);A=f(r["pl_orbsmax"])
            if L is None or A is None or A<=0: continue
            Is=10**sn(L,f(r["st_lumerr1"]),f(r["st_lumerr2"]))/np.clip(sn(A,f(r["pl_orbsmaxerr1"]),f(r["pl_orbsmaxerr2"])),1e-6,None)**2
        inT=(Ts>=tfloor)&(Ts<=7200); Tc=np.clip(Ts,tfloor,7200); rad=(Rs>=.5)&(Rs<=1.5)
        c=inT&rad&(Is<=s("rg",Tc))&(Is>=s("mg",Tc)); o=inT&rad&(Is<=s("rv",Tc))&(Is>=s("em",Tc)); cb=c&(Ts>=4800)&(Ts<=6300)
        tot["c"]+=c;tot["o"]+=o;tot["cb"]+=cb
        if c.mean()>0.02: per.append((r["pl_name"],round(c.mean(),2)))
    return {k:(round(v.mean(),2),np.percentile(v,[5,95]).tolist()) for k,v in tot.items()},per
for lab,kw in [("A baseline",{}),("C sini",dict(sini=True)),("C sini+CKscatter",dict(sini=True,scatter=True)),("D Tfloor2500",dict(tfloor=2500)),("C+D",dict(sini=True,scatter=True,tfloor=2500))]:
    t,per=run(**kw); print(lab,t)
    if lab in("C sini+CKscatter","D Tfloor2500"): print("   ",[p for p in per if p[1]<0.97 or "TRAPPIST" in p[0]])
# expected radius inflation for Msini planets
cosi=rng.uniform(0,1,200000); fac=1/np.sqrt(1-cosi**2)
print("1/sin i median %.3f mean(clipped<100) %.3f P(>1.5x) %.3f"%(np.median(fac),fac[fac<100].mean(),(fac>1.5).mean()))
for M in (1.05,1.36,2.3,2.7):
    R=ck(M*fac); print(M,"R0=%.3f medR=%.3f P(R>1.5)=%.3f"%(ck(np.array(M)),np.median(R),(R>1.5).mean()))
