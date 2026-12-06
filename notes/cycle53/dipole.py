
import numpy as np, re
L=[l.split() for l in open('igrf14coeffs.txt') if not l.startswith('#')]
hdr2=L[1]; years=[float(y) for y in hdr2[3:-1]]
rows={ (r[0],int(r[1]),int(r[2])): np.array([float(x) for x in r[3:]]) for r in L[2:]}
sv=lambda k: rows[k][-1]
g10=rows[('g',1,0)][:-1]; g11=rows[('g',1,1)][:-1]; h11=rows[('h',1,1)][:-1]
a=6371.2e3; mu0=4e-7*np.pi
B0=np.sqrt(g10**2+g11**2+h11**2)*1e-9
M=4*np.pi*a**3/mu0*B0
print('years',years[0],years[-1],len(years))
for y,gg,m in zip(years,g10,M):
    if y%25==0 or y>=2015: print(int(y),gg,round(m/1e22,4))
print('SV 2025-30 g10',sv(('g',1,0)),'g11',sv(('g',1,1)),'h11',sv(('h',1,1)))
Y=np.array(years)
def rate(y0,y1):
    i=(Y>=y0)&(Y<=y1); p=np.polyfit(Y[i],M[i],1); return p[0]*100/np.mean(M[i])*100, p[0]*100/1e22
for w in [(1900,2025),(1900,1950),(1950,2000),(1975,2025),(2000,2025),(2010,2025)]:
    print('rate %/century, 1e22/century',w,[round(x,3) for x in rate(*w)])
# energy of dipole at surface ~ B0^2 ; axial vs total
print('total change 1900-2025 %',100*(M[-1]/M[0]-1))
# per-degree power at surface Lowes-Mauersberger
for yi in [0,len(Y)-1]:
    R=[]
    for n in range(1,9):
        s=0
        for m in range(0,n+1):
            s+=rows[('g',n,m)][yi]**2
            if m>0: s+=rows[('h',n,m)][yi]**2
        R.append((n+1)*s)
    print(int(Y[yi]),'Rn nT^2 n1..8',[f'{r:.3g}' for r in R], 'nondipole frac', round(sum(R[1:])/sum(R),4))
# linear extrapolation to zero
p=np.polyfit(Y[Y>=1975],M[Y>=1975],1); print('zero-crossing linear 1975-2025 fit year', -p[1]/p[0])


print('--- 5-yr rates')
dg=np.diff(g10)/np.diff(Y); dM=np.diff(M)/np.diff(Y)
for y0,a1,b1,m in zip(Y[:-1],dg,dM,M[:-1]): print(int(y0),'-',int(y0+5),'g10 nT/yr %.2f'%a1,' M %%/century %.2f'%(b1/m*1e4))
# SV-based dM/dt at 2025
s10,s11,t11=12.6,10.0,-21.5
B=np.sqrt(g10[-1]**2+g11[-1]**2+h11[-1]**2)
dB=(g10[-1]*s10+g11[-1]*s11+h11[-1]*t11)/B
print('2025 SV forecast dM/M %/century', dB/B*1e4, ' e-fold time yr', B/abs(dB))
print('g10 change 1900-2025 nT', g10[-1]-g10[0], 'mean nT/yr', (g10[-1]-g10[0])/125)
print('axial share of dipole 2025', abs(g10[-1])/B)

