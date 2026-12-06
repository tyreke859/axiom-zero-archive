# T12 / H12.3: planets with R in [0.5,2.0] Re skipped by hz_mc.py because no insolation route (pl_insol, or st_lum + pl_orbsmax), or no Teff
import csv
def f(x):
    try: return float(x)
    except: return None
n=0;miss=[]
for r in csv.DictReader(open("arch.csv")):
    R=f(r["pl_rade"]);
    if R is None or not(0.5<=R<=2.0): continue
    n+=1
    I=f(r["pl_insol"]); L=f(r["st_lum"]); A=f(r["pl_orbsmax"]); T=f(r["st_teff"])
    if T is None or not((I and I>0) or (L is not None and A)):
        miss.append((r["pl_name"],R,T,I,L,A,r["pl_orbper"],r["st_mass"],r["st_rad"],r["discoverymethod"]))
print("planets 0.5-2.0 Re:",n,"skipped:",len(miss))
for m in miss: print(m)

# Recover insolation via Kepler III: a[AU] = (M* P_yr^2)^(1/3); S = 10^logL / a^2 (planet mass neglected)
import sys; sys.path.insert(0,"../cycle21")
HZ = {"rv":(1.776,2.136e-4,2.533e-8,-1.332e-11,-3.097e-15),"rg":(1.107,1.332e-4,1.580e-8,-8.308e-12,-1.931e-15),
      "mg":(0.356,6.171e-5,1.698e-9,-3.198e-12,-5.575e-16),"em":(0.320,5.547e-5,1.526e-9,-2.874e-12,-5.011e-16)}
def seff(k,T):
    s0,a,b,c,d=HZ[k]; t=T-5780.0; return s0+a*t+b*t**2+c*t**3+d*t**4
rec=0; maxP=0; hz=[]
for (nm,R,T,I,L,A,P,M,Rs,meth) in miss:
    P=f(P); M=f(M)
    if T is None or L is None or P is None or M is None: continue
    rec+=1
    a=(M*(P/365.25)**2)**(1/3); S=10**L/a**2
    Tc=min(max(T,2600),7200)
    inopt = seff("em",Tc)<=S<=seff("rv",Tc)
    if inopt or S<5: hz.append((nm,R,T,round(P,2),round(S,2),inopt))
print("recoverable:",rec, " planets with S<5 or in optimistic HZ:")
for h in sorted(hz,key=lambda x:x[4]): print(h)
