#!/usr/bin/env python3
import itertools, json, glob, pickle
import numpy as np

ROOT='/workspace/axiom-zero/'
OUT=ROOT+'notes/cycle149/'
rng=np.random.default_rng(149)
AAS='ACDEFGHIKLMNPQRSTVWY'
base='TCAG'
table='FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG'
# Standard ordering: rows first base T,C,A,G; second base T,C,A,G; third T,C,A,G
CODE={}
for i,c in enumerate(itertools.product(base,repeat=3)):
    CODE[''.join(c)]=table[i]
assert CODE['ATG']=='M' and CODE['TGG']=='W' and CODE['GGG']=='G' and CODE['TAA']=='*'
NB='ACGT'
codons=[''.join(c) for c in itertools.product(NB,repeat=3)]
TR=np.array([AAS.index(CODE[c]) if CODE[c]!='*' else 20 for c in codons],dtype=np.int16)
TRI=np.triu_indices(20,1)
BANDS={'d1':[1],'d2-5':[2,3,4,5],'d6-12':list(range(6,13))}
SP=[]
for p in sorted(glob.glob(ROOT+'notes/cycle12[678]/data/*.fna')):
    SP.append((p.split('/')[-1].split('_')[0],p))
FAM={'ecoli':'B','bsubtilis':'B','btheta':'B','mjannaschii':'A','hvolcanii':'A','scerevisiae':'E','hsapiens':'E'}

def load(path):
    out=[];seen=set();seq=[]
    def add():
        if not seq:return
        s=''.join(seq).upper().replace('U','T')
        L=len(s)//3
        if L<120:return
        s=s[90:3*(L-30)]
        if s in seen:return
        if set(s)-set(NB):return
        # require mostly valid canonical translation
        seen.add(s);out.append(s)
    with open(path) as f:
        for line in f:
            line=line.strip()
            if line.startswith('>'):
                add();seq=[]
                if len(out)>=5000:break
            elif line:seq.append(line)
        else:add()
    lut=np.full(256,255,dtype=np.uint8)
    for i,c in enumerate(NB):lut[ord(c)]=i
    arr=np.concatenate([np.frombuffer(s.encode(),dtype=np.uint8) for s in out])
    lens=np.array([len(s)//3 for s in out])
    return lut[arr].astype(np.int16).reshape(-1,3),lens

def codon_ids(nt):
    return nt[:,0]*16+nt[:,1]*4+nt[:,2]

def decode(c):
    return np.stack([c//16,(c//4)%4,c%4],axis=1).astype(np.int16)

def frames(c,lens):
    nt=decode(c).reshape(-1)
    starts=np.concatenate([[0],np.cumsum(lens)[:-1]])*3
    result={}
    # Build forward and reverse nucleotides per gene by vectorization.
    gene=np.repeat(np.arange(len(lens)),lens)
    cod_pos=np.arange(len(c))-starts[gene]//3
    for strand in ['+','-']:
      for off in range(3):
        if strand=='+' and off==0:
            result['+0']=(TR[c],lens.copy());continue
        # Drop one codon from each gene to stay within boundaries for shifted frames.
        keep=cod_pos<lens[gene]-1
        idx=np.flatnonzero(keep)
        g=gene[idx];p=cod_pos[idx]
        if strand=='+':
            pos=starts[g]+3*p+off
            trip=np.stack([nt[pos+k] for k in range(3)],axis=1)
        else:
            # reverse-complement strand: position q maps to original position end-1-q
            end=starts[g]+3*lens[g]
            q=3*p+off
            trip=np.stack([3-nt[end-1-(q+k)] for k in range(3)],axis=1)
        cid=codon_ids(trip)
        result[strand+str(off)]=(TR[cid],lens-1)
    return result

def counts(seq,lens,K=20,bands=BANDS):
    gene=np.repeat(np.arange(len(lens),dtype=np.int32),lens)
    out={}
    for b,ds in bands.items():
        C=np.zeros(K*K,dtype=np.int64)
        for d in ds:
            x=seq[:-d];y=seq[d:]
            m=(gene[:-d]==gene[d:])&(x<K)&(y<K)
            C+=np.bincount(x[m].astype(np.int32)*K+y[m],minlength=K*K)
        out[b]=C.reshape(K,K)
    return out

def arrow(C,kind='z'):
    K=C.shape[0];t=np.triu_indices(K,1)
    a=C[t].astype(float);b=C.T[t].astype(float)
    if kind=='z':return (a-b)/np.sqrt(a+b+1)
    if kind=='log':return np.log((a+.5)/(b+.5))
    if kind=='norm':return (a-b)/max(1,C.sum())*1e4

def corr(x,y):
    x=np.asarray(x);y=np.asarray(y)
    if np.std(x)==0 or np.std(y)==0:return 0.
    return float(np.corrcoef(x,y)[0,1])

def synshuffle(c,rng):
    aa=TR[c]
    return c

def main():
  data={}
  for name,path in SP:
    nt,lens=load(path);c=codon_ids(nt)
    f=frames(c,lens)
    entry={'n':len(lens),'codons':int(len(c)),'counts':{}}
    for k,(s,l) in f.items():
        entry['counts'][k]=counts(s,l)
    gene=np.repeat(np.arange(len(lens)),lens)
    aa=TR[c]

    # synonymous permutation within each gene
    key=gene.astype(np.int64)*21+aa
    i1=np.argsort(key,kind='stable')
    i2=np.lexsort((rng.random(len(c)),key))
    cs=c.copy();cs[i1]=c[i2]
    assert np.array_equal(TR[cs],aa)

    # whole-codon permutation within each gene destroys protein order
    j2=np.lexsort((rng.random(len(c)),gene))
    cc=c[j2].copy()

    for label,newc in [('syn',cs),('shuf',cc)]:
        ff=frames(newc,lens)
        for k,(s,l) in ff.items():
            entry['counts'][label+':'+k]=counts(s,l)

    # synonymous layer: third bases at four-fold families
    four=np.zeros(64,dtype=bool)
    for i,co in enumerate(codons):
        fam=[TR[codon_ids(np.array([[NB.index(co[0]),NB.index(co[1]),z]]))[0]] for z in range(4)]
        four[i]=(len(set(fam))==1 and fam[0]<20)
    w=np.where(four[c],c%4,4).astype(np.int16)
    ws=np.where(four[cs],cs%4,4).astype(np.int16)
    entry['w']=counts(w,lens,K=4)
    entry['ws']=counts(ws,lens,K=4)

    # Four-fold third bases: cross coupling to downstream/upstream amino acids.
    # Compare same-position association separately below.
    cross={}
    for d in [1,2,3,4,5]:
      fwd=np.zeros((4,20));back=np.zeros((4,20))
      # fwd: third base at i -> amino acid at i+d
      # back: third base at i -> amino acid at i-d
      m1=(gene[:-d]==gene[d:])&(w[:-d]<4)&(aa[d:]<20)
      fwd=np.bincount(w[:-d][m1].astype(int)*20+aa[d:][m1],minlength=80).reshape(4,20)
      m2=(gene[d:]==gene[:-d])&(w[d:]<4)&(aa[:-d]<20)
      back=np.bincount(w[d:][m2].astype(int)*20+aa[:-d][m2],minlength=80).reshape(4,20)
      cross[d]=(fwd,back)
    entry['cross']=cross
    data[name]=entry
    print(name,len(lens),len(c),flush=True)

  with open(OUT+'counts.pkl','wb') as f:pickle.dump(data,f)

if __name__=='__main__':
  main()
