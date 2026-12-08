exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
F=multi([cell(0,750),cell(750,1500),cell(1500,3000),cell(3000,1e5),cell(0,750,0,1),cell(0,750,3,7)])
print('cells: <750/<3d, 750-1500/<3d, 1500-3000/<3d, >3000/<3d, <750/<1d, <750/3-7d')
for defn in ('usa','tok'):
    obs,s=knox(groups(defn,['WP']),F); report('WP '+defn,obs,s)
obs,s=knox(groups('usa',['SI','SP']),F); report('SH usa',obs,s)
obs,s=knox(groups('usa',['NI']),F); report('NI usa',obs,s)
obs,s=knox(groups('usa',['NA','EP']),F); report('NA+EP usa (IBTrACS, 1981-2025; overlaps E126)',obs,s)
