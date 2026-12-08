exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
ALL=['WP','EP','NA','SI','SP','NI']
GR=groups('usa',ALL)
lo=lambda g,dt: g['mlat']<13; hi=lambda g,dt: g['mlat']>=17; mid=lambda g,dt:(g['mlat']>=13)&(g['mlat']<17)
F=multi([cell(0,750,extra=lo),cell(0,750,extra=mid),cell(0,750,extra=hi),cell(750,1500,extra=lo),cell(750,1500,extra=mid),cell(750,1500,extra=hi)])
print('LS1 global usa: <750 lat<13, 13-17, >=17 ; 750-1500 lat<13, 13-17, >=17')
obs,s=knox(GR,F,B=3000); report('LS1',obs,s)
# LS3 direction: later genesis east (dl_later>0) vs west
east=lambda g,dt: (g['dl']*np.sign(dt))>0; west=lambda g,dt:(g['dl']*np.sign(dt))<0
F=multi([cell(0,750,extra=west),cell(0,750,extra=east),cell(750,1500,extra=west),cell(750,1500,extra=east),cell(1500,3000,extra=west),cell(1500,3000,extra=east),cell(0,1500,extra=west),cell(0,1500,extra=east)])
print('LS3 global usa, later genesis W vs E of earlier: <750 W,E; 750-1500 W,E; 1500-3000 W,E; <1500 W,E')
obs,s=knox(GR,F,B=3000,seed=8893); report('LS3',obs,s)
