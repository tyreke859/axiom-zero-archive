import numpy as np, sys
src=open('/workspace/axiom-zero/notes/cycle88/ls3.py').read()
mode=sys.argv[1]  # 'cont' or 'grid'
src=src.replace("rng=np.random.default_rng(881)","rng=np.random.default_rng(9301)")
src=src.replace("range(1500)","range(1000)")
if mode=='grid':
    src=src.replace("tm[y]=rng.choice(pool,n)+rng.uniform(-3,3,n)+sh","tm[y]=rng.choice(pool,n)+np.round(rng.uniform(-3,3,n)*4)/4+np.round(sh*4)/4")
    assert 'np.round(rng.uniform' in src
exec(src)
