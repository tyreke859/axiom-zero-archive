# Cycle 29 diagnostic: seed robustness of S2b-content and two-comp; and P(word stays hapax | birth quartile), real vs S2b (content tokens, nltk list).
import sys, numpy as np
from collections import Counter
sys.argv=[sys.argv[0],'0']; exec(open('split.py').read().split("lists = ")[0])
SW=set(open('stopwords/english').read().split())
for fn in ['../cycle27/pg2701.txt','../cycle27/pg1342.txt','../cycle27/pg84.txt']:
    w=load(fn); cont=[x for x in w if x not in SW]; n=len(cont)
    seen={}; new=np.zeros(n,bool)
    for i,x in enumerate(cont):
        if x not in seen: new[i]=True; seen[x]=i
    def birthq(seq):
        b={}; 
        for i,x in enumerate(seq):
            if x not in b: b[x]=i
        c=Counter(seq); q=np.zeros(4); h=np.zeros(4)
        for x,i in b.items():
            k=min(3,4*i//n); q[k]+=1; h[k]+= c[x]==1
        return h/q
    print("==",fn, "real P(hapax|birth quartile):", np.round(birthq(cont),3))
    sl=[];hp=[]
    for s in [1,2,3]:
        sc=simon_fill(n,new,np.random.default_rng(s)).tolist()
        if s==1: print("   S2b P(hapax|birth quartile):", np.round(birthq(sc),3))
        o=stats(sc,f"   S2b content seed {s}")
