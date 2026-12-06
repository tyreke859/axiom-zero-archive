
import numpy as np
from scipy import stats
exec(open('we_area.py').read().split("c1=24")[0])
rng=np.random.default_rng(40)
def prof(t,y,mins,c0=12,c1=25):
    # thresholds from a GIVEN min time (list), max searched as before
    A=[];T={f:[] for f in [0.3,0.5,0.7,0.8,'peak']}; Smin=[]
    for c,tm in zip(range(c0,c1+1),mins):
        i0=np.argmin(abs(t-tm))
        m=(t>offmax[c-1]-2.5)&(t<offmax[c-1]+2.5)&~np.isnan(y); i1=np.where(m)[0][np.argmax(y[m])]
        A.append(y[i1]); Smin.append(y[i0])
        for f in T:
            if f=='peak': T[f].append(t[i1]-t[i0]); continue
            k=i0+np.argmax(y[i0:i1+1]>=y[i0]+f*(y[i1]-y[i0])); T[f].append(t[k]-t[i0])
    return np.array(A),{k:np.array(v) for k,v in T.items()},np.array(Smin)
def ci(T,A,B=4000):
    n=len(A); bs=[]
    for _ in range(B):
        i=rng.integers(0,n,n)
        if np.std(T[i])>0 and np.std(A[i])>0: bs.append(np.corrcoef(T[i],A[i])[0,1])
    return np.percentile(bs,[2.5,97.5])
for lab,f in [('13mo',sm13),('g12',lambda x:gauss(x,12))]:
    yA=f(xA); yS=f(xS)
    CS=cyc(tS,yS,12,25); CA=cyc(tA,yA,12,25)
    # own-min times
    minS=[tS[np.argmin(abs(tS-(c[3]-c[2]['peak'])))] for c in CS]
    minA=[c[3]-c[2]['peak'] for c in CA]
    print(lab,'min-date diff area-SN:',' '.join(f"{a-s:+.1f}" for a,s in zip(minA,minS)))
    for nm,(t,y,mins) in {'AREA ownmin':(tA,yA,minA),'AREA SNmin':(tA,yA,minS),'SN':(tS,yS,minS)}.items():
        A,T,Sm=prof(t,y,mins)
        out=[]
        for k,v in T.items():
            r=np.corrcoef(v,A)[0,1]; lo,hi=ci(v,A); out.append(f"{k}:{r:+.2f}[{lo:+.2f},{hi:+.2f}]")
        print(f"  {nm:12s} "+" ".join(out), " Smin/A mean %.3f"%np.mean(Sm/A))
    # paired: does profile differ? diff of r at f0.5 between area and SN, bootstrap over cycles
    A1,T1,_=prof(tA,yA,minS); A2,T2,_=prof(tS,yS,minS)
    for f in [0.5,'peak']:
        d=[]
        for _ in range(4000):
            i=rng.integers(0,14,14)
            try: d.append(np.corrcoef(T1[f][i],A1[i])[0,1]-np.corrcoef(T2[f][i],A2[i])[0,1])
            except: pass
        d=np.array(d); d=d[~np.isnan(d)]
        print(f"   r_area - r_SN at {f}: boot 95% [{np.percentile(d,2.5):+.2f},{np.percentile(d,97.5):+.2f}]")
