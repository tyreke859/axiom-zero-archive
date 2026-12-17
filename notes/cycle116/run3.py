import pickle, numpy as np, collections
D=pickle.load(open("eurostat.pkl","rb")); rng=np.random.default_rng(1163)
def series(n,y): return {g:v for (g,t),v in D[n].items() if t==str(y) and v is not None and v>0 and "ZZ" not in g}
lev=lambda g: len(g)-2
def fe(rows):
    by=collections.defaultdict(list)
    for c,y,x in rows: by[c].append([y]+x)
    Y=[];X=[]
    for c,l in by.items():
        if len(l)<2: continue
        a=np.array(l,float); a=a-a.mean(0); Y+=list(a[:,0]); X+=list(a[:,1:])
    return np.linalg.lstsq(np.array(X),np.array(Y),rcond=None)[0]
def rows(X,L,covs,pop,cs):
    out=[]
    for g in X:
        if lev(g)!=L or g[:2] not in cs or g not in pop or any(g not in c for c in covs): continue
        out.append((g[:2],np.log(X[g]),[np.log(pop[g]*1e3)]+[np.log(c[g]) for c in covs]))
    return out
def countries(X,levs,pop,covs):
    s=None
    for L in levs:
        cnt=collections.Counter(g[:2] for g in X if lev(g)==L and g in pop and all(g in c for c in covs))
        t={c for c,n in cnt.items() if n>=2}; s=t if s is None else s&t
    return sorted(s)
def dboot(X,lf,lc,pop,covs,cs,B=1000):
    A={c:rows(X,lf,covs,pop,[c]) for c in cs}; Bc={c:rows(X,lc,covs,pop,[c]) for c in cs}
    full=fe(sum(A.values(),[]))[0]-fe(sum(Bc.values(),[]))[0]; o=[]
    for _ in range(B):
        s=rng.choice(cs,len(cs)); a=[];b=[]
        for i,c in enumerate(s): a+=[(f"{c}{i}",y,x) for _,y,x in A[c]]; b+=[(f"{c}{i}",y,x) for _,y,x in Bc[c]]
        o.append(fe(a)[0]-fe(b)[0])
    o=np.array(o); return full,o.std(),np.mean(o<=0)
# LS-H
for y in (2021,2019):
    pop=series("pop" if y==2021 else "pop19",y); G=series("gdp" if y==2021 else "gdp19",y)
    ew=series(f"ework{y}",y); er=series(f"eres{y}",y)
    ratio={g:ew[g]/er[g] for g in ew if g in er and lev(g) in (1,2)}
    cs=countries(G,(2,1),pop,[ratio])
    d0=dboot(G,2,1,pop,[],cs); d1=dboot(G,2,1,pop,[ratio],cs)
    c2=fe(rows(G,2,[ratio],pop,cs)); c1=fe(rows(G,1,[ratio],pop,cs))
    gr2=fe([(g[:2],np.log(ratio[g]),[np.log(pop[g]*1e3)]) for g in ratio if lev(g)==2 and g in pop and g[:2] in cs])[0]
    gr1=fe([(g[:2],np.log(ratio[g]),[np.log(pop[g]*1e3)]) for g in ratio if lev(g)==1 and g in pop and g[:2] in cs])[0]
    print(f"LS-H {y} n_ctry {len(cs)} {cs}\n  d21_GDP no cov {d0[0]:+.4f} SE {d0[1]:.4f} P {d0[2]:.3f} | with log(Ework/Eres) {d1[0]:+.4f} SE {d1[1]:.4f} P {d1[2]:.3f}; shrink {1-d1[0]/d0[0]:.2f}\n  coef on ratio N2 {c2[1]:.3f} N1 {c1[1]:.3f}; gradient of log ratio on log pop N2 {gr2:+.4f} N1 {gr1:+.4f}")
# LS-I 2019 replication of E/F/G
pop=series("pop19",2019); old=series("old19",2019)
for name,key in (("deaths","deaths19"),("births","births19"),("gdp","gdp19")):
    X=series(key,2019); cs=countries(X,(3,2),pop,[old])
    a=dboot(X,3,2,pop,[],cs); b=dboot(X,3,2,pop,[old],cs)
    print(f"LS-I 2019 {name:6s} n {len(cs)} d32 {a[0]:+.4f} SE {a[1]:.4f} P {a[2]:.3f} -> cov65 {b[0]:+.4f} SE {b[1]:.4f} shrink {1-b[0]/a[0]:.2f}")
# LS-J omitted-variable check, 2021
pop=series("pop",2021); old=series("old",2021)
for name in ("deaths","births"):
    X=series(name,2021); cs=countries(X,(3,2),pop,[old])
    k3=fe(rows(X,3,[old],pop,cs)); k2=fe(rows(X,2,[old],pop,cs))
    b3=fe(rows(X,3,[],pop,cs))[0]; b2=fe(rows(X,2,[],pop,cs))[0]
    g3=fe([(g[:2],np.log(old[g]),[np.log(pop[g]*1e3)]) for g in old if lev(g)==3 and g in pop and g in X and g[:2] in cs])[0]
    g2=fe([(g[:2],np.log(old[g]),[np.log(pop[g]*1e3)]) for g in old if lev(g)==2 and g in pop and g in X and g[:2] in cs])[0]
    pred=(k3[0]+k3[1]*g3)-(k2[0]+k2[1]*g2)
    print(f"LS-J {name}: d32 {b3-b2:+.4f}; OVB-reconstructed {pred:+.4f}; coef65 N3 {k3[1]:.3f} N2 {k2[1]:.3f}; grad65 N3 {g3:+.4f} N2 {g2:+.4f}")
