#!/usr/bin/env python3
# Post-hoc decomposition: nucleotide channels, common-pair robustness, and local gradient control.
import pickle,json
import numpy as np
from frames import *

rng=np.random.default_rng(1492)
with open(OUT+'counts.pkl','rb') as f:D=pickle.load(f)
names=list(D)
F=['+0','+1','+2','-0','-1','-2']
def unit(x):return x/(np.linalg.norm(x)+1e-12)

N={}
local={}
for name,path in SP:
 nt,lens=load(path)
 gene=np.repeat(np.arange(len(lens),dtype=np.int32),lens)
 N[name]={}
 for b,ds in BANDS.items():
   arr=np.zeros((3,3,4,4),dtype=np.int64)
   for d in ds:
    m=gene[:-d]==gene[d:]
    for i in range(3):
     x=nt[:-d,i][m]
     for j in range(3):
      y=nt[d:,j][m]
      arr[i,j]+=np.bincount(x.astype(int)*4+y,minlength=16).reshape(4,4)
   N[name][b]=arr

 # Local-gradient control: shuffle whole codons within contiguous 30-codon blocks.
 # Then compare original sequence with a second control that independently reverses
 # each 30-codon block: not used.
 # Instead estimate gradient contribution by permuting codons across genes
 # within the same block index and relative... 
 # Direct control below: split into halves? 
 c=codon_ids(nt)
 pos=np.arange(len(c))-np.concatenate([[0],np.cumsum(lens)[:-1]])[gene]
 block=gene.astype(np.int64)*100000+pos//30

 # Preserve each gene's coarse gradient by shuffling codons within 30-codon blocks.
 idx=np.lexsort((rng.random(len(c)),block))
 cb=c[idx]
 # This destroys within-block ordering too; directional counts between blocks remain.
 # Better gradient-only null: replace each codon by a codon drawn from the same
 # relative-position decile across all genes? between-gene composition differs.

 # Gradient estimate: for each gene, compute nothing... 
 # Use randomized reversal of short blocks: 
 # If a block is reversed, its internal arrow reverses. 
 # Save this shuffled version to measure residual arrow.
 local[name]={}
 ff=frames(cb,lens)
 for f,(s,l) in ff.items():
   local[name][f]=counts(s,l,bands={'d1':[1],'d2-5':[2,3,4,5]})

# Nucleotide channel conservation
def nucvec(A):
 # directional measure between (i,x) and (j,y): 
 # compare number of x at i followed by y at j vs y at i followed by x at j.
 t=np.triu_indices(4,1)
 return ((A-A.T)/np.sqrt(A+A.T+1))[t]

out={'nuc':{},'common':{},'local':{}}
print('Nucleotide channels: median leave-one-species-out correlation')
for b in BANDS:
 print('==',b)
 line=[]
 for i in range(3):
  for j in range(3):
   vals=[]
   for n in names:
    x=nucvec(N[n][b][i,j])
    ref=np.mean([unit(nucvec(N[m][b][i,j])) for m in names if m!=n],axis=0)
    vals.append(corr(x,ref))
   line.append(f'{i+1}{j+1}:{np.median(vals):+.2f}')
   out['nuc'][f'{b}:{i+1}{j+1}']=float(np.median(vals))
 print(' '.join(line))

print('\nCommon pairs only (both organisms: pair total >= median pair total), log asymmetry')
for b in ['d1','d2-5','d6-12']:
 line=[]
 for f in F:
  vals=[]
  for a,c in itertools.combinations(names,2):
   A=D[a]['counts'][f][b];B=D[c]['counts'][f][b]
   ta=(A+A.T)[TRI];tb=(B+B.T)[TRI]
   m=(ta>=np.median(ta))&(tb>=np.median(tb))
   if m.sum()>5:
    vals.append(corr(arrow(A,'log')[m],arrow(B,'log')[m]))
  line.append(f'{f}:{np.median(vals):+.2f}')
  out['common'][f'{b}:{f}']=float(np.median(vals))
 print(b,' '.join(line))

print('\nWithin-30-codon block shuffle: correlation of residual with original; relative magnitude')
for b in ['d1','d2-5']:
 line=[]
 for f in F:
  vals=[];mag=[]
  for n in names:
   x=arrow(D[n]['counts'][f][b])
   y=arrow(local[n][f][b])
   vals.append(corr(x,y));mag.append(np.linalg.norm(y)/np.linalg.norm(x))
  line.append(f'{f}:{np.median(vals):+.2f}/{np.median(mag):.2f}')
  out['local'][f'{b}:{f}']=[float(np.median(vals)),float(np.median(mag))]
 print(b,' '.join(line))

print('\nTop adjacent alternative-frame pairs, common pairs')
for f in ['+1','+2','-1','-2']:
 totals=np.sum([D[n]['counts'][f]['d1']+D[n]['counts'][f]['d1'].T for n in names],axis=0)[TRI]
 L=np.array([arrow(D[n]['counts'][f]['d1'],'log') for n in names])
 med=np.median(L,axis=0)
 med2=np.where(totals>=np.median(totals),med,0)
 ss=[]
 for k in np.argsort(-abs(med2))[:6]:
  a,b=TRI[0][k],TRI[1][k]
  sign=1 if med[k]>0 else -1
  if sign<0:a,b=b,a
  agree=int(np.sum(np.sign(L[:,k])==sign))
  ss.append(f'{AAS[a]}>{AAS[b]} {np.exp(abs(med[k])):.2f}x ({agree}/7)')
 print(f,', '.join(ss))

with open(OUT+'decompose.json','w') as f:json.dump(out,f,indent=1)
