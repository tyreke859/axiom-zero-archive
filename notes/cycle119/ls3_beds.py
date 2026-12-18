"""Cycle 119 LS-3: Eurostat 2021 hospital beds NUTS2->NUTS1 drift; is it carried by single-NUTS2 NUTS1 regions?"""
import pickle, collections
import numpy as np
rng=np.random.default_rng(11904)
ep=pickle.load(open("/workspace/axiom-zero/notes/cycle116/eurostat.pkl","rb"))
def get_t(key,t="2021"): return {g:v for (g,tm),v in ep[key].items() if tm==t and v is not None and v>0}
pop=get_t("pop"); beds=get_t("beds")
f=[g for g in beds if len(g)==4 and g in pop and not g.endswith("Z")]
cmap=collections.defaultdict(list)
for g in f: cmap[g[:3]].append(g)
ctry_c=collections.Counter(c[:2] for c in cmap)
valid=sorted(c for c,n in ctry_c.items() if n>=2)
cl=sorted(c for c in cmap if c[:2] in valid)
print('countries',len(valid),'NUTS1',len(cl),'NUTS2',sum(len(cmap[c]) for c in cl))
def demean(a,gr):
    o=a.astype(float).copy()
    for g in set(gr): o[gr==g]-=o[gr==g].mean()
    return o
def fe(cols,y,gr):
    Xd=np.column_stack([demean(c,gr) for c in cols]); b,*_=np.linalg.lstsq(Xd,demean(y,gr),rcond=None); return b
def drift(units):
    fl=[];flp=[];fly=[];fct=[]
    blp=[];bly=[];bct=[];bn=[]
    for c in units:
        ch=cmap[c]; ps=np.array([pop[g] for g in ch]); ys=np.array([beds[g] for g in ch])
        flp.append(np.log10(ps)); fly.append(np.log10(ys)); fct+= [c[:2]]*len(ch)
        blp.append(np.log10(ps.sum())); bly.append(np.log10(ys.sum())); bct.append(c[:2]); bn.append(len(ch))
    lp_f=np.concatenate(flp); ly_f=np.concatenate(fly); ct_f=np.array(fct)
    bf=fe([lp_f],ly_f,ct_f)[0]; bb=fe([np.array(blp)],np.array(bly),np.array(bct))[0]
    return bf,bb,bf-bb,np.array(bn)
def boot(units,B=2000):
    by=collections.defaultdict(list)
    for c in units: by[c[:2]].append(c)
    cs=[c for c in by if len(by[c])>=1]
    out=[]
    for _ in range(B):
        idx=[]
        for c in cs: idx+=list(rng.choice(by[c],len(by[c])))
        # ensure each country appears; FE ok
        try: out.append(drift(idx)[2])
        except Exception: pass
    return np.percentile(out,[2.5,97.5])
bf,bb,d,bn=drift(cl); lo,hi=boot(cl)
print(f"all NUTS1: beta_NUTS2={bf:.4f} beta_NUTS1={bb:.4f} d={d:+.4f} [{lo:+.4f},{hi:+.4f}]  single-NUTS2 NUTS1: {(bn==1).sum()}/{len(bn)}")
multi=[c for c in cl if len(cmap[c])>=2]
# countries with >=2 multi NUTS1? keep all countries; FE uses country means
bf,bb,d,bn=drift(multi); lo,hi=boot(multi)
print(f"LS3 multi-NUTS2 NUTS1 only ({len(multi)}): beta_NUTS2={bf:.4f} beta_NUTS1={bb:.4f} d={d:+.4f} [{lo:+.4f},{hi:+.4f}]")
single=[c for c in cl if len(cmap[c])==1]
print('single-NUTS2 NUTS1 units:',single)
# per-country drift contribution: leave-one-country-out
print('leave-one-country-out d:')
for c in valid:
    u=[x for x in cl if x[:2]!=c]
    print(f"  drop {c}: d={drift(u)[2]:+.4f}")
