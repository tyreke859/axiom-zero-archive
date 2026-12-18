"""Post hoc (not preregistered): restrict Dupoue adult species set to genera present in BAS snakes, and compare BAS within-genus slope on the same 7 genera.
Also: genus-mean (between-genus) slope in each dataset."""
import numpy as np, collections
exec(open('outlier.py').read().split("sn=[s")[0])
import fu_dupoue as F, fu_dupoue2 as F2
bas_snake_genera=set(s[1] for s in S if s[2]=='S')
syn={'Acrantophis':'Boa','Broghammerus':'Python','Gongylophis':'Eryx'}
A=F2.species_adult(F.D)
for s in A: s['g']=syn.get(s['g'],s['g'])
R=[s for s in A if s['g'] in bas_snake_genera or s['g'] in ('Pantherophis',)]
print('Dupoue adult species in BAS snake genera:',len(R),'of',len(A))
F.report('POSTHOC Dupoue restricted to BAS snake genera',R)
x=np.array([s['lm'] for s in R]); y=np.array([s['lv'] for s in R]); g=np.array([s['g'] for s in R])
for u in sorted(set(g)):
    k=g==u
    if k.sum()>=2 and np.ptp(x[k])>=0.3:
        print(f"   {u:14s} n={k.sum()} slope={F.ols(x[k],y[k])[1]:.3f} :: "+'; '.join(f"{R[j]['sp']} {10**R[j]['lm']:.0f}g" for j in np.where(k)[0]))
# between-genus slope: genus means
def between(x,y,g):
    g=np.array(g); ug=sorted(set(g))
    mx=np.array([x[g==u].mean() for u in ug]); my=np.array([y[g==u].mean() for u in ug])
    return np.polyfit(mx,my,1)[0], len(ug)
sn=[s for s in S if s[2]=='S']
print('BAS snakes between-genus slope (genus means): %.3f over %d genera'%between(np.array([s[3] for s in sn]),np.array([s[4] for s in sn]),[s[1] for s in sn]))
print('Dupoue adult between-genus slope: %.3f over %d genera'%between(np.array([s['lm'] for s in A]),np.array([s['lv'] for s in A]),[s['g'] for s in A]))
# Dupoue: species not in BAS
N=[s for s in A if not (s['g'] in bas_snake_genera)]
F.report('POSTHOC Dupoue species in genera absent from BAS snakes',N)
