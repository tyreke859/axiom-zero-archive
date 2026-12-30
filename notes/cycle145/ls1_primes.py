import ast, json, numpy as np
NB="/workspace/axiom-zero/notes/"
def grab(path, names):
    src=open(path).read(); tree=ast.parse(src)
    return "\n\n".join(ast.get_source_segment(src,n) for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names)
exec(grab(NB+"cycle144/s1_s2_survivors.py",["iaaft_surrogate","peak_metrics_64"]))
exec(grab(NB+"cycle145/c145.py",["evalD"]))
def small_primes(n):
    s=np.ones(n+1,bool); s[:2]=False
    for i in range(2,int(n**0.5)+1):
        if s[i]: s[i*i::i]=False
    return np.nonzero(s)[0]
sp=small_primes(1_100_000)
def primes_from(x, count=10001):
    L=int(np.log(x)*count*1.3)+1000
    seg=np.ones(L,bool)
    for p in sp:
        if p*p>x+L: break
        st=max(p*p, ((x+p-1)//p)*p)
        seg[st-x::p]=False
    pr=np.nonzero(seg)[0].astype(np.int64)+x
    return pr[:count]
res=[]
for e in [6,7,8,9,10,11,12]:
    pr=primes_from(10**e)
    g=np.diff(pr).astype(float)/np.log(pr[1:].astype(float))
    r=evalD(g,seed=300+e); r["x"]=10**e; res.append(r)
    print(f"1e{e} n={len(g)} L64={r['L64']:.3f} S={r['S64']:.3f} D={r['D64']:+.3f} z={r['z64']:+.2f} z16={r['z16']:+.2f}",flush=True)
# Cramer control: Poisson-like gaps with even constraint (2*geometric) unfolded
rng=np.random.default_rng(5)
for k in range(3):
    gg=2*rng.geometric(2/np.log(1e9),10000).astype(float)/np.log(1e9)
    r=evalD(gg,seed=400+k); res.append(dict(r,x="cramer_even"))
    print(f"Cramer-even {k} L64={r['L64']:.3f} S={r['S64']:.3f} D={r['D64']:+.3f} z={r['z64']:+.2f}",flush=True)
json.dump(res,open(NB+"cycle145/LS1_results.json","w"),indent=1,default=float)
