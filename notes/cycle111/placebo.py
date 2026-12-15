exec(open('/workspace/axiom-zero/notes/cycle111/ls.py').read().split("print('== LS1')")[0])
print('== placebo for secondary-proxy gain (post hoc)')
rng=np.random.default_rng(111)
for c in [45,90,135,180]:
    cmp(S,(LON+c+180)%360-180,f'event lon + {c}')
cell=((LAT+90)//10).astype(int)*36+((LON+180)//10).astype(int)%36
for k in range(5):
    off=rng.uniform(-180,180,cell.max()+1)
    cmp(S,(LON+off[cell]+180)%360-180,f'per-cell random offset draw {k}')
print('lon30 minus event lon: median abs',round(np.nanmedian(dlon(lon30[S],LON[S])),1))
