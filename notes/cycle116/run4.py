import numpy as np, collections
exec(open("run3.py").read().split("# LS-H")[0])
pop=series("pop",2021); old=series("old",2021); wk=series("work",2021); G=series("gdp",2021)
cs=countries(G,(3,),pop,[old,wk])
b0=fe(rows(G,3,[],pop,cs)); b1=fe(rows(G,3,[old,wk],pop,cs))
# cluster bootstrap of reduction
A={c:(rows(G,3,[],pop,[c]),rows(G,3,[old,wk],pop,[c])) for c in cs}; o=[]
for _ in range(1000):
    s=rng.choice(cs,len(cs)); a=[];b=[]
    for i,c in enumerate(s): a+=[(f"{c}{i}",y,x) for _,y,x in A[c][0]]; b+=[(f"{c}{i}",y,x) for _,y,x in A[c][1]]
    o.append(1-(fe(b)[0]-1)/(fe(a)[0]-1))
o=np.array(o)
print(f"LS-K NUTS3 n_ctry {len(cs)} n {len(rows(G,3,[old,wk],pop,cs))}: beta_GDP {b0[0]:.4f} -> {b1[0]:.4f} (coef log65 {b1[1]:.3f}, log20-64 {b1[2]:.3f}); reduction of beta-1 {1-(b1[0]-1)/(b0[0]-1):.2f} boot 95% [{np.percentile(o,2.5):.2f},{np.percentile(o,97.5):.2f}]")
# LS-M physicians, NUTS1 = sum of NUTS2 children
Ph=series("phys",2021); kids=collections.defaultdict(list)
for g in Ph:
    if lev(g)==2 and g in pop: kids[g[:3]].append(g)
r2=[(g[:2],np.log(Ph[g]),[np.log(pop[g]*1e3)]) for g in Ph if lev(g)==2 and g in pop]
r1=[(k[:2],np.log(sum(Ph[g] for g in v)),[np.log(sum(pop[g] for g in v)*1e3)]) for k,v in kids.items()]
cs1=sorted({c for c,n in collections.Counter(c for c,_,_ in r1).items() if n>=2})
r2=[r for r in r2 if r[0] in cs1]; r1=[r for r in r1 if r[0] in cs1]
A=collections.defaultdict(list);B=collections.defaultdict(list)
for r in r2:A[r[0]].append(r)
for r in r1:B[r[0]].append(r)
o=[]
for _ in range(1000):
    s=rng.choice(cs1,len(cs1)); x=[];y=[]
    for i,c in enumerate(s): x+=[(f"{c}{i}",a,b) for _,a,b in A[c]]; y+=[(f"{c}{i}",a,b) for _,a,b in B[c]]
    o.append(fe(x)[0]-fe(y)[0])
o=np.array(o); d=fe(r2)[0]-fe(r1)[0]
print(f"LS-M physicians n_ctry {len(cs1)} {cs1} b2 {fe(r2)[0]:.4f} b1 {fe(r1)[0]:.4f} d21 {d:+.4f} SE {o.std():.4f} P(d<=0) {np.mean(o<=0):.3f}")
