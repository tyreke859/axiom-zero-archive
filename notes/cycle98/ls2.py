
import numpy as np, sys
sys.argv=['x','ts']
exec(open('/workspace/axiom-zero/notes/cycle88/ls4.py').read().split("def run(")[0])
exec(open('/workspace/axiom-zero/notes/cycle88/knox.py').read().split("for mode in")[0].split("rng=np.random")[1].join(["rng=np.random",""]) if False else "")
src=open('/workspace/axiom-zero/notes/cycle88/knox.py').read()
exec(src[src.index('def knox'):src.index('for mode in')])
rng=np.random.default_rng(9802)
MODE='ts'
AT=parse(N+'cycle77/hurdat2.txt')
print('AT geneses',len(AT))
knox('AT 1900-1965 ts',AT,1900,1965,750,3)
knox('AT 1900-1943 ts',AT,1900,1943,750,3)
knox('AT 1944-1965 ts (recon era)',AT,1944,1965,750,3)
knox('AT 1966-2025 ts',AT,1966,2025,750,3)
knox('AT 1900-1965 ts 1500',AT,1900,1965,1500,3)
