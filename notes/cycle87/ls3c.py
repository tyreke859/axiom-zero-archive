import sys; sys.path.insert(0,'/workspace/axiom-zero/notes/cycle86'); sys.path.insert(0,'.')
import numpy as np
exec(open('ls3b.py').read().split("for i0 in")[0])
dt=0.05; L=20000
for tm in (43999,261258,1109107):
    tu=np.arange(tm-L/2,tm+L/2,dt)
    print(f't~{tm}: M100 fixed t-grid (dt {dt}) s*_t {sstar_grid(model(tu,P100),1/dt,np.arange(2,241,2)):.3f}',flush=True)
