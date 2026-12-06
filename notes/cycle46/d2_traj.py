
import numpy as np, glob
rows=[]
for f in sorted(glob.glob('../cycle45/eam/ESMGFZ_AAM*.asc')):
    for ln in open(f):
        p=ln.split()
        if len(p)>=11 and p[0].isdigit() and len(p[0])==4:
            try: rows.append([int(p[0]),int(p[1]),int(p[2]),float(p[10])])
            except: pass
a=np.array(rows); yr=a[:,0].astype(int); mo=a[:,1].astype(int); dy=a[:,2].astype(int); z=a[:,3]*86400e3
def clim(m,dmax=31):
    vals=[z[(yr==y)&(mo==m)&(dy<=dmax)].mean() for y in range(1991,2021)]
    return np.mean(vals)
print('last record', yr[-1],mo[-1],dy[-1])
for (y,m) in [(2026,7),(2026,8),(2026,9),(2026,10)]:
    print(y,m,'anom', round(z[(yr==y)&(mo==m)].mean()-clim(m),3))
print('2026 Nov1-19 anom', round(z[(yr==2026)&(mo==11)&(dy<=19)].mean()-clim(11,19),3))
for (y,m) in [(1997,7),(1997,8),(1997,9),(1997,10),(1997,11),(1997,12),(1998,1),(1998,2)]:
    print(y,m,'anom', round(z[(yr==y)&(mo==m)].mean()-clim(m),3))
print('1997 Nov1-19 anom', round(z[(yr==1997)&(mo==11)&(dy<=19)].mean()-clim(11,19),3))
for (y,m) in [(2015,9),(2015,10),(2015,11),(2015,12),(2016,1),(2016,2)]:
    print(y,m,'anom', round(z[(yr==y)&(mo==m)].mean()-clim(m),3))
# day-to-day sd of 19-day Nov means across 1991-2020 (to judge noise)
v=[z[(yr==y)&(mo==11)&(dy<=19)].mean()-clim(11,19) for y in range(1979,2026)]
print('sd of Nov1-19 anomalies 1979-2025', round(np.std(v),3))

