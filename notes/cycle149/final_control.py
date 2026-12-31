#!/usr/bin/env python3
import pickle,json
import numpy as np
from frames import *
with open(OUT+'counts.pkl','rb') as f:D=pickle.load(f)
names=list(D);F=['+0','+1','+2','-0','-1','-2']
def unit(x):return x/(np.linalg.norm(x)+1e-12)
out={}
for kind in ['z','log']:
 print('=== metric',kind,'===')
 print('frame band | observed vs own codon-shuffled | cross-species observed | cross-species residual after removing own shuffled projection | cross-species shuffled')
 for b in BANDS:
  for f in F:
   own=[];cross=[];resid=[];sh=[]
   obs={};res={};shuf={}
   for n in names:
    x=arrow(D[n]['counts'][f][b],kind)
    y=arrow(D[n]['counts']['shuf:'+f][b],kind)
    xc=x-x.mean();yc=y-y.mean()
    beta=float(xc@yc/(yc@yc)) if yc@yc else 0
    obs[n]=x;shuf[n]=y;res[n]=xc-beta*yc
    own.append(corr(x,y))
   for n in names:
    o=[m for m in names if m!=n]
    cross.append(corr(obs[n],np.mean([unit(obs[m]) for m in o],axis=0)))
    resid.append(corr(res[n],np.mean([unit(res[m]) for m in o],axis=0)))
    sh.append(corr(shuf[n],np.mean([unit(shuf[m]) for m in o],axis=0)))
   vals=[float(np.median(a)) for a in [own,cross,resid,sh]]
   out[f'{kind}:{b}:{f}']=vals
   print(f,b,' '.join(f'{x:+.3f}' for x in vals))

# Independent analytic check for forward +1 adjacent pairs:
# Count codon triplets? Simpler: compare shuffled nucleotide expectation.
# Check total counts symmetry under reverse translation for aligned reverse frame is not expected.
print('\nTotals',sum(D[n]['n'] for n in names),sum(D[n]['codons'] for n in names))
with open(OUT+'final_control.json','w') as f:json.dump(out,f,indent=1)
