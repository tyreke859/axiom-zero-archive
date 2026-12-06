#!/usr/bin/env python3
"""Cycle 17 / T11 H11.6 part (b): driven Poisson branching (immigration h/step),
frames of k steps, avalanche = run of nonempty frames (Beggs 2003 definition).
Runs ./binning (C). Reports lifetime OLS slope L2-12, size OLS slope S2-60,
gamma from <S|L> on L2-12, and mean events per step m=h/(1-sigma)."""
import subprocess, json, numpy as np
STEPS=200_000_000
def run(sig,h,k,seed):
    out=subprocess.run(["./binning",str(sig),str(h),str(STEPS),str(k),str(seed)],capture_output=True,text=True).stdout
    L={};S={};head=out.splitlines()[0]
    for ln in out.splitlines()[1:]:
        p=ln.split()
        if p[0]=="L": L[int(p[1])]=(float(p[2]),float(p[3]))
        else: S[int(p[1])]=float(p[2])
    n=sum(v[0] for v in L.values())
    def sl(d,lo,hi,f):
        x=[i for i in range(lo,hi+1) if i in d and f(d[i])>0]
        return float(np.polyfit(np.log(x),np.log([f(d[i]) for i in x]),1)[0])
    return {"head":head,"n_av":n,"tau_t_L2_12":sl(L,2,12,lambda v:v[0]),"tau_S2_60":sl(S,2,60,lambda v:v),
            "gamma_L2_12":-sl(L,2,12,lambda v:v[1]/v[0]) if False else float(np.polyfit(np.log(range(2,13)),np.log([L[i][1]/L[i][0] for i in range(2,13)]),1)[0])}
res=[]
for sig in (0.9,0.95,0.99):
    for h in (0.002,0.01,0.05):
        for k in (1,2,4,8):
            r=run(sig,h,k,17); r.update(sigma=sig,h=h,k=k,m=h/(1-sig)); res.append(r)
            print(f"sig {sig} h {h} m {h/(1-sig):.3g} k {k}  nav {r['n_av']:.0f}  tau_t {r['tau_t_L2_12']:.3f}  tau {r['tau_S2_60']:.3f}  gamma {r['gamma_L2_12']:.3f}  | {r['head'].split('frac_nonempty')[1]}",flush=True)
json.dump(res,open("driven.json","w"),indent=1)
