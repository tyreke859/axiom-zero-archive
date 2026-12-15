exec(open('/workspace/axiom-zero/notes/cycle111/placebo_null.py').read().split("cell=((LAT")[0].replace("obs=gain(lon30); obs1=gain(lonland)","obs=gain(lon30)"))
# smooth, magnitude-matched placebo: the real (lon30 - lon) offset field, displaced on the map
off=((lon30-LON+180)%360)-180
ci=((LAT+90)//10).astype(int); cj=((LON+180)//10).astype(int)%36
F=np.full((18,36),np.nan)
for a in range(18):
    for b in range(36):
        m=S&(ci==a)&(cj==b)
        if m.sum(): F[a,b]=np.angle(np.exp(1j*np.radians(off[m])).mean(),deg=True)
G=[]
for sh in range(1,36):
    for flip in (False,True):
        Fr=np.roll(F[::-1] if flip else F,sh,axis=1)
        o=Fr[ci,cj]; o=np.where(np.isnan(o),0,o)
        G.append(gain((LON+o+180)%360-180))
G=np.array(G)
print('map-displaced placebo draws',len(G),'mean',round(G.mean(),2),'sd',round(G.std(),2),'max',round(G.max(),2),'95%',round(np.quantile(G,0.95),2))
F0=F[ci,cj]; F0=np.where(np.isnan(F0),0,F0); g0=gain((LON+F0+180)%360-180)
print('cell-averaged real field (unshifted) gain',round(g0,2),' event-level lon30 gain',round(obs,2),' p vs displaced',(1+np.sum(G>=obs))/(1+len(G)))
