import numpy as np, sys
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle84')
from load import ALL
y,x=ALL['LOD'](); n=len(x); print('LOD annual',y[0],y[-1],n)
H=np.arange(1,17); P=[];E=[];N=[]
for h in H:
    ep=[];ee=[]
    for t in range(5,n-h):  # origin t uses data up to t
        ep.append(x[t+h]-x[t])
        sl=np.polyfit(np.arange(5),x[t-4:t+1],1)[0]; ee.append(x[t+h]-(x[t]+sl*h))
    P.append(np.sqrt(np.mean(np.square(ep)))); E.append(np.sqrt(np.mean(np.square(ee)))); N.append(len(ep))
P=np.array(P);E=np.array(E)
a=np.polyfit(np.log(H),np.log(P),1)[0]
print('persistence RMS (ms):',np.round(P,3).tolist()); print('trend-extrap RMS (ms):',np.round(E,3).tolist()); print('n origins',N)
print('exponent a (h=1..16):',round(a,3),' h=1..8:',round(np.polyfit(np.log(H[:8]),np.log(P[:8]),1)[0],3))
print('extrap beats persistence at h>=3:',[int(h) for h,p,e in zip(H,P,E) if h>=3 and e<p])
