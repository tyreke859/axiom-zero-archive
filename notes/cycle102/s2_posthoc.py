import json, numpy as np, datetime as dt
D=json.load(open('/workspace/axiom-zero/notes/cycle102/fireball_velcomp.json'))
F=D['fields']; rows=[dict(zip(F,r)) for r in D['data']]
C=[r for r in rows if r['vx'] is not None]
d=[]
for r in C:
    vn=np.sqrt(sum(float(r[k])**2 for k in ('vx','vy','vz'))); d.append((vn-float(r['vel']), r['date'], r['vel'], round(vn,2)))
diffs=np.array([x[0] for x in d])
print('n',len(d),'|diff|>0.15',(abs(diffs)>0.15).sum(),'>0.5',(abs(diffs)>0.5).sum(),'>2',(abs(diffs)>2).sum())
print('quantiles abs diff',np.round(np.quantile(abs(diffs),[.5,.9,.95,.99]),3))
big=sorted([x for x in d if abs(x[0])>0.5], key=lambda z:z[1])
for x in big: print('  ',x[1],'vel',x[2],'|v|',x[3],'diff',round(x[0],2))
