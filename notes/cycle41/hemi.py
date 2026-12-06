
import numpy as np, sys
sys.path.insert(0,'../cycle40')
from scipy import stats
exec(open('../cycle40/we_area.py').read().split('c1=24')[0].replace("np.genfromtxt('sunspot_area.txt'","np.genfromtxt('../cycle40/sunspot_area.txt'"))
def load(f):
    a=np.genfromtxt(f,skip_header=1); return a[:,0]+(a[:,1]-0.5)/12, a[:,2]
tN,xN=load('sunspot_area_north.txt'); tSo,xSo=load('sunspot_area_south.txt'); tM,xM=load('sunspot_area_msfc.txt')
print('span',tN[0],tN[-1], 'N+S vs MSFC total max abs diff', np.nanmax(np.abs(xN+xSo-xM)))
# compare MSFC total with cycle40 file over overlap
n=len(xM); print('MSFC vs cycle40 area max diff over overlap', np.nanmax(np.abs(xM-xA[:n])), 'tA match', tA[n-1]==tM[-1])
for lab,f in [('13mo',sm13),('g12',lambda x:gauss(x,12))]:
    yN,yS_,yT,ySN=f(xN),f(xSo),f(xM),f(xS)
    CN=cyc(tN,yN,12,23); CSo=cyc(tSo,yS_,12,23); CT=cyc(tM,yT,12,23); CS=cyc(tS,ySN,12,23)
    print('---',lab,'cycles 12-23')
    pr('N',CN); pr('S',CSo); pr('N+S',CT); pr('SN',CS)
    print(' cyc  peakN  peakS  peakTot peakSN   AN    AS')
    for a,b,c,d in zip(CN,CSo,CT,CS):
        print(f"  {a[0]:2d} {a[3]:7.2f} {b[3]:7.2f} {c[3]:7.2f} {d[3]:7.2f} {a[1]:6.0f} {b[1]:6.0f}")

