import pickle, numpy as np, sys
D=pickle.load(open("eurostat.pkl","rb"))
rng=np.random.default_rng(116)
def series(name, y):
    return {g:v for (g,t),v in D[name].items() if t==str(y) and v is not None and v>0 and "ZZ" not in g}
def level(g): return len(g)-2
def beta_fe(rows):
    # rows: list of (country, logx, logp); within-country demeaned OLS
    import collections
    by=collections.defaultdict(list)
    for c,x,p in rows: by[c].append((x,p))
    X=[];P=[]
    for c,l in by.items():
        if len(l)<2: continue
        a=np.array(l); X+=list(a[:,0]-a[:,0].mean()); P+=list(a[:,1]-a[:,1].mean())
    X=np.array(X);P=np.array(P)
    return (P@X)/(P@P), len(X)
def rows_for(X, pop, lev, countries):
    return [(g[:2], np.log(X[g]), np.log(pop[g]*1e3)) for g in X if level(g)==lev and g in pop and g[:2] in countries]
def countries_with(X,pop,levs):
    import collections
    ok=None
    for L in levs:
        cnt=collections.Counter(g[:2] for g in X if level(g)==L and g in pop)
        s={c for c,n in cnt.items() if n>=2}
        ok=s if ok is None else ok&s
    return sorted(ok)
def d_stat(X,pop,lf,lc,cs):
    bf,_=beta_fe(rows_for(X,pop,lf,cs)); bc,_=beta_fe(rows_for(X,pop,lc,cs)); return bf-bc,bf,bc
def boot(fn, cs, B=2000):
    out=[]
    for _ in range(B):
        s=list(rng.choice(cs, len(cs), replace=True))
        # duplicate countries get distinct labels
        out.append(fn(s))
    return np.array(out)
def relabel(X,pop,s):
    X2={};P2={}
    for i,c in enumerate(s):
        tag=f"{i:03d}"
        for g in X:
            if g[:2]==c: X2[tag+g]=X[g]
        for g in pop:
            if g[:2]==c: P2[tag+g]=pop[g]
    return X2,P2
def lv(g): return len(g)-5 if g[:3].isdigit() else len(g)-2
level=lambda g: lv(g)
def cc(g): return g[:5] if g[:3].isdigit() else g[:2]
def beta_fe2(rows):
    return beta_fe(rows)
def rows_for(X, pop, lev, countries):
    return [(cc(g), np.log(X[g]), np.log(pop[g]*1e3)) for g in X if level(g)==lev and g in pop and g[:2] in countries or (g[:3].isdigit() and level(g)==lev and g in pop)]
for y,suf in ((2021,""),(2019,"19")):
    pop=series("pop"+suf,y)
    res={}
    for name in ("gdp","hhi","beds","deaths"):
        X=series(name+suf,y)
        for lf,lc in ((2,1),(3,2)):
            cs=countries_with(X,pop,(lf,lc))
            if len(cs)<4: continue
            d,bf,bc=d_stat(X,pop,lf,lc,cs)
            def fn(s): X2,P2=relabel(X,pop,s); return d_stat(X2,P2,lf,lc,[])[0]
            bs=boot(fn,cs,400)
            res[(name,lf,lc)]=(d,bs,cs)
            print(f"{y} {name:6s} N{lf}vsN{lc} countries {len(cs):2d} beta_f {bf:.4f} beta_c {bc:.4f} d {d:+.4f} boot SE {bs.std():.4f} P(d<=0) {np.mean(bs<=0):.3f}")
    # LS-A paired bootstrap d_gdp - d_hhi on common countries
    pop=series("pop"+suf,y); G=series("gdp"+suf,y); H=series("hhi"+suf,y)
    cs=sorted(set(countries_with(G,pop,(2,1)))&set(countries_with(H,pop,(2,1))))
    def diff(s):
        if s is None: a=d_stat(G,pop,2,1,cs)[0]; b=d_stat(H,pop,2,1,cs)[0]; return a-b,a,b
        G2,P2=relabel(G,pop,s); H2,_=relabel(H,pop,s); return d_stat(G2,P2,2,1,[])[0]-d_stat(H2,P2,2,1,[])[0]
    dd,a,b=diff(None)
    bs=np.array([diff(list(rng.choice(cs,len(cs),replace=True))) for _ in range(1000)])
    print(f"{y} LS-A common {len(cs)} countries {cs}: dGDP {a:+.4f} dHHI {b:+.4f} diff {dd:+.4f} SE {bs.std():.4f} P(diff<=0) {np.mean(bs<=0):.3f}")
