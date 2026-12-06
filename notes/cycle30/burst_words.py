# Cycle 30: which real words are bursty (gap CV), stopwords vs content (NLTK list), count 10–100
import numpy as np, re
from collections import defaultdict
exec(open('lexicon.py').read().split("L='lex/'")[0])
SW=set(open('../cycle29/stopwords/english').read().split())
for fn in ['../cycle27/pg2701.txt','../cycle27/pg1342.txt']:
    w=load(fn); pos=defaultdict(list)
    for i,x in enumerate(w): pos[x].append(i)
    rows=[(x,len(p),np.diff(p).std()/np.diff(p).mean()) for x,p in pos.items() if 10<=len(p)<=100]
    sw=[r[2] for r in rows if r[0] in SW]; ct=[r[2] for r in rows if r[0] not in SW]
    print(fn, f"stopwords n={len(sw)} median CV={np.median(sw):.2f}; content n={len(ct)} median CV={np.median(ct):.2f} frac>1.5={np.mean(np.array(ct)>1.5):.2f}")
    rows.sort(key=lambda r:-r[2]); print("  burstiest:", [(x,n,round(c,1)) for x,n,c in rows[:12]])
    print("  least bursty:", [(x,n,round(c,2)) for x,n,c in rows[-8:]])

