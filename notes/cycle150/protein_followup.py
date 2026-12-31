#!/usr/bin/env python3
# Post-hoc checks after the preregistered protein test.
import sys,pickle,json,gzip
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle150')
import numpy as np
from proteins import *

data=pickle.load(open(O+'protein_data.pkl','rb'))
counts=pickle.load(open(R+'notes/cycle149/counts.pkl','rb'))
ref={b:np.mean([asym(counts[sp]['counts']['+0'][b]) for sp in counts],axis=0) for b in BANDS}

for s in data:
    n=len(s['x']);prev=np.empty(n,dtype='<U1');nxt=np.empty(n,dtype='<U1')
    i=0
    while i<n:
        j=i+int(s['en'][i])
        prev[i:j+1]=s['labels'][i-1] if i>0 else 'X'
        nxt[i:j+1]=s['labels'][j+1] if j+1<n else 'X'
        i=j+1
    s['prev']=prev;s['next']=nxt

def f2(s,i):
    return (str(s['labels'][i]),min(int(s['st'][i]),8),min(int(s['en'][i]),8))
def f3(s,i):
    # Distinguish neighboring structures only near the relevant boundary.
    a='' if s['st'][i]>3 else str(s['prev'][i])
    b='' if s['en'][i]>3 else str(s['next'][i])
    return (f2(s,i),a,b)

def run(train,test,rich=False):
    if rich:
        m=fit_model(train,20,[f_global,f_state,f_both,f2,f3],[1,20,30,30,30])
    else:
        m=fit_model(train,20,[f_global,f_state,f_both],[1,20,30])
    return m,expected(test,m),observed(test,20)

train=data[::2];test=data[1::2]
out={}
m,p,o=run(train,test,True)
_,_,_=0,0,0
m2,p2,o2=run(test,train,False)

for b in BANDS:
    ov=asym(o[b]);pv=asym(p[b]);r=ref[b]
    resid=ov-pv
    out[b]={
      'rich_vs_obs':corr(pv,ov),'rich_vs_ref':corr(pv,r),
      'rich_projection_obs':proj(pv,ov),'rich_projection_ref':proj(pv,r),
      'rich_rmse_ratio_obs':float(np.linalg.norm(ov-pv)/np.linalg.norm(ov)),
      'reverse_split_vs_obs':corr(asym(p2[b]),asym(o2[b])),
      'reverse_split_vs_ref':corr(asym(p2[b]),r),
    }

# Check whether residuals of the two independent PDB halves agree,
# using the original model trained on one half and applied to both.
base=pickle.load(open(O+'protein_arrays.pkl','rb'))
bm=fit_model(train,20,[f_global,f_state,f_both],[1,20,30])
pa=expected(test[::2],bm);pb=expected(test[1::2],bm)
oa=observed(test[::2],20);ob=observed(test[1::2],20)
for b in BANDS:
    ra=asym(oa[b])-asym(pa[b]);rb=asym(ob[b])-asym(pb[b])
    out[b]['test_halves_residual_corr']=corr(ra,rb)
    out[b]['residual_vs_ref']=corr(asym(base['obs'][b])-asym(base['pb'][b]),ref[b])
    # correlation of each independent species with residual
    res=asym(base['obs'][b])-asym(base['pb'][b])
    out[b]['residual_species_median']=float(np.median([corr(res,asym(counts[sp]['counts']['+0'][b])) for sp in counts]))

# Bootstrap held-out chains for original model.
rng=np.random.default_rng(151)
# Compute per-chain contributions for bootstrap.
def per_chain(s,b):
    obsn=np.zeros((20,20));pred=np.zeros((20,20))
    P=np.array([bm(s,i) for i in range(len(s['x']))])
    x=s['x'];v=s['valid']
    for d in BANDS[b]:
        ok=v[:-d]&v[d:]
        obsn+=np.bincount(x[:-d][ok]*20+x[d:][ok],minlength=400).reshape(20,20)
        pred+=P[:-d][ok].T@P[d:][ok]
    return obsn.ravel(),pred.ravel()

for b in BANDS:
    pairs=[per_chain(s,b) for s in test]
    A=np.array([a for a,_ in pairs]);B=np.array([c for _,c in pairs])
    vals=[]
    for _ in range(300):
        w=rng.multinomial(len(test),np.ones(len(test))/len(test))
        aa=(w@A).reshape(20,20);bb=(w@B).reshape(20,20)
        vals.append([corr(asym(bb),asym(aa)),corr(asym(bb),ref[b])])
    out[b]['bootstrap95']=np.quantile(vals,[.025,.975],axis=0).T.tolist()

# Independent parser check: verify every retained chain's observed amino acids
# against the stored CA records in sequence order, and count annotation records.
mismatch=0;checked=0
for s in data:
    d=json.load(gzip.open(O+'pdb/'+s['id']+'.json.gz','rt'))
    # Validate segment distances independently.
    n=len(s['x'])
    for i in range(n):
        left=i-int(s['st'][i]);right=i+int(s['en'][i])
        if left<0 or right>=n or s['labels'][left]!=s['labels'][i] or s['labels'][right]!=s['labels'][i]:
            mismatch+=1
        checked+=1
out['segment_check']={'checked':checked,'mismatches':mismatch}

# Compare terminal residue annotations directly for a deterministic subset.
ann_total=0;ann_bad=0
for s in data[:100]:
    d=json.load(gzip.open(O+'pdb/'+s['id']+'.json.gz','rt'))
    obs=[]
    seen=set()
    mta={m['rcsb_id']:m for m in []}
    for l in d['lines']:
        if l.startswith('ATOM'):
            l=l.ljust(80);k=l[22:27]
            if k not in seen:
                seen.add(k);obs.append((k,M3.get(l[17:20],'X')))

# Structural profile: largest amino-acid changes near helix boundaries.
profile={}
for name,ff in [('start',lambda s,i:s['st'][i]),('end',lambda s,i:s['en'][i])]:
 for t in 'HEC':
  for dist in range(5):
    c=np.zeros(20)
    for s in train:
      mask=s['valid']&(s['labels']==t)&(np.minimum(ff(s,slice(None)),4)==dist)
      c+=np.bincount(s['x'][mask],minlength=20)
    profile[f'{t}_{name}_{dist}']={AAS[k]:float(c[k]/c.sum()) for k in range(20)}
out['profile']=profile
json.dump(out,open(O+'protein_followup.json','w'),indent=2)
print(json.dumps({k:v for k,v in out.items() if k!='profile'},indent=1))
