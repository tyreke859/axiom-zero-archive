
import numpy as np
ln2=np.log(2)
K2G=2984.43   # K/(2 G_F^2 (hbar c)^6) in s  [standard constant; recomputed below]
# recompute 2984.43 from K/(hbar c)^6 = 2 pi^3 hbar ln2/(m_e c^2)^5 and G_F
hbar=6.582119569e-25 # GeV s
me=0.51099895e-3     # GeV
GF=1.1663787e-5      # GeV^-2 (Czarnecki 2018)
K=2*np.pi**3*hbar*ln2/me**5
print("K/(2GF^2) =",K/(2*GF**2))
f=1.6887; RC=0.03886
M=2*K/(2*GF**2)/(ln2*f*(1+RC))
print("master |Vud|^2 tau(1+3l^2) =",M,"(Czarnecki 4908.6)")
print("C with Vud 0.97420:",4908.6/0.97420**2)
# Ft route: C = 2 Ft/(ln2 f (1+dRn)); dRn from (1+RC)=(1+dRn)(1+DRV_MS), DRV_MS=0.02361 (Marciano-Sirlin 2006, from memory)
dRn=(1+RC)/(1+0.02361)-1
print("delta_R' neutron =",dRn)
def C_of_Ft(Ft): return 2*Ft/(ln2*f*(1+dRn))
print("Ft implied by C=5172.0:", 5172.0*ln2*f*(1+dRn)/2)
FtS={"HT2020 3072.24":(3072.24,0.57,1.85),"Cao25 baseline 3072.1":(3072.1,0.6,None),"Cao25 updated LD RC 3073.0":(3073.0,0.6,None)}
Cs={"Czarnecki 5172.0(1.1)":(5172.0,1.1)}
for k,(F,s1,s2) in FtS.items():
    c=C_of_Ft(F); ds=C_of_Ft(F+(s2 or s1))-c
    Cs["Ft "+k]=(c,ds); print(k,"C=%.2f +- %.2f"%(c,ds))
# lambda inputs (|lambda|)
lam={"PDG avg":(1.2753,0.0013),"PERKEO III":(1.27641,np.hypot(0.00045,0.00033)),"UCNA":(1.2772,0.0020),"PERKEO II":(1.2748,0.00095),
 "aSPECT20":(1.2677,0.0028),"aSPECT24":(1.2668,0.0027),"aCORN":(1.2712,0.0061)}
# aSPECT a -> lambda (tree level)
for a_ in (-0.10430,-0.10402):
    l=np.sqrt((1-a_)/(1+3*a_)); dl=abs(np.sqrt((1-(a_+0.00083))/(1+3*(a_+0.00083)))-l)
    print("a=%.5f -> |lambda|=%.5f +- %.4f"%(a_,l,dl))
print()
hdr="%-30s"%"C variant"+"".join("%14s"%k for k in lam); print(hdr)
pred={}
for ck,(c,dc) in Cs.items():
    row="%-30s"%ck
    for lk,(l,dl) in lam.items():
        t=c/(1+3*l*l); dt=np.hypot(dc/(1+3*l*l),6*c*l*dl/(1+3*l*l)**2)
        pred[(ck,lk)]=(t,dt); row+="%9.1f±%-4.1f"%(t,dt)
    print(row)
# split A-type vs a-type per variant
print()
for ck in Cs:
    A=[pred[(ck,k)] for k in ("PERKEO III","UCNA","PERKEO II")]
    w=np.array([1/s**2 for _,s in A]); tA=sum(t*wi for (t,_),wi in zip(A,w))/w.sum()
    print(ck,"PERKEO III pred - UCN 878.32: %.2f s; aSPECT24 pred - beam 887.97: %.2f s"%(pred[(ck,'PERKEO III')][0]-878.32,pred[(ck,'aSPECT24')][0]-887.97))
# Cirigliano 2023 scheme
D=(1+0.03573)*(1+0.04044)
def Vud_n(t,l): return np.sqrt(5283.321/(t*(1+3*l*l)*D))
print("\nCirigliano check eq(8): Vud(877.75, PERKEO III)=%.5f (paper 0.97402)"%Vud_n(877.75,1.27641))
print("Cirigliano check eq(7): Vud(878.4, 1.2753)=%.5f (paper 0.97430; PDG inputs of their era may differ)"%Vud_n(878.4,1.2753))
for V in (0.97367,0.97373):
    for lk in ("PERKEO III","aSPECT24"):
        l=lam[lk][0]; print("Vud %.5f, %s -> tau=%.2f"%(V,lk,5283.321/(V**2*(1+3*l*l)*D)))
    print("  implied C (Cirigliano, Vud=%.5f) = %.1f"%(V,5283.321/(V**2*D)))
# sensitivity: dtau/dVud
print("dtau per 1e-4 in Vud: %.2f s"%(2*878.3*1e-4/0.9737))
