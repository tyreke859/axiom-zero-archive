exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
east=lambda g,dt: (g['dl']*np.sign(dt))>0; west=lambda g,dt:(g['dl']*np.sign(dt))<0
F=multi([cell(0,1500,extra=west),cell(0,1500,extra=east),cell(3000,1e5,extra=west),cell(3000,1e5,extra=east),cell(0,1500,7,14,extra=west),cell(0,1500,7,14,extra=east)])
print('cells: <1500/<3d W,E ; >3000/<3d W,E (control) ; <1500/7-14d W,E (control)')
for lab,b in (('WP',['WP']),('NA+EP',['NA','EP']),('SH',['SI','SP'])):
    obs,s=knox(groups('usa',b),F,B=2000,seed=8894); report('LS3b '+lab,obs,s)
