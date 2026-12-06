# Cycle 30: H13.5 — intrinsic-rate lexicon (i.i.d. from a disjoint, leave-author-out corpus) and the shuffle null,
# vs real text and Simon S2b (real novelty positions). Metrics: V, hapax, slopes, Heaps, P(hapax | birth quartile), gap CV burstiness.
import re, sys, numpy as np
from collections import Counter, defaultdict
def load(fn):
    t = open(fn, encoding='utf-8', errors='ignore').read()
    a = t.find('*** START'); b = t.find('*** END')
    return re.findall(r"[a-z]+", t[t.find('\n', a)+1:b].lower())
def stats(seq):
    c = Counter(seq); f = np.array(sorted(c.values(), reverse=True), float)
    N = f.sum(); V = len(f); r = np.arange(1, V+1)
    def slope(lo, hi):
        hi = min(hi, V); s = slice(lo-1, hi); return np.polyfit(np.log(r[s]), np.log(f[s]), 1)[0]
    return dict(V=V, hap=(f==1).sum()/V, s1=slope(10,1000), s2=slope(100,V//10), top=f[0]/N)
def heaps(seq):
    n=len(seq); out=[]
    for k in [64,8]:
        out.append(len(set(seq[:n//k])))
    return out
def birthq(seq):
    n=len(seq); b={}
    for i,x in enumerate(seq):
        if x not in b: b[x]=i
    c=Counter(seq); q=np.zeros(4); h=np.zeros(4)
    for x,i in b.items():
        k=min(3,4*i//n); q[k]+=1; h[k]+= c[x]==1
    return h/q
def burst(seq, lo=10, hi=100):
    pos=defaultdict(list)
    for i,x in enumerate(seq): pos[x].append(i)
    cvs=[]
    for x,p in pos.items():
        if lo<=len(p)<=hi:
            g=np.diff(p); cvs.append(g.std()/g.mean())
    cvs=np.array(cvs); return np.median(cvs), np.mean(cvs>1.5), len(cvs)
def simon_fill(seq, rng):
    n=len(seq); seen=set(); new=np.zeros(n,bool)
    for i,x in enumerate(seq):
        if x not in seen: new[i]=True; seen.add(x)
    toks=np.empty(n,np.int64); nxt=0; u=rng.random(n)
    for i in range(n):
        if i==0 or new[i]: toks[i]=nxt; nxt+=1
        else: toks[i]=toks[int(u[i]*i)]
    return toks.tolist()
L='lex/'
authors={'dickens':['pg1400','pg98'],'austen':['pg158','pg161']}
lexfiles=['pg1400','pg98','pg158','pg161','pg76','pg74','pg1260','pg145','pg110','pg345','pg35','pg219','pg120','pg2852','pg174','pg599']
lexw={k:load(L+k+'.txt') for k in lexfiles}
targets=[('Moby-Dick','../cycle27/pg2701.txt',None),('Pride&Prejudice','../cycle27/pg1342.txt','austen'),('Frankenstein','../cycle27/pg84.txt',None),('Copperfield','../cycle29/pg766.txt','dickens')]
def row(name, seq):
    s=stats(seq); h=heaps(seq); bq=birthq(seq); bu=burst(seq)
    print(f"  {name:14s} V={s['V']:6d} hap={s['hap']:.3f} s10-1000={s['s1']:.3f} s100-V/10={s['s2']:.3f} top={s['top']:.4f} V(N/64)={h[0]:5d} V(N/8)={h[1]:6d} P(hap|bq)={np.round(bq,3).tolist()} gapCV med={bu[0]:.2f} frac>1.5={bu[1]:.2f} (n={bu[2]})")
seeds=[int(x) for x in sys.argv[1:]] or [30]
for tname,fn,auth in targets:
    w=load(fn); N=len(w)
    keep=[k for k in lexfiles if not (auth and k in authors[auth])]
    lc=Counter(); [lc.update(lexw[k]) for k in keep]
    words=np.array(list(lc.keys())); p=np.array(list(lc.values()),float); M=p.sum(); p/=M
    tc=Counter(w); miss_types=sum(1 for x in tc if x not in lc); miss_tok=sum(v for x,v in tc.items() if x not in lc)
    print(f"== {tname} N={N}  lexicon: {len(keep)} texts, M={int(M)} tokens, {len(lc)} types; target types absent from lexicon {miss_types}/{len(tc)} ({miss_types/len(tc):.3f}), tokens {miss_tok/N:.4f}")
    row('REAL', w)
    for sd in seeds:
        rng=np.random.default_rng(sd)
        sh=list(w); rng.shuffle(sh); row(f'SHUF s{sd}', sh)
        lx=rng.choice(len(words), size=N, p=p).tolist(); row(f'LEX s{sd}', lx)
        row(f'S2b s{sd}', simon_fill(w, rng))

