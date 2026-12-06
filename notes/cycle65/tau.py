
import numpy as np
from scipy import stats
def sym(stat, sp, sm=None):
    sm = sp if sm is None else sm
    return np.hypot(stat, (sp+sm)/2)
def wavg(v, e):
    v=np.array(v,float); e=np.array(e,float); w=1/e**2
    m=(w*v).sum()/w.sum(); s=w.sum()**-0.5; chi=((v-m)**2*w).sum(); n=len(v)
    S=max(1,np.sqrt(chi/(n-1))) if n>1 else 1
    return m,s,chi,n,S
# PDG 2025 UCN set (as listed)
ucn = {'GONZALEZ21':(877.75,sym(0.28,0.22,0.16)),'EZHOV18':(878.3,sym(1.6,1.0)),'PATTIE18':(877.7,sym(0.7,0.4,0.2)),
 'SEREBROV18':(881.5,sym(0.7,0.6)),'ARZUMANOV15':(880.2,1.2),'STEYERL12':(882.5,sym(1.4,1.5)),'PICHLMAIER10':(880.7,sym(1.3,1.2)),'SEREBROV05':(878.5,sym(0.7,0.3))}
def rep(name, d):
    m,s,chi,n,S=wavg([x[0] for x in d.values()],[x[1] for x in d.values()])
    p=stats.chi2.sf(chi,n-1)
    print(f"{name}: mean {m:.2f} ± {s:.2f} (S={S:.2f} -> ±{s*S:.2f}); chi2 {chi:.1f}/{n-1} p={p:.4f}")
    return m,s*S,s
print("PDG-listed UCN set reproduction (symmetrised, stat⊕sys):")
mU,eU,eU0=rep("UCN-8",ucn)
v=np.array([x[0] for x in ucn.values()]); e=np.array([x[1] for x in ucn.values()]); 
for k,(a,b) in ucn.items(): print(f"   {k:13s} chi2 contrib {((a-mU)/b)**2:.1f}")
# Updated: replace Gonzalez21 (UCNtau 2017-2019 incl. Pattie?) with Musedinovic 2024 all-UCNtau
ucn2=dict(ucn); del ucn2['GONZALEZ21']; ucn2['MUSEDINOVIC24']=(877.82,sym(0.22,0.20,0.17))
print("With MUSEDINOVIC24 replacing GONZALEZ21 (PATTIE18 kept, as PDG keeps it beside GONZALEZ21):")
mU2,eU2,_=rep("UCN-8'",ucn2)
noS=dict(ucn); del noS['SEREBROV18']; print("Without SEREBROV18:"); rep("UCN-7",noS)
mag={k:ucn2[k] for k in ['MUSEDINOVIC24','EZHOV18']}; mat={k:ucn2[k] for k in ['SEREBROV18','ARZUMANOV15','STEYERL12','PICHLMAIER10','SEREBROV05']}
print("Magnetic traps vs material bottles:"); mM,eM,_=rep("magnetic",mag); mB,eB,_=rep("material",mat)
print(f"   magnetic-material diff {mM-mB:.2f} ± {np.hypot(eM,eB):.2f} ({(mM-mB)/np.hypot(eM,eB):.1f} sigma)")
# Beam
print("Beam:")
yue=(887.7,sym(1.2,1.9)); byrne=(889.2,sym(3.0,3.8)); jparc=(877.2,sym(1.7,4.0,3.6))
mp,ep,_=rep("proton beam (YUE13+BYRNE96)",{'Y':yue,'B':byrne})
for lab,(m,e) in [('proton-beam avg',(mp,ep)),('YUE13 alone',yue),('J-PARC24 (electron)',jparc)]:
    d=m-mU2; s=np.hypot(e,eU2); print(f"   {lab}: {m:.1f}±{e:.1f}; minus UCN {d:+.1f} ± {s:.1f} = {d/s:.1f} sigma")
d=jparc[0]-mp; s=np.hypot(jparc[1],ep); print(f"   J-PARC minus proton-beam: {d:+.1f} ± {s:.1f} = {d/s:.1f} sigma")
# exotic branching needed
print(f"Implied invisible branching if beam correct: Br = 1 - tau_UCN/tau_beam = {1-mU2/mp:.4f}")
# lambda route: tau(1+3 l^2)=5172.0(1.1) s (Czarnecki 2018)
C,eC=5172.0,1.1
# cross-check constant from Ft (Hardy-Towner 2020 Ft=3072.24(1.85)), f_n=1.6887, delta_R'=0.014902 (assumed values)
Ft=3072.24; print("constant from Ft route:", 2*Ft/(np.log(2)*1.6887*1.014902))
lams={'PDG avg (S=2.7)':(1.2753,0.0013),'MAERKISCH19 PERKEO III':(1.27641,np.hypot(0.00045,0.00033)),'BROWN18 UCNA':(1.2772,0.0020),
 'MUND13':(1.2748,0.00095),'BECK20 aSPECT':(1.2677,0.0028),'WIETFELDT24 aCORN':(1.2712,0.0061)}
print("tau predicted from lambda:")
for k,(l,el) in lams.items():
    t=C/(1+3*l*l); et=np.hypot(eC/(1+3*l*l), C*6*l*el/(1+3*l*l)**2)
    print(f"   {k:24s} lambda {l:.5f}±{el:.5f} -> tau {t:.1f} ± {et:.1f}; vs UCN {(t-mU2)/np.hypot(et,eU2):+.1f}σ; vs p-beam {(t-mp)/np.hypot(et,ep):+.1f}σ")
# lambda needed for each tau
for lab,t in [('UCN',mU2),('p-beam',mp)]:
    print(f"   lambda implied by {lab} tau {t:.1f}: {np.sqrt((C/t-1)/3):.5f}")
# lambda average of post-2002 A-type only vs a-type
mA=wavg([1.27641,1.2772,1.2748],[np.hypot(0.00045,0.00033),0.0020,0.00095]); ma=wavg([1.2677,1.2712],[0.0028,0.0061])
print(f"post-2002 A-asymmetry lambda avg {mA[0]:.5f}±{mA[1]:.5f} chi2 {mA[2]:.1f}/2; a-correlation avg {ma[0]:.4f}±{ma[1]:.4f}; diff {(mA[0]-ma[0])/np.hypot(mA[1],ma[1]):.1f} sigma")

l,el=1.2668,0.0027
t=C/(1+3*l*l); et=np.hypot(eC/(1+3*l*l), C*6*l*el/(1+3*l*l)**2)
print(f"aSPECT 2024 reanalysis (per INT 2026 slides) lambda {l} -> tau {t:.1f} ± {et:.1f}; vs UCN {(t-mU2)/np.hypot(et,eU2):+.1f}σ")
