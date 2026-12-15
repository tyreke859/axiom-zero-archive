import numpy as np, sys
exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle109')
from onset import report
ALL=['WP','EP','NA','SI','SP','NI']
edges=np.arange(0,1501,100)
for defn in ['usa','any']:
    GR=groups(defn,ALL)
    F=multi([cell(edges[k],edges[k+1]) for k in range(len(edges)-1)])
    obs,s=knox(GR,F,B=500,seed=1093)
    e=s.mean(0); print(defn,'obs',obs.tolist()); print(defn,'exp',np.round(e,1).tolist())
    print(defn,'ratio',np.round(obs/e,2).tolist())
    np.save(f'ls3_{defn}.npy',np.vstack([obs,e]))
    r=(edges[:-1]+50)/100.0
    report(defn+' TC onset fit 0-1500 km (r in 100 km)',r,obs,e,5.0)
