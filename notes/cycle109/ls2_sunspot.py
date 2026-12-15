import numpy as np, sys
sys.path.insert(0,'.')
import os
os.chdir('/workspace/axiom-zero/notes/cycle98')
src=open('dpd.py').read()
src=src.split("analyse('NOAA matched'")[0]
src=src.replace("shells=[(0,3),(3,6),(6,10),(10,20),(20,40)]","shells=[(k,k+1) for k in range(12)]+[(12,20),(20,40)]")
src=src.replace("obs=np.zeros(5); exp=np.zeros(5)","obs=np.zeros(len(shells)); exp=np.zeros(len(shells))")
exec(src)
os.chdir('/workspace/axiom-zero/notes/cycle109')
from onset import report
res={}
for lab,R,G in [('NOAA',NR,NG),('DPD',D1,G1)]:
    o,e=analyse(lab+' matched 1deg',R,G,NS=200)
    np.save(f'ls2_{lab}.npy',np.vstack([o,e]))
    r=np.arange(0.5,12,1.0)
    report(lab+' onset fit 0-12',r,o[:12],e[:12],4.0)
