#!/usr/bin/env python3
"""Cycle 17 / T11 H11.6 part (a): isolated Poisson GW avalanches (no merging),
lifetime T in generations; frames of k generations with uniform random phase;
frame-lifetime L = floor((phase+T-1)/k)+1. Also exact route via q_t recursion.
Seed 20261110."""
import json, numpy as np
rng=np.random.default_rng(20261110)
def exact_PT(sig,tmax=20000):
    q=np.empty(tmax+1); q[0]=0.0
    for t in range(1,tmax+1): q[t]=np.exp(sig*(q[t-1]-1)) if t>1 else np.exp(-sig)
    # P(T<=t)=q[t]; q[1]=e^{-sig}
    p=np.diff(np.concatenate([[0.0],q[1:]]))  # p[t-1]=P(T=t)
    return p  # index 0 -> T=1
def frame_dist(p,k):
    # P(L=l)=sum_T P(T) * (1/k) sum_phase 1[floor((ph+T-1)/k)+1==l]
    tmax=len(p); out={}
    T=np.arange(1,tmax+1)
    PL=np.zeros(tmax//k+3)
    for ph in range(k):
        L=(ph+T-1)//k+1
        np.add.at(PL,L,p/k)
    return PL
def ols(lo,hi,PL):
    l=np.arange(lo,hi+1); y=PL[lo:hi+1]
    return float(np.polyfit(np.log(l),np.log(y),1)[0])
res={}
for sig in (1.0,0.95,0.90):
    p=exact_PT(sig)
    for k in (1,2,3,4,8):
        PL=frame_dist(p,k)
        res[f"{sig}_k{k}"]={"L2_8":ols(2,8,PL),"L2_12":ols(2,12,PL),"L1_8":ols(1,8,PL),
                           "local_slope_L3":float(np.log(PL[4]/PL[2])/np.log(4/2)),
                           "P(L=1)":float(PL[1])}
# simulation spot check for sigma=1,k=4 using direct GW
def sim(sig,n=300000,cap=5000):
    act=np.ones(n,np.int64); life=np.ones(n,np.int64); alive=np.arange(n); g=1
    while alive.size and g<cap:
        off=rng.poisson(sig*act[alive]); act[alive]=off; g+=1
        st=off>0; life[alive[st]]=g; alive=alive[st]
    return life
life=sim(1.0); k=4; ph=rng.integers(0,k,life.size); L=(ph+life-1)//k+1
vals,c=np.unique(L,return_counts=True); PLs=np.zeros(L.max()+1); PLs[vals]=c/len(L)
res["sim_check_1.0_k4"]={"L2_12":ols(2,12,PLs),"exact":res["1.0_k4"]["L2_12"]}
json.dump(res,open("isolated_binning.json","w"),indent=1)
for k_,v in res.items(): print(k_,{a:round(b,3) for a,b in v.items()})
