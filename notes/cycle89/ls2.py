exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
F=multi([cell(0,750),cell(0,750,0,1),cell(750,1500),cell(1500,3000)])
print('LS2 cells <750/<3d, <750/<1d, 750-1500/<3d, 1500-3000/<3d ; basins WP+NA+EP')
for d in ('usa','td','any'):
    obs,s=knox(groups(d,['WP','NA','EP']),F,B=3000); report('LS2 '+d,obs,s)
