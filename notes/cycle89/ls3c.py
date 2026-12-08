exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
# add poleward sign: need signed lat; rebuild groups with dlat_abs (|lat_c|-|lat_a|)
def groups2(defn,basins,y0=1981,y1=2025):
    S=G[(G['def']==defn)&G.basin.isin(basins)&(G.season>=y0)&(G.season<=y1)]
    out=[]
    for (b,s),g in S.groupby(['basin','season']):
        if len(g)<2: continue
        a,c=np.triu_indices(len(g),1); lat=g.lat.values; lon=g.lon.values
        out.append(dict(t=g.t.values,a=a,c=c,dist=hav(lat[a],lon[a],lat[c],lon[c]),mlat=0,dl=((lon[c]-lon[a]+180)%360)-180,dp=np.abs(lat[c])-np.abs(lat[a])))
    return out
E=lambda g,dt:(g['dl']*np.sign(dt))>0; W=lambda g,dt:(g['dl']*np.sign(dt))<0
P=lambda g,dt:(g['dp']*np.sign(dt))>0; Q=lambda g,dt:(g['dp']*np.sign(dt))<0
F=multi([cell(0,1500,extra=W),cell(0,1500,extra=E),cell(0,1500,extra=P),cell(0,1500,extra=Q)])
print('cells <1500/<3d: later W, E, poleward, equatorward of earlier')
for lab,b in (('SI',['SI']),('SP',['SP']),('WP',['WP']),('NA',['NA']),('EP',['EP'])):
    obs,s=knox(groups2('usa',b),F,B=2000,seed=8895); report('LS3c '+lab,obs,s)
