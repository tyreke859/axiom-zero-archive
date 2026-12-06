import numpy as np
z=np.load('eop.npz'); ut,lod=z['ut'],z['lod']
n=len(ut); a=n-366
print('dUT1 last 365 d (s):', round(ut[-1]-ut[a],4), ' -sum(LOD)/1000:', round(-lod[a:-1].sum()/1e3,4))
