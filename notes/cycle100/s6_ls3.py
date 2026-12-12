import sys, numpy as np
sys.argv=['x']; exec(open('s2_comcat.py').read().split("if __name__")[0])
for lab,pat in [('2000-2025','glob_*.csv'),('1975-1999','old_*.csv')]:
    E=load(pat); P=pairs(E,64); print('==',lab)
    for cl,(lo,hi) in [('<5.5',(0,5.5)),('5.5-6.49',(5.5,6.5)),('>=6.5',(6.5,10))]:
        a=b=0
        for dt,d,i,j in P:
            x,y=E[int(i)],E[int(j)]
            if x[4]!=y[4] or d>=100: continue
            mb=max(x[3],y[3])
            if not lo<=mb<hi: continue
            if dt<8: a+=1
            elif 16<=dt<32: b+=1
        print(f'Mbig {cl}: N0-8 {a}  N16-32 {b}  Q {a/(b/2) if b else float("nan"):.2f}')
