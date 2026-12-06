
import numpy as np, pandas as pd, json
exec(open('/workspace/axiom-zero/notes/cycle11/subset_h0.py').read().split("rng=np.random")[0])
cchp=['2011fe','2012fr','2015F','2011by','2007sr','2012cg','1981B','1990N','2013aa','2017cbv','2013dy']
sn=sn.sort_values('host_mu')
print('N sn',len(sn)); print('CCHP mu:',sorted(sn.loc[cchp].host_mu.round(2)))
print('others mu:',sorted(sn.drop(cchp).host_mu.round(2)))
Mc=sn.loc[cchp].M.mean(); h_c=H0(Mc); h_f=H0(sn.M.mean())
rng=np.random.default_rng(32)
out={}
for K in [2,3,4]:
  # proximity-matched: for each CCHP SN, draw one SN from its K nearest-in-mu neighbours (incl. itself), no replacement
  idx=list(sn.index); mus=sn.host_mu
  sims=[]
  for _ in range(50000):
    used=set(); Ms=[]
    for s in rng.permutation(cchp):
      cand=[j for j in (mus-mus[s]).abs().sort_values().index if j not in used][:K]
      j=cand[rng.integers(len(cand))]; used.add(j); Ms.append(sn.M[j])
    sims.append(H0(np.mean(Ms)))
  sims=np.array(sims); out[K]=(sims.mean(),sims.std(),float(np.mean(sims<=h_c)))
  print('K',K,'mean %.2f sd %.2f frac<=cchp %.3f'%out[K])
# exact-distance-window null: 11 SNe drawn from mu<max(CCHP mu)
mx=sn.loc[cchp].host_mu.max(); pool=sn[sn.host_mu<=mx+1e-9]
print('pool size mu<=%.2f:'%mx,len(pool), 'H0 pool',round(H0(pool.M.mean()),2))
s2=np.array([H0(pool.M.values[rng.choice(len(pool),11,replace=False)].mean()) for _ in range(100000)])
print('window null mean %.2f sd %.2f frac<= %.3f'%(s2.mean(),s2.std(),np.mean(s2<=h_c)))
# non-CCHP SNe within same window
rest=pool.drop([c for c in cchp if c in pool.index])
print('non-CCHP in window n',len(rest),'H0',round(H0(rest.M.mean()),2))
print('H0 cchp %.2f full %.2f'%(h_c,h_f))
# leave-one-out over CCHP
for s in cchp: print(s, round(H0(sn.loc[[c for c in cchp if c!=s]].M.mean())-h_c,2), round(sn.M[s]-sn.M.mean(),3))

