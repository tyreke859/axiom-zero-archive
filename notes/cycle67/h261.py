
import itertools, math, numpy as np
# --- tau: in-beam / decay-product counting experiments (PDG 2026 listing values; J-PARC from E103)
beams = [ # name, tau, sigma(total, quad), detected
 ("SPIVAK 88", 891, 9.0, "p"),
 ("LAST 88", 876, math.hypot(10,19), "e"),
 ("KOSSAKOWSKI 89", 878, math.hypot(27,14), "e"),
 ("BYRNE 96", 889.2, math.hypot(3.0,3.8), "p"),
 ("YUE 13", 887.7, math.hypot(1.2,1.9), "p"),
 ("J-PARC 24", 877.2, 4.2, "e"),
]
def wm(v,s):
    w=1/np.array(s)**2; m=(w*v).sum()/w.sum(); return m, w.sum()**-0.5
def stat(rows, lab):
    g1=[r for r,l in zip(rows,lab) if l=="p"]; g2=[r for r,l in zip(rows,lab) if l=="e"]
    m1,s1=wm(np.array([r[1] for r in g1]),[r[2] for r in g1]); m2,s2=wm(np.array([r[1] for r in g2]),[r[2] for r in g2])
    return m1-m2, math.hypot(s1,s2), (m1,s1,m2,s2)
lab=[r[3] for r in beams]
d,sd,parts=stat(beams,lab)
print("tau beams: p-group %.2f±%.2f  e-group %.2f±%.2f  diff %.2f±%.2f (%.2fσ)"%(*parts,d,sd,d/sd))
# exact label permutation (3 p of 6), statistic = z of difference
obs=d/sd; zs=[]
for comb in itertools.combinations(range(6),3):
    l=["p" if i in comb else "e" for i in range(6)]
    dd,ss,_=stat(beams,l); zs.append(dd/ss)
zs=np.array(zs); print("perm: n=%d, P(z>=obs)=%.3f, P(|z|>=|obs|)=%.3f"%(len(zs),(zs>=obs-1e-9).mean(),(abs(zs)>=abs(obs)-1e-9).mean()))
# leave-one-out
for i in range(6):
    rows=[r for j,r in enumerate(beams) if j!=i]
    dd,ss,p=stat(rows,[r[3] for r in rows]); print("  drop %-15s diff %.2f±%.2f (%.2fσ)"%(beams[i][0],dd,ss,dd/ss))
# bottle average vs each group
bottle=(878.3,0.4)
for name,(m,s) in [("p-beams",(parts[0],parts[1])),("e-beams",(parts[2],parts[3]))]:
    print("  %s - bottle: %.2f ± %.2f (%.2fσ)"%(name,m-bottle[0],math.hypot(s,bottle[1]),(m-bottle[0])/math.hypot(s,bottle[1])))

# --- lambda
def a0(l): return (1-l*l)/(1+3*l*l)
def lam_from_a0(a): return -math.sqrt((1-a)/(1+3*a))
print("\na0(-1.2712)=%.5f (paper -0.1053)"%a0(-1.2712))
print("lambda if aCORN a=-0.10779 were read as a0: %.4f ; a=-0.10785: %.4f"%(lam_from_a0(-0.10779),lam_from_a0(-0.10785)))
print("a vs a0 relative diff: %.2f%%"%(100*(-0.10779-a0(-1.2712))/a0(-1.2712)))
print("aSPECT 2020 a=-0.10430 -> %.4f ; 2024 a=-0.10402 -> %.4f"%(lam_from_a0(-0.10430),lam_from_a0(-0.10402)))
# dlambda/da0
h=1e-6; print("dλ/da0 at λ=-1.27: %.3f"%((lam_from_a0(a0(-1.27)+h)-(-1.27))/h))
A=[("PERKEO III 19",-1.27641,math.hypot(0.00045,0.00033)),("UCNA 18",-1.2772,0.0020),("PERKEO II 13",-1.2748,0.00105)]
for aset_name,aset in [("aSPECT20+aCORN24",[("aSPECT20",-1.2677,0.0028),("aCORN24",-1.2712,0.0061)]),
                       ("aSPECT24+aCORN24",[("aSPECT24",-1.2668,0.0028),("aCORN24",-1.2712,0.0061)]),
                       ("aSPECT20+aCORN(HASSAN21)",[("aSPECT20",-1.2677,0.0028),("HASSAN21",-1.2796,0.0062)])]:
    mA,sA=wm(np.array([x[1] for x in A]),[x[2] for x in A]); ma,sa=wm(np.array([x[1] for x in aset]),[x[2] for x in aset])
    chiA=sum(((x[1]-mA)/x[2])**2 for x in A)
    print("%-26s A-type %.5f±%.5f (chi2 %.1f/2)  a-type %.5f±%.5f  diff %.5f±%.5f (%.2fσ)"%(aset_name,mA,sA,chiA,ma,sa,mA-ma,math.hypot(sA,sa),abs(mA-ma)/math.hypot(sA,sa)))

