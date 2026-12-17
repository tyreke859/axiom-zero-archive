import pickle, numpy as np, collections
D=pickle.load(open("eurostat.pkl","rb")); rng=np.random.default_rng(1162)
def series(n,y=2021): return {g:v for (g,t),v in D[n].items() if t==str(y) and v is not None and v>0 and "ZZ" not in g}
pop=series("pop"); old=series("old")
def lev(g): return len(g)-2
def fe(rows, k):
    # rows (country, y, [x1..xk]) ; return coefficients via within-country demeaning
    by=collections.defaultdict(list)
    for c,y,x in rows: by[c].append([y]+x)
    Y=[];X=[]
    for c,l in by.items():
        if len(l)<2: continue
        a=np.array(l); a=a-a.mean(0); Y+=list(a[:,0]); X+=list(a[:,1:])
    X=np.array(X); Y=np.array(Y)
    return np.linalg.lstsq(X,Y,rcond=None)[0]
def build(X, L, cs, cov):
    r=[]
    for g in X:
        if lev(g)!=L or g not in pop or g[:2] not in cs: continue
        x=[np.log(pop[g]*1e3)]
        if cov:
            if g not in old: continue
            x.append(np.log(old[g]))
        r.append((g[:2], np.log(X[g]), x))
    return r
def ok_countries(X, levs, cov=False):
    s=None
    for L in levs:
        cnt=collections.Counter(g[:2] for g in X if lev(g)==L and g in pop and (not cov or g in old))
        t={c for c,n in cnt.items() if n>=2}; s=t if s is None else s&t
    return sorted(s)
def d32(X, cs, cov):
    bf=fe(build(X,3,cs,cov),0)[0]; bc=fe(build(X,2,cs,cov),0)[0]; return bf-bc, bf, bc
def bootd(X, cs, cov, B=1000):
    out=[]
    for _ in range(B):
        s=rng.choice(cs,len(cs)); X2={}
        global pop, old
        P0,O0=pop,old; P2={};O2={}
        for i,c in enumerate(s):
            for g in X:
                if g[:2]==c: X2[f"{c}{i:03d}"[:2]+f"{i:03d}"+g[2:]]=X[g]
        # simpler: relabel country by prefix replacement keeps level via len -> use separate approach
        out.append(np.nan)
    return np.array(out)
def cluster_boot(X, cs, cov, B=1000):
    # resample countries; compute d by concatenating rows with unique country tags
    R3={c:build(X,3,[c],cov) for c in cs}; R2={c:build(X,2,[c],cov) for c in cs}
    out=[]
    for _ in range(B):
        s=rng.choice(cs,len(cs)); r3=[];r2=[]
        for i,c in enumerate(s):
            r3+=[(f"{c}{i}",y,x) for _,y,x in R3[c]]; r2+=[(f"{c}{i}",y,x) for _,y,x in R2[c]]
        out.append(fe(r3,0)[0]-fe(r2,0)[0])
    return np.array(out)
for name in ("deaths","births","gdp"):
    X=series(name)
    for cov in (False,True):
        cs=ok_countries(X,(3,2),True)  # same country set both ways
        d,bf,bc=d32(X,cs,cov); bs=cluster_boot(X,cs,cov)
        print(f"{name:6s} cov65={cov!s:5s} n_ctry {len(cs)} b3 {bf:.4f} b2 {bc:.4f} d32 {d:+.4f} SE {bs.std():.4f} P(d<=0) {np.mean(bs<=0):.3f}")
# old-age share coefficient and its own pop slope
cs=ok_countries(old,(3,2))
print("log share65 vs log pop within country: N3", fe([(g[:2],np.log(old[g]),[np.log(pop[g]*1e3)]) for g in old if lev(g)==3 and g in pop and g[:2] in cs],0)[0],
      "N2", fe([(g[:2],np.log(old[g]),[np.log(pop[g]*1e3)]) for g in old if lev(g)==2 and g in pop and g[:2] in cs],0)[0])
# LS-C: beds N2 vs N1 by summing NUTS2 children to NUTS1 (pop also summed from the same children)
B=series("beds"); kids=collections.defaultdict(list)
for g in B:
    if lev(g)==2 and g in pop: kids[g[:3]].append(g)
r2=[(g[:2],np.log(B[g]),[np.log(pop[g]*1e3)]) for g in B if lev(g)==2 and g in pop]
r1=[(k[:2],np.log(sum(B[g] for g in v)),[np.log(sum(pop[g] for g in v)*1e3)]) for k,v in kids.items()]
cs1={c for c,n in collections.Counter(c for c,_,_ in r1).items() if n>=2}
r2=[r for r in r2 if r[0] in cs1]; r1=[r for r in r1 if r[0] in cs1]
def cb(ra,rb,cs,B_=1000):
    A=collections.defaultdict(list);Bb=collections.defaultdict(list)
    for r in ra:A[r[0]].append(r)
    for r in rb:Bb[r[0]].append(r)
    cs=sorted(cs); o=[]
    for _ in range(B_):
        s=rng.choice(cs,len(cs)); x=[];y=[]
        for i,c in enumerate(s): x+=[(f"{c}{i}",a,b) for _,a,b in A[c]]; y+=[(f"{c}{i}",a,b) for _,a,b in Bb[c]]
        o.append(fe(x,0)[0]-fe(y,0)[0])
    return np.array(o)
b2=fe(r2,0)[0]; b1=fe(r1,0)[0]; bs=cb(r2,r1,cs1)
print(f"beds N2vsN1(summed) n_ctry {len(cs1)} b2 {b2:.4f} b1 {b1:.4f} d21 {b2-b1:+.4f} SE {bs.std():.4f} P(d<=0) {np.mean(bs<=0):.3f}")
D_=series("deaths"); r2d=[(g[:2],np.log(D_[g]),[np.log(pop[g]*1e3)]) for g in B if lev(g)==2 and g in pop and g in D_ and g[:2] in cs1]
kd={k:v for k,v in kids.items() if all(g in D_ for g in v) and k[:2] in cs1}
r1d=[(k[:2],np.log(sum(D_[g] for g in v)),[np.log(sum(pop[g] for g in v)*1e3)]) for k,v in kd.items()]
bs=cb(r2d,r1d,cs1)
print(f"deaths same-units d21 {fe(r2d,0)[0]-fe(r1d,0)[0]:+.4f} SE {bs.std():.4f}")
