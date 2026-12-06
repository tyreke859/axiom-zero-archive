# seed check for E065 slopes (Moby-Dick)
import sys, numpy as np
sys.argv=[sys.argv[0]]; exec(open('zipf2.py').read().split("for fn in ['pg2701")[0])
import io, contextlib
w=load('pg2701.txt'); ch=Counter(''.join(w)); lp=np.array([ch[a] for a in A],float); lp/=lp.sum(); ps=len(w)/sum(ch.values())
for s in range(5):
    g=np.random.default_rng(100+s)
    for lab,m in (("A",monkey(len(w),lp,ps,g)),("C",lenmonkey(w,g,False)),("D",lenmonkey(w,g,True))):
        f=np.array(sorted(Counter(m).values(),reverse=True),float); r=np.arange(1,len(f)+1)
        print(s,lab,round(np.polyfit(np.log(r[9:1000]),np.log(f[9:1000]),1)[0],3),len(f))
