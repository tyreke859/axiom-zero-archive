# LS-A liquid packing: shell height vs seasonal density (prereg.md)
import numpy as np, pandas as pd
exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
Gu=G[G.basin.isin(['WP','NA','EP','SI','SP'])&(G['def']=='usa')&(G.season>=1981)&(G.season<=2025)]
cnt=Gu.groupby(['basin','season']).size()
med=cnt.groupby(level=0).median(); print('basin median counts',med.to_dict())
busy={k for k,v in cnt.items() if v>med[k[0]]}
def grp(sel):
    out=[]
    for (b,s),g in Gu.groupby(['basin','season']):
        if len(g)<2 or (((b,s) in busy)!=sel): continue
        n=len(g); a,c=np.triu_indices(n,1); lat=g.lat.values; lon=g.lon.values
        out.append(dict(t=g.t.values,a=a,c=c,dist=hav(lat[a],lon[a],lat[c],lon[c])))
    return out
st=multi([cell(0,750),cell(750,1500),cell(1500,3000),cell(3000,1e9)])
for lab,sel in (('BUSY',True),('QUIET',False)):
    GR=grp(sel); print(lab,'season-groups',len(GR))
    obs,sims=knox(GR,st,B=3000,seed=9002); report(lab,obs,sims)
