
import numpy as np, glob
rows=[]
for f in sorted(glob.glob('eam/ESMGFZ_AAM*.asc')):
    for ln in open(f):
        p=ln.split()
        if len(p)>=11 and p[0].isdigit() and len(p[0])==4:
            try: rows.append([int(p[0]),int(p[1]),float(p[7]),float(p[10])])
            except: pass
a=np.array(rows)
ym=(a[:,0]*12+a[:,1]-1).astype(int)
u=np.unique(ym)
mass=np.array([a[ym==k,2].mean() for k in u])*86400e3
mot=np.array([a[ym==k,3].mean() for k in u])*86400e3
np.savez('aam_monthly.npz',ym=u,mass=mass,mot=mot)
print(len(u), u[0]//12, u[0]%12+1, u[-1]//12, u[-1]%12+1)
# ONI
oni={}
seas=['DJF','JFM','FMA','MAM','AMJ','MJJ','JJA','JAS','ASO','SON','OND','NDJ']
for ln in open('../cycle44/oni.txt'):
    p=ln.split()
    if len(p)==4 and p[0] in seas:
        oni[int(p[1])*12+seas.index(p[0])]=float(p[3])  # centre month index
print('oni n',len(oni), max(oni)//12, max(oni)%12+1)
