
import numpy as np, re, sys
from scipy import linalg, stats
D="/workspace/axiom-zero/notes/cycle81/"
# GISTEMP monthly
rows=[l.split(',') for l in open(D+"gis.txt").read().splitlines()[2:]]
T={}
for r in rows:
    y=int(r[0])
    for m in range(12):
        v=r[1+m]
        if '*' not in v: T[(y,m)]=float(v)
# Nino34
N={}
for l in open(D+"nino.txt").read().splitlines()[1:]:
    p=l.split()
    if len(p)==13 and p[0].isdigit():
        y=int(p[0])
        for m in range(12):
            v=float(p[1+m])
            if v>-90: N[(y,m)]=v
A={}
for l in open(D+"aod.txt").read().splitlines():
    p=l.split()
    if len(p)==4 and re.match(r'^\d{4}\.\d+$',p[0]):
        t=float(p[0]); y=int(t); m=int(round((t-y)*12-0.5)); A[(y,m)]=float(p[1])
def get(d,y,m,lag,fill=None):
    mm=y*12+m-lag; k=(mm//12,mm%12)
    return d.get(k,fill)
def build(start=1970,end=(2026,9),elag=3,alag=7,detrend_nino=False):
    ys=[];ts=[];en=[];ao=[]
    y,m=start,0
    while (y,m)<=end:
        if (y,m) in T:
            e=get(N,y,m,elag); a=get(A,y,m,alag,0.0035)
            if e is not None:
                ys.append(T[(y,m)]); ts.append(y+(m+0.5)/12); en.append(e); ao.append(a)
        m+=1
        if m==12: y+=1; m=0
    ts=np.array(ts); en=np.array(en)
    if detrend_nino:
        b=np.polyfit(ts,en,1); en=en-np.polyval(b,ts)
    return np.array(ys),ts,en,np.array(ao)
