# Cycle 27 (T13) part 2: monkeys with empirical word-length distribution, and with a letter-bigram Markov chain
import sys, numpy as np
from collections import Counter
sys.argv=[sys.argv[0]]; exec(open('zipf.py').read().split("for fn in sys.argv")[0])
A='abcdefghijklmnopqrstuvwxyz'
def lenmonkey(w, rng, markov=False):
    Ls = np.array([len(x) for x in w]); L = rng.choice(Ls, size=len(w))
    if not markov:
        ch = Counter(''.join(w)); p = np.array([ch[a] for a in A], float); p/=p.sum()
        s=''.join(np.array(list(A))[rng.choice(26,size=L.sum(),p=p)]); out=[];pos=0
        for l in L: out.append(s[pos:pos+l]); pos+=l
        return out
    # first-letter dist + within-word bigram transitions (word-internal only)
    first=np.zeros(26); T=np.ones((26,26))*1e-9
    for x in w:
        first[A.index(x[0])]+=1
        for a,b in zip(x,x[1:]): T[A.index(a),A.index(b)]+=1
    first/=first.sum(); T/=T.sum(1,keepdims=True); cT=np.cumsum(T,1)
    out=[]
    fl=rng.choice(26,size=len(L),p=first); u=rng.random(L.sum())
    k=0
    for i,l in enumerate(L):
        c=fl[i]; s=[A[c]]
        for _ in range(l-1):
            c=min(int(np.searchsorted(cT[c],u[k])),25); k+=1; s.append(A[c])
        out.append(''.join(s))
    return out
def at_ranks(f, rs=(1,10,100,1000,3000)):
    return [round(f[r-1]/f.sum()*1e4,2) if r<=len(f) else None for r in rs]
for fn in ['pg2701.txt','pg1342.txt','pg84.txt']:
    w=load(fn); c,f=stats(w,fn); print("   f per 1e4 at ranks 1,10,100,1000,3000:",at_ranks(f))
    for mk in (False,True):
        m=lenmonkey(w,rng,mk); cm,fm=stats(m,f"  lenmonkey markov={mk}"); print("   f per 1e4 at ranks:",at_ranks(fm))
        shared=len(set(cm)&set(c)); print(f"   fraction of monkey tokens that are real words of this text: {sum(v for k,v in cm.items() if k in c)/len(m):.3f}")
