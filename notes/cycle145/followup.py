import json, numpy as np, ast, csv
NB="/workspace/axiom-zero/notes/"
d=json.load(open(NB+"cycle145/D1_results.json"))
rows=d["rows"]; lo=[r for r in rows if r["label"].startswith("zeros6")]; hi=[r for r in rows if not r["label"].startswith("zeros6")]
for p in [1,2]:
    X=np.array([1/np.log(r["t"]/(2*np.pi))**p for r in lo]); Y=np.array([r["D64"] for r in lo]); W=1/np.array([r["sd64"] for r in lo])**2
    a=np.sum(W*X*Y)/np.sum(W*X*X)  # through origin: D -> 0 as t->inf
    res=Y-a*X; chi=np.sum(W*res**2)
    print(f"p={p} slope={a:.2f} chi2={chi:.1f} dof={len(lo)-1}")
    for r in hi:
        pr=a/np.log(r['t']/(2*np.pi))**p; print(f"   {r['label']} pred={pr:+.3f} obs={r['D64']:+.3f} sd={r['sd64']:.3f} dev={(r['D64']-pr)/r['sd64']:+.2f}")
# Spearman trend on low chunks
from scipy.stats import spearmanr, kendalltau
print("spearman D vs logt (zeros6):", spearmanr([np.log(r['t']) for r in lo],[r['D64'] for r in lo]))
cue=d["cue"]; print("CUE D mean %.3f sd %.3f"%(np.mean([c['D64'] for c in cue]),np.std([c['D64'] for c in cue])))
print("high mean D %.3f"%np.mean([r['D64'] for r in hi]))
exec("\n\n".join(ast.get_source_segment(open(NB+'cycle144/s1b_and_t49.py').read(),n) for n in ast.parse(open(NB+'cycle144/s1b_and_t49.py').read()).body if isinstance(n,ast.FunctionDef) and n.name=='elder_rule_0d'))
def lr(path,col):
    v=[]
    for r in csv.DictReader(open(path)):
        try: v.append(float(r[col]))
        except: pass
    return np.diff(np.log(np.array(v)))
from scipy.optimize import minimize
for name,r0 in [("SP500",lr(NB+"cycle140/data/fred_sp500.csv","SP500")[-4096:]),("NASDAQ",lr(NB+"cycle138/fred_nasdaqcom.csv","NASDAQCOM")[-4096:])]:
    rho=np.corrcoef(r0[:-1],r0[1:])[0,1]
    def run(p,r):
        c,phi,om,a,g,b=p; e=np.empty_like(r); h=np.empty_like(r); e[0]=r[0]-c; h[0]=np.var(r)
        for t in range(1,len(r)):
            e[t]=r[t]-c-phi*r[t-1]; h[t]=om+(a+g*(e[t-1]<0))*e[t-1]**2+b*h[t-1]
        return e,h
    def nll(p,r):
        c,phi,om,a,g,b=p
        if om<=0 or a<0 or g<0 or b<0 or a+g/2+b>=0.9999 or abs(phi)>0.9: return 1e10
        e,h=run(p,r); return 0.5*np.sum(np.log(h)+e**2/h)
    o=minimize(nll,[r0.mean(),rho,np.var(r0)*0.05,0.03,0.15,0.85],args=(r0,),method="Nelder-Mead",options=dict(maxiter=8000,xatol=1e-10,fatol=1e-7))
    p=o.x; e,h=run(p,r0); z=e/np.sqrt(h)
    rng=np.random.default_rng(21); _,chi_real,_,_=elder_rule_0d(r0,rng)
    cs=[]
    for i in range(200):
        inn=rng.choice(z,len(r0)+500); c,phi,om,a,g,b=p; r=np.zeros(len(r0)+500); hh=np.var(r0); prev=0.0
        for t in range(len(r)):
            ee=np.sqrt(hh)*inn[t]; r[t]=c+phi*prev+ee; prev=r[t]; hh=om+(a+g*(ee<0))*ee**2+b*hh
        _,cc,_,_=elder_rule_0d(r[500:],rng); cs.append(cc)
    cs=np.array(cs)
    print(name,"n=",len(r0),"rho1=%.3f"%rho,"params",np.round(p,6).tolist(),"chi_real=%.3f AR1-GJR-FHS mean=%.3f sd=%.3f q975=%.3f frac_ge=%.3f z=%+.2f"%(chi_real,cs.mean(),cs.std(),np.quantile(cs,.975),np.mean(cs>=chi_real),(chi_real-cs.mean())/cs.std()))
