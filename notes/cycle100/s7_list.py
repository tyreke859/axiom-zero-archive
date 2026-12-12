import sys, numpy as np, datetime
sys.argv=['x']; exec(open('s2_comcat.py').read().split("if __name__")[0])
for pat in ['glob_*.csv','old_*.csv']:
    E=load(pat); P=pairs(E,64)
    for dt,d,i,j in P:
        x,y=E[int(i)],E[int(j)]
        if x[4]==y[4] and d<100 and dt<8 and max(x[3],y[3])>=6.5:
            print(f'{datetime.datetime.utcfromtimestamp(x[0]):%Y-%m-%d %H:%M:%S} dt {dt:4.1f}s d {d:5.1f}km M{x[3]}->M{y[3]} {x[4]} {x[5]} {y[5]}')
