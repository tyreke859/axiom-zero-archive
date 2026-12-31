#!/usr/bin/env python3
# Post hoc: can alternative-frame arrows be predicted by mapping the canonical amino-acid arrow
# through the empirical correspondence between frames? Fit correspondence on organism n,
# but take the canonical arrow from a different organism to avoid copying the same pairs.
import pickle,json
import numpy as np
from frames import *
with open(OUT+'counts.pkl','rb') as f:D=pickle.load(f)
names=list(D);F=['+1','+2','-0','-1','-2']

maps={}
for name,path in SP:
 nt,lens=load(path);c=codon_ids(nt)
 aa=TR[c];gene=np.repeat(np.arange(len(lens)),lens)
 starts=np.r_[0,np.cumsum(lens)[:-1]]
 pos=np.arange(len(c))-starts[gene]
 keep=pos<lens[gene]-1
 fs=frames(c,lens)
 maps[name]={}
 for f in F:
   # Compare alternative-frame codons against each overlapping canonical codon.
   best=None
   options=[]
   for which in [0,1]:
    if f[0]=='+':
      alt_idx=np.flatnonzero(keep)
      canon=aa[alt_idx+which]
    else:
      # reverse index p within gene corresponds approximately to forward index L-1-p
      g=gene[keep];p=pos[keep]
      q=lens[g]-1-p-which
      q=np.maximum(q,0)
      canon=aa[starts[g]+q]
    alt=fs[f][0]
    m=(canon<20)&(alt<20)
    M=np.bincount(canon[m].astype(int)*20+alt[m],minlength=400).reshape(20,20).astype(float)
    # mutual information
    P=M/M.sum();px=P.sum(1);py=P.sum(0)
    mi=float(np.sum(np.where(P>0,P*np.log((P+1e-30)/(px[:,None]*py[None,:]+1e-30)),0)))
    options.append((mi,M,which))
   best=max(options,key=lambda z:z[0])
   maps[name][f]=(best[1]/np.maximum(best[1].sum(1,keepdims=True),1),best[2],best[0])

def asym(C):
 return C-C.T

out={}
for b in ['d2-5','d6-12']:
 print('==',b)
 for f in F:
  vals=[];crossrefs=[]
  for i,n in enumerate(names):
   # source organisms: canonical arrows averaged over all other organisms
   pred=[]
   for m in names:
    if m==n:continue
    C=D[m]['counts']['+0'][b].astype(float)
    S=asym(C)/C.sum()
    T=maps[n][f][0]
    P=T.T@S@T
    if f[0]=='-':P=-P
    pred.append(P[TRI]/np.linalg.norm(P[TRI]))
   pr=np.mean(pred,axis=0)
   C2=D[n]['counts'][f][b].astype(float)
   y=(asym(C2)/C2.sum())[TRI]
   vals.append(corr(pr,y))
  print(f,'projection median',round(float(np.median(vals)),3),'range',round(float(min(vals)),3),round(float(max(vals)),3),
        'alignment',sorted(set(int(maps[n][f][1]) for n in names)))
  out[f'{b}:{f}']=vals
with open(OUT+'projection.json','w') as f:json.dump(out,f,indent=1)
