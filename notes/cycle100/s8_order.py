# post hoc control: share of pairs where the smaller event comes first, by Mbig class and dt bin (same-network, <100 km)
import sys, numpy as np
sys.argv=['x']; exec(open('s2_comcat.py').read().split("if __name__")[0])
for pat in ['glob_*.csv','old_*.csv']:
    E=load(pat); P=pairs(E,64); print('==',pat)
    for cl,(lo,hi) in [('<5.5',(0,5.5)),('5.5-6.49',(5.5,6.5)),('>=6.5',(6.5,10))]:
        row=[]
        for a,b in [(0,8),(8,16),(16,32),(32,64)]:
            n=s=0
            for dt,d,i,j in P:
                x,y=E[int(i)],E[int(j)]
                if x[4]!=y[4] or d>=100 or not a<=dt<b or x[3]==y[3]: continue
                if not lo<=max(x[3],y[3])<hi: continue
                n+=1; s+=x[3]<y[3]
            row.append(f'{a}-{b}s smaller-first {s}/{n}')
        print(cl,' | '.join(row))
