
import numpy as np
d=np.load('series.npy',allow_pickle=True).item()
t,M,_=d['gufm1']
from scipy.ndimage import gaussian_filter1d
for sd in (0,25,50,100,150):
    Ms=M if sd==0 else gaussian_filter1d(M,sd,mode='nearest')
    i0=np.searchsorted(t,1840); i1=np.searchsorted(t,1890)
    ch=[100*(Ms[i+100]/Ms[i]-1) for i in range(i0,i1+1)]
    print(f"gaussian sd {sd:3d} yr: 100-yr change starting 1840-1890: min {min(ch):.2f} max {max(ch):.2f}")
