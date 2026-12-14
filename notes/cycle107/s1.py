import numpy as np, pickle
from scipy.stats import chi2
exec(open('load.py').read())
print('all events',len(MAG),'min mag',MAG.min(),'GK mainshocks',MAIN.sum())
sel=(NET=='us')&(MAG>=4.5)&(MAG<5.5)
y_all=np.array([m.startswith('mw') for m in MT],float)
ut_all=np.array([(t.hour+t.minute/60) for t in TT]); lt_all=(ut_all+LON/15)%24
yr_all=np.array([t.year for t in TT])
np.savez('arrays.npz',TS=TS,LAT=LAT,LON=LON,MAG=MAG,Y=y_all,NET=NET,MAIN=MAIN,UT=ut_all,LT=lt_all,YR=yr_all)
print('analysis set',sel.sum(),'declustered',(sel&MAIN).sum())
