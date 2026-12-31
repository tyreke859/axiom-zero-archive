#!/usr/bin/env python3
# Post-hoc: compare structural single-position model with adjacent-pair Markov propagation.
import sys,pickle,json
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle150')
import numpy as np
from proteins import *

data=pickle.load(open(O+'protein_data.pkl','rb'))
counts=pickle.load(open(R+'notes/cycle149/counts.pkl','rb'))
ref={b:np.mean([asym(counts[sp]['counts']['+0'][b]) for sp in counts],axis=0) for b in BANDS}

def model(train,test):
    C=np.zeros((3,20,20));I=np.zeros((3,20))
    for s in train:
      v=s['valid'];x=s['x']
      for ti,t in enumerate('HEC'):
        m=v[:-1]&v[1:]&(s['labels'][:-1]==t)&(s['labels'][1:]==t)
        C[ti]+=np.bincount(x[:-1][m]*20+x[1:][m],minlength=400).reshape(20,20)
    adj={1:[1]}
    obs=observed(train,20,adj)[1]
    pi=np.bincount(np.concatenate([s['x'][s['valid']] for s in train]),minlength=20).astype(float)
    pi/=pi.sum()
    T=(obs+.5)/(obs+.5).sum(1,keepdims=True)
    Ts=[]
    for ti in range(3):
        Ts.append((C[ti]+20*T)/(C[ti]+20*T).sum(1,keepdims=True))
    out={k:{b:np.zeros((20,20)) for b in BANDS} for k in ['markov','state_markov']}
    for s in test:
      x=s['x'];v=s['valid'];n=len(x)
      J=np.zeros((n,20,20))
      G=np.zeros((n,20,20))
      for i in range(n):
        J[i]=np.diag(pi);G[i]=np.diag(pi)
      for d in range(1,13):
        m=n-d
        if d==1:
          for i in range(m):
            J[i]=np.diag(pi)@T
            t=s['labels'][i]
            M=Ts['HEC'.index(t)] if t==s['labels'][i+1] else T
            G[i]=np.diag(pi)@M
        else:
          J[:m]=J[:m]@T
          same=s['labels'][:m]==s['labels'][d:d+m]
          prevlabels=s['labels'][d-1:d-1+m]
          nxtlabels=s['labels'][d:d+m]
          z=G[:m]
          New=z@T
          for ti,t in enumerate('HEC'):
            mask=(prevlabels==t)&(nxtlabels==t)
            New[mask]=z[mask]@Ts[ti]
          G[:m]=New
        for b,ds in BANDS.items():
          if d in ds:
            ok=v[:m]&v[d:d+m]
            out['markov'][b]+=J[:m][ok].sum(0)
            out['state_markov'][b]+=G[:m][ok].sum(0)
    return out

train=data[::2];test=data[1::2]
a=pickle.load(open(O+'protein_arrays.pkl','rb'))
mm=model(train,test)

# Fit linear combination on training chains only, then evaluate on test chains.
bm=fit_model(train,20,[f_global,f_state,f_both],[1,20,30])
ptr=expected(train,bm);otr=observed(train,20)
mtr=model(train,train)

res={}
for b in BANDS:
 o=asym(a['obs'][b]);r=ref[b]
 X=np.stack([asym(ptr[b]),asym(mtr['markov'][b])],1)
 coef=np.linalg.lstsq(X,asym(otr[b]),rcond=None)[0]
 comb=coef[0]*asym(a['pb'][b])+coef[1]*asym(mm['markov'][b])
 row={'coef':coef.tolist()}
 for name,p in [('struct',asym(a['pb'][b])),('markov',asym(mm['markov'][b])),
                ('state_markov',asym(mm['state_markov'][b])),('combined',comb)]:
   row[name]=dict(test=corr(p,o),ref=corr(p,r),
      rmse_test=float(np.linalg.norm(o-p)/np.linalg.norm(o)),
      rmse_ref=float(np.linalg.norm(r-p)/np.linalg.norm(r)),
      median_species=float(np.median([corr(p,asym(counts[sp]['counts']['+0'][b])) for sp in counts])))
 res[b]=row
json.dump(res,open(O+'combined.json','w'),indent=2)
print(json.dumps(res,indent=1))
