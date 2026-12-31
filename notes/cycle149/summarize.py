#!/usr/bin/env python3
import pickle,json,itertools
import numpy as np
from frames import *

with open(OUT+'counts.pkl','rb') as f:D=pickle.load(f)
names=list(D)
F=['+0','+1','+2','-0','-1','-2']

def mat(v,K=20):
 t=np.triu_indices(K,1)
 M=np.zeros((K,K));M[t]=v;M.T[t]=-v
 return M

rng=np.random.default_rng(7)
perms=[rng.permutation(20) for _ in range(2000)]
def perm_p(x,y):
 X=mat(x);Y=mat(y);obs=corr(x,y)
 vals=[]
 for p in perms:
   Xp=X[np.ix_(p,p)]
   vals.append(corr(Xp[TRI],y))
 vals=np.abs(vals)
 return float((1+np.sum(vals>=abs(obs)))/(1+len(vals)))

def v(n,k,b,kind='z'):return arrow(D[n]['counts'][k][b],kind)
def unit(x):return x/(np.linalg.norm(x)+1e-12)

res={}
for b in BANDS:
 print('\n===',b,'===')
 print('frame | alt vs other-species canonical | same alt across other species | alt vs synonymous-shuffled same frame | shuffled-syn alt vs canonical | codon-shuffled vs canonical')
 res[b]={}
 for fr in F:
  rows=[]
  for n in names:
   others=[m for m in names if m!=n]
   canon=np.mean([unit(v(m,'+0',b)) for m in others],axis=0)
   same=np.mean([unit(v(m,fr,b)) for m in others],axis=0)
   x=v(n,fr,b)
   xs=v(n,'syn:'+fr,b);xc=v(n,'shuf:'+fr,b)
   rows.append([corr(x,canon),corr(x,same),corr(x,xs),corr(xs,canon),corr(xc,canon)])
  A=np.array(rows)
  print(fr,'median',np.round(np.median(A,axis=0),3).tolist())
  print('   per species vs canonical:', ' '.join(f'{n}:{A[i,0]:+.2f}' for i,n in enumerate(names)))
  print('   per species same-frame :', ' '.join(f'{n}:{A[i,1]:+.2f}' for i,n in enumerate(names)))
  res[b][fr]={'rows':A.tolist()}

 print('synonymous third-base layer:')
 ww=[]
 for n in names:
   x=arrow(D[n]['w'][b])
   others=np.mean([unit(arrow(D[m]['w'][b])) for m in names if m!=n],axis=0)
   z=np.sqrt(np.mean(x*x))
   ww.append(corr(x,others))
   C=D[n]['w'][b]
   t=np.triu_indices(4,1)
   tops=sorted(range(6),key=lambda k:-abs(x[k]))[:3]
   print(' ',n,'corr',round(corr(x,others),3),'rmsZ',round(float(z),2),
     ' '.join(f'{NB[t[0][k]]}{NB[t[1][k]]}:{C[t[0][k],t[1][k]]}/{C[t[1][k],t[0][k]]}' for k in tops))
 res[b]['wobble']=ww

with open(OUT+'summary.json','w') as f:json.dump(res,f,indent=1)
