import sys; sys.path.insert(0,'/workspace/axiom-zero/notes/cycle84')
import numpy as np
from load import gistemp
N='/workspace/axiom-zero/notes/'
def haarF(x,S):
    c=np.concatenate([[0],np.cumsum(x)]); out=[]
    for s in S:
        h=s//2; i=np.arange(0,len(x)-s+1); out.append(np.sqrt(np.mean(((c[i+s]-c[i+h])-(c[i+h]-c[i]))**2))/h)
    return np.array(out)
def coarse(n):
    s=sorted(set(int(round(v))//2*2 for v in np.geomspace(2,n//2,14))); return np.array([v for v in s if v>=2])
y,a=gistemp(); n=len(a)
Sc=coarse(n); Fc=haarF(a,Sc); print('annual',y[0],y[-1],'n',n,'coarse grid',Sc.tolist(),'tau_c',Sc[np.argmin(Fc)])
Sf=np.arange(2,n//2+1,2); Ff=haarF(a,Sf); print('annual fine tau_c',Sf[np.argmin(Ff)],' F near min:',dict(zip(Sf[:12].tolist(),np.round(Ff[:12],4).tolist())))
m=[]
for l in open(N+'cycle81/gis.txt').read().splitlines()[2:]:
    p=l.split(',')
    if p[0].isdigit():
        for v in p[1:13]:
            if '*' not in v: m.append(float(v))
m=np.array(m); print('monthly n',len(m))
Sm=np.arange(2,len(m)//2+1,2); Fm=haarF(m,Sm); i=np.argmin(Fm); print('monthly fine tau_c',Sm[i],'months =',Sm[i]/12,'yr')
# local minima in monthly curve between 1 and 30 yr
loc=[Sm[j]/12 for j in range(1,len(Sm)-1) if Fm[j]<Fm[j-1] and Fm[j]<=Fm[j+1] and 12<=Sm[j]<=360]
print('monthly local minima 1-30 yr:',np.round(loc,2).tolist()[:15])
Smc=coarse(len(m)); Fmc=haarF(m,Smc); print('monthly coarse grid (months)',Smc.tolist(),'tau_c',Smc[np.argmin(Fmc)]/12,'yr')
# annual means of monthly series at fine grid in years (consistency): same as annual
for yy in (4,6,8,10,12,16,20): print(f'  F annual s={yy}y {Ff[Sf==yy][0]:.4f}  monthly s={yy*12}m {Fm[Sm==yy*12][0]:.4f}')
