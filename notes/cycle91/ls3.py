# LS-3 (prereg.md): declustered M>=7 pairs >=1000 km, |dt|<3 d; reuses cycle90/lsb.py definitions
import numpy as np
src=open('/workspace/axiom-zero/notes/cycle90/lsb.py').read().split('K=np.where(keep)[0]')[0]
exec(src)
K=np.where(keep)[0]
run(K,1000,1e9,3,seed=9103,lab='LS-3 declustered')
run(K,1000,1e9,1,seed=9104,lab='declustered (aux)')
run(K,1000,1e9,10,seed=9105,lab='declustered (aux)')
