#!/usr/bin/env python3
import pickle,json
import numpy as np
from frames import *

with open(OUT+'counts.pkl','rb') as f:D=pickle.load(f)
names=list(D)
F=['+0','+1','+2','-0','-1','-2']
def mat(v):
 M=np.zeros((20,20)); M[TRI]=v
 return M-M.T
def unit(x):return x/(np.linalg.norm(x)+1e-12)
rng=np.random.default_rng(11)
perms=[rng.permutation(20) for _ in range(999)]

def pval(x,y):
 X=mat(x);obs=abs(corr(x,y))
 vals=[abs(corr(X[np.ix_(p,p)][TRI],y)) for p in perms]
 return (1+sum(a>=obs for a in vals))/1000

# Exact reverse mapping check
nt,lens=load(SP[0][1]);c=codon_ids(nt[:sum(lens[:3])]);ls=lens[:3]
fr=frames(c,ls)
s=''.join(NB[i] for i in nt[:ls[0]].reshape(-1))
rc=s.translate(str.maketrans('ACGT','TGCA'))[::-1]
ok=True
for st in ['+','-']:
 for off in range(3):
  seq=s if st=='+' else rc
  n=ls[0] if (st,off)==('+',0) else ls[0]-1
  exp=[TR[codons.index(seq[3*j+off:3*j+off+3])] for j in range(n)]
  ok &= bool(np.array_equal(exp,fr[st+str(off)][0][:n]))
print('brute-force frame check',ok)

# Determine which reverse-frame triplets lie entirely inside canonical codon.
print('\nAdditive (single amino-acid potential) fraction and robustness')
out={}
for b in BANDS:
 print('==',b)
 out[b]={}
 for f in F:
  rr=[];ll=[];adds=[];pairs=[]
  for n in names:
   C=D[n]['counts'][f][b]
   L=arrow(C,'log')
   M=mat(L)
   pot=M.mean(axis=1)
   Add=pot[:,None]-pot[None,:]
   adds.append(float(1-np.sum((M-Add)**2)/np.sum(M**2)))
   others=[m for m in names if m!=n]
   ref=np.mean([unit(arrow(D[m]['counts'][f][b],'log')) for m in others],axis=0)
   ll.append(corr(L,ref))
   z=arrow(C); zref=np.mean([unit(arrow(D[m]['counts'][f][b])) for m in others],axis=0)
   rr.append(corr(z,zref))
  # one representative significance test per frame: E. coli vs human (independent organisms)
  x=arrow(D['ecoli']['counts'][f][b]);y=arrow(D['hsapiens']['counts'][f][b])
  p=pval(x,y)
  # average across domains to reduce bacterial weighting
  dom={}
  for domain in 'BAE':
   dom[domain]=np.mean([unit(arrow(D[n]['counts'][f][b])) for n in names if FAM[n]==domain],axis=0)
  dc=[corr(dom['B'],dom['A']),corr(dom['B'],dom['E']),corr(dom['A'],dom['E'])]
  print(f,'log-median',round(float(np.median(ll)),3),'additive',round(float(np.median(adds)),3),
    'Ecoli-human',round(corr(x,y),3),'p',round(p,3),'domains BA BE AE',np.round(dc,3).tolist())
  out[b][f]=dict(log_median=float(np.median(ll)),additive=float(np.median(adds)),ecoli_human=corr(x,y),p=p,domain=dc)

# Top canonical and alternative pairs
for f in F:
 print('\nTop conserved pairs',f, 'd2-5')
 Z=np.array([arrow(D[n]['counts'][f]['d2-5']) for n in names])
 med=np.median(Z,axis=0)
 agree=np.minimum((Z>0).sum(0),(Z<0).sum(0))
 for k in np.argsort(-abs(med))[:8]:
   a,b=TRI[0][k],TRI[1][k]
   if med[k]<0:a,b=b,a
   ratios=[]
   for n in names:
    C=D[n]['counts'][f]['d2-5']
    ratios.append(C[a,b]/max(C[b,a],1))
   print(AAS[a]+'->'+AAS[b], 'median z',round(abs(float(med[k])),2),'minority species',int(agree[k]),'ratio median',round(float(np.median(ratios)),3))

with open(OUT+'check.json','w') as f:json.dump(out,f,indent=1)
