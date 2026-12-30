import ast, json, gzip, time, csv, sys
import numpy as np
from scipy.optimize import minimize
NB="/workspace/axiom-zero/notes/"
def grab(path, names):
    src=open(path).read(); tree=ast.parse(src); out=[]
    for n in tree.body:
        if isinstance(n, ast.FunctionDef) and n.name in names: out.append(ast.get_source_segment(src,n))
    return "\n\n".join(out)
exec(grab(NB+"cycle144/s1_s2_survivors.py",["iaaft_surrogate","peak_metrics_64","haar_cue_spacings"]))
exec(grab(NB+"cycle144/s1b_and_t49.py",["elder_rule_0d"]))
part = sys.argv[1]
res={}
def evalD(sp, nsurr=40, seed=1):
    rng=np.random.default_rng(seed); x=np.asarray(sp,float)
    if len(x)%2: x=x[:-1]
    _,_,l16,l64,npk=peak_metrics_64(x,True,rng)
    s16=[];s64=[]
    for _ in range(nsurr):
        y=iaaft_surrogate(x,25,rng); a=peak_metrics_64(y,True,rng); s16.append(a[2]); s64.append(a[3])
    s64=np.array(s64); s16=np.array(s16)
    return dict(n=len(x),npk=int(npk),L64=l64,S64=float(np.nanmean(s64)),sd64=float(np.nanstd(s64)),D64=float(l64-np.nanmean(s64)),z64=float((l64-np.nanmean(s64))/np.nanstd(s64)),
                L16=l16,S16=float(np.mean(s16)),z16=float((l16-np.mean(s16))/np.std(s16)))
def unfold(g):
    g=np.asarray(g,float); return np.diff(g)*np.log(g[1:]/(2*np.pi))/(2*np.pi)
if part=="D1":
    z6=np.array([float(l) for l in gzip.open(NB+"cycle70/zeros6.gz","rt") if l.strip()])
    starts=np.unique(np.round(np.logspace(np.log10(2000),np.log10(len(z6)-10002),14)).astype(int))
    rows=[]
    for k,s0 in enumerate(starts):
        g=z6[s0:s0+10001]; r=evalD(unfold(g),seed=100+k); r["t"]=float(g[0]); r["label"]=f"zeros6@{s0}"; rows.append(r)
        print(r["label"], f"t={r['t']:.0f} L64={r['L64']:.3f} S={r['S64']:.3f} D={r['D64']:+.3f} z={r['z64']:+.2f} z16={r['z16']:+.2f}",flush=True)
    for fn,base in [("zeros3",267653395647.0),("zeros4",144176897509546973000.0),("zeros5",1370919909931995300000.0)]:
        vals=[]
        for l in open(NB+"cycle70/"+fn):
            try: vals.append(float(l.strip()))
            except: pass
        off=np.array(vals); off=off[np.isfinite(off)]
        sp=np.diff(off)*np.log((base)/(2*np.pi))/(2*np.pi)
        r=evalD(sp,seed=7); r["t"]=base; r["label"]=fn; r["mean_sp"]=float(np.mean(sp)); rows.append(r)
        print(fn, f"n={len(sp)} meansp={np.mean(sp):.4f} min={sp.min():.4f} L64={r['L64']:.3f} S={r['S64']:.3f} D={r['D64']:+.3f} z={r['z64']:+.2f} z16={r['z16']:+.2f}",flush=True)
    cue=[]
    for sd in range(6):
        c=haar_cue_spacings(20,512,seed=900+sd)[:10000]; r=evalD(c,seed=50+sd); cue.append(r)
        print("CUE",sd,f"L64={r['L64']:.3f} S={r['S64']:.3f} D={r['D64']:+.3f} z={r['z64']:+.2f}",flush=True)
    res=dict(rows=rows,cue=cue)
elif part=="D2":
    def lr(path,col):
        v=[]
        for r in csv.DictReader(open(path)):
            try: v.append(float(r[col]))
            except: pass
        return np.diff(np.log(np.array(v)))
    data={"SP500":lr(NB+"cycle140/data/fred_sp500.csv","SP500")[-4096:],"NASDAQ":lr(NB+"cycle138/fred_nasdaqcom.csv","NASDAQCOM")[-4096:]}
    def nll(p,r):
        om,a,g,b=p
        if om<=0 or a<0 or g<0 or b<0 or a+g/2+b>=0.9999: return 1e10
        h=np.empty_like(r); h[0]=np.var(r)
        for t in range(1,len(r)): h[t]=om+(a+g*(r[t-1]<0))*r[t-1]**2+b*h[t-1]
        return 0.5*np.sum(np.log(h)+r**2/h)
    def filt(p,r):
        om,a,g,b=p; h=np.empty_like(r); h[0]=np.var(r)
        for t in range(1,len(r)): h[t]=om+(a+g*(r[t-1]<0))*r[t-1]**2+b*h[t-1]
        return h
    def sim(p,n,innov,rng,h0):
        om,a,g,b=p; r=np.empty(n); h=h0
        for t in range(n):
            r[t]=np.sqrt(h)*innov[t]; h=om+(a+g*(r[t]<0))*r[t]**2+b*h
        return r
    for name,r0 in data.items():
        mu=r0.mean(); r=r0-mu
        best=None
        for x0 in [[1e-6,0.03,0.1,0.88],[2e-6,0.01,0.2,0.85],[5e-7,0.05,0.05,0.9]]:
            x0=np.array(x0); x0[0]=np.var(r)*(1-0.95)
            o=minimize(nll,x0,args=(r,),method="Nelder-Mead",options=dict(maxiter=4000,xatol=1e-10,fatol=1e-6))
            if best is None or o.fun<best.fun: best=o
        p=best.x; h=filt(p,r); zres=r/np.sqrt(h)
        rng=np.random.default_rng(11)
        _,chi_real,chihi_real,_=elder_rule_0d(r0,rng)
        out={"params":p.tolist(),"nll":float(best.fun),"chi_real":chi_real,"chihi_real":chihi_real,"resid_skew":float(((zres-zres.mean())**3).mean()/zres.std()**3)}
        for mode in ["gauss","fhs"]:
            cs=[];ch=[]
            for i in range(200):
                inn=rng.standard_normal(len(r)+500) if mode=="gauss" else rng.choice(zres,len(r)+500)
                y=sim(p,len(r)+500,inn,rng,np.var(r))[500:]+mu
                _,c,chh,_=elder_rule_0d(y,rng); cs.append(c); ch.append(chh)
            cs=np.array(cs); ch=np.array(ch)
            out[mode]=dict(mean=float(cs.mean()),sd=float(cs.std()),q975=float(np.quantile(cs,0.975)),frac_ge=float(np.mean(cs>=chi_real)),z=float((chi_real-cs.mean())/cs.std()),
                           hi_mean=float(ch.mean()),hi_z=float((chihi_real-ch.mean())/ch.std()))
        # sign-flip control: real -r
        _,cneg,_,_=elder_rule_0d(-r0,rng); out["chi_neg"]=cneg
        # IAAFT-free shuffle control of standardized residuals ordering (keeps vol path): residuals permuted, vol from real h
        print(name,json.dumps(out),flush=True); res[name]=out
json.dump(res,open(NB+f"cycle145/{part}_results.json","w"),indent=1,default=float)
