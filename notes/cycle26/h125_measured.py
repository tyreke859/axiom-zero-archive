#!/usr/bin/env python3
"""T12 / H12.2: Monte Carlo of conservative/optimistic HZ + 0.5-1.5 Re membership
using NASA Exoplanet Archive pscomppars error columns (arch.csv, fetched 2026-11-10 ~7:56 PM PST).
Kopparapu 2014 1 Me coefficients (verified vs arXiv:1404.5292 source Table 1 this cycle).
Errors: split-normal from err1 (upper, >0) / err2 (lower, <0). Missing errors -> fallback
fractional sigma (variant A: none = point value; variant B: rade 10%, insol 15%, teff 100 K, lum 10%, a 3%)."""
import csv, sys, json
import numpy as np
rng = np.random.default_rng(20261110)
HZ = {"rv":(1.776,2.136e-4,2.533e-8,-1.332e-11,-3.097e-15),
      "rg":(1.107,1.332e-4,1.580e-8,-8.308e-12,-1.931e-15),
      "mg":(0.356,6.171e-5,1.698e-9,-3.198e-12,-5.575e-16),
      "em":(0.320,5.547e-5,1.526e-9,-2.874e-12,-5.011e-16)}
def seff(k,T):
    s0,a,b,c,d=HZ[k]; t=T-5780.0
    return s0+a*t+b*t**2+c*t**3+d*t**4
def f(x):
    try: return float(x)
    except: return None
rows=[r for r in csv.DictReader(open("arch.csv")) if "CALC" not in r["pl_rade_reflink"].upper()]
N=4000
FB=dict(rade=0.10,insol=0.15,teff=100.0,lum=0.10,a=0.03)
def draw(v,e1,e2,fb,absolute=False):
    if v is None: return None
    if e1 is None and e2 is None:
        if fb is None: return np.full(N,v)
        s=fb if absolute else fb*abs(v); e1,e2=s,-s
    e1=abs(e1) if e1 is not None else abs(e2); e2=abs(e2) if e2 is not None else e1
    z=rng.standard_normal(N)
    return v+np.where(z>0,z*e1,z*e2)
def run(fallback):
    res=[]
    for r in rows:
        R=f(r["pl_rade"]); T=f(r["st_teff"])
        if R is None or T is None: continue
        fbR=None if not fallback else FB["rade"]
        Rs=draw(R,f(r["pl_radeerr1"]),f(r["pl_radeerr2"]),fbR)
        Ts=draw(T,f(r["st_tefferr1"]),f(r["st_tefferr2"]),None if not fallback else FB["teff"],absolute=True)
        I=f(r["pl_insol"]); src="insol"
        if I is not None and I>0:
            Is=draw(I,f(r["pl_insolerr1"]),f(r["pl_insolerr2"]),None if not fallback else FB["insol"])
        else:
            L=f(r["st_lum"]); A=f(r["pl_orbsmax"])
            if L is None or A is None or A<=0: continue
            src="L/a2"
            Ls=draw(L,f(r["st_lumerr1"]),f(r["st_lumerr2"]),None if not fallback else 0.0434,absolute=True)  # 10% in L = 0.0434 dex
            As=draw(A,f(r["pl_orbsmaxerr1"]),f(r["pl_orbsmaxerr2"]),None if not fallback else FB["a"])
            Is=10**Ls/np.clip(As,1e-6,None)**2
        Tc=np.clip(Ts,2600,7200)
        inT=(Ts>=2600)&(Ts<=7200)
        cons=inT&(Is<=seff("rg",Tc))&(Is>=seff("mg",Tc))
        opt=inT&(Is<=seff("rv",Tc))&(Is>=seff("em",Tc))
        rad=(Rs>=0.5)&(Rs<=1.5)
        bry=(Ts>=4800)&(Ts<=6300)
        pc=(cons&rad).mean(); po=(opt&rad).mean(); pb=(cons&rad&bry).mean(); pbo=(opt&rad&bry).mean()
        # point classification
        Ip=I if (I is not None and I>0) else 10**f(r["st_lum"])/f(r["pl_orbsmax"])**2
        pt_c= 2600<=T<=7200 and seff("mg",T)<=Ip<=seff("rg",T) and 0.5<=R<=1.5
        if pc>0 or po>0 or pt_c:
            res.append(dict(name=r["pl_name"],R=R,T=T,I=round(Ip,3),src=src,mprov=r["pl_bmassprov"],
              hasRerr=r["pl_radeerr1"]!="",hasIerr=r["pl_insolerr1"]!="",
              pt_cons=pt_c,p_cons=round(pc,3),p_opt=round(po,3),p_cons_bry=round(pb,3),p_opt_bry=round(pbo,3),
              _c=cons&rad,_o=opt&rad,_b=cons&rad&bry,_bo=opt&rad&bry))
    out={}
    for k,key in [("cons","_c"),("opt","_o"),("cons_bryT","_b"),("opt_bryT","_bo")]:
        tot=np.sum([x[key] for x in res],axis=0) if res else np.zeros(N)
        out[k]=dict(mean=float(tot.mean()),p5=float(np.percentile(tot,5)),p50=float(np.median(tot)),p95=float(np.percentile(tot,95)),
                    P0=float((tot==0).mean()))
    out["n_point_cons"]=sum(x["pt_cons"] for x in res)
    out["planets"]=[{k:v for k,v in x.items() if not k.startswith("_")} for x in sorted(res,key=lambda x:-x["p_cons"])]
    return out
A=run(False); B=run(True)
json.dump(dict(no_fallback=A,fallback=B),open("h125_measured.json","w"),indent=1,default=bool)
for nm,o in [("A no-fallback",A),("B fallback",B)]:
    print(nm,"point cons:",o["n_point_cons"])
    for k in ["cons","opt","cons_bryT","opt_bryT"]: print("  ",k,o[k])
print("\nplanets (A) with p_cons>0.02 or point member:")
for x in A["planets"]:
    if x["p_cons"]>0.02 or x["pt_cons"] or x["p_cons_bry"]>0 or x["p_opt_bry"]>0.02:
        print(f'{x["name"]:22s} R={x["R"]:.2f}{"" if x["hasRerr"] else "*"} T={x["T"]:.0f} I={x["I"]:.3f}{"" if x["hasIerr"] else "*"} {x["src"]:5s} {x["mprov"][:14]:14s} pt={int(x["pt_cons"])} pc={x["p_cons"]:.2f} po={x["p_opt"]:.2f} pcB={x["p_cons_bry"]:.2f} poB={x["p_opt_bry"]:.2f}')
