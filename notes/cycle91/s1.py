# S1 / LS-1 (prereg.md): Bogomolny-Keating R2 vs zeros' binned R2 (data as cycle90/lsc2.py)
import numpy as np, gzip, mpmath as mp
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
u=z/(2*np.pi)*np.log(z/(2*np.pi*np.e))+7/8
x=np.concatenate([(u[k:]-u[:-k]) for k in range(1,8)]); x=x[x<3]
edges=np.round(np.arange(0,3.0001,0.1),10); h,_=np.histogram(x,bins=edges); data=h/(len(u)*0.1)
se=np.sqrt(h)/(len(u)*0.1)
# primes
N=2_000_000; s=np.ones(N+1,bool); s[:2]=False
for i in range(2,int(N**.5)+1):
    if s[i]: s[i*i::i]=False
P=np.nonzero(s)[0].astype(float); lP=np.log(P)
def dlogzeta_prime(e):   # (zeta'/zeta)'(s) at s=1+ie
    sz=mp.mpc(1,e); z0=mp.zeta(sz); z1=mp.zeta(sz,derivative=1); z2=mp.zeta(sz,derivative=2)
    return complex(z2/z0-(z1/z0)**2), complex(abs(z0)**2)
def R2(sv,E,phioff='full'):
    d=np.log(E/(2*np.pi))/(2*np.pi); out=[]
    for ss in sv:
        e=ss/d
        dlz,az2=dlogzeta_prime(e)
        # d^2/de^2 ln|zeta(1+ie)|^2 = 2 Re d^2/de^2 ln zeta(1+ie) = 2 Re[-(zeta'/zeta)'(1+ie)]
        term1=2*np.real(-dlz)
        # d^2/de^2 ln Phi_diag = 2 sum_p sum_{m>=2} (1-m)/(m^2 p^m)*(-m^2 ln^2 p) cos(m e ln p) = 2 sum_p ln^2p Re[1/(p^{1-ie}-1)^2]
        w=P**(1-1j*e); term2=2*np.sum(lP**2*np.real(1/(w-1)**2))
        diag=-(term1+term2)/(4*np.pi**2)
        if phioff=='full': Pp=P
        elif phioff=='p2': Pp=P[:1]
        else: Pp=None
        if Pp is None: phi=1.0
        else:
            phi=np.exp(np.sum(np.log(1-(1-Pp**(1j*e))**2/(Pp-1)**2)))
        off=2*np.real(az2*np.exp(2j*np.pi*d*e)*phi)/(4*np.pi**2)
        out.append(1+(diag+off)/d**2)
    return np.array(out)
# heights: medians of 16 equal-count blocks
# speed-up (same formula): precompute eps-dependent parts on a grid, interpolate eps^2-scaled quantities
Es=[np.median(b) for b in np.array_split(z,16)]
eg=np.linspace(1e-3,2.6,2600); Dg=[];Ag=[];F=[];F2=[]
for e in eg:
    dlz,az2=dlogzeta_prime(e); w=P**(1-1j*e)
    Dg.append(e*e*(-(2*np.real(-dlz)+2*np.sum(lP**2*np.real(1/(w-1)**2)))/(4*np.pi**2))); Ag.append(e*e*az2)
    F.append(np.exp(np.sum(np.log(1-(1-P**(1j*e))**2/(P-1)**2)))); F2.append(1-(1-2**(1j*e))**2/1.0)
Dg=np.array(Dg);Ag=np.array(Ag);F=np.array(F);F2=np.array(F2)
ci=lambda xs,ys,x: np.interp(x,xs,ys.real)+1j*np.interp(x,xs,ys.imag)
def R2f(sv,E,phioff):
    d=np.log(E/(2*np.pi))/(2*np.pi); e=np.asarray(sv)/d
    phi={'full':ci(eg,F,e),'p2':ci(eg,F2,e),'none':1.0}[phioff]
    off=2*np.real(np.interp(e,eg,Ag)/e**2*np.exp(2j*np.pi*d*e)*phi)/(4*np.pi**2)
    return 1+(np.interp(e,eg,Dg)/e**2+off)/d**2
print('interp check vs direct at s=0.95,E=5e5:',R2f([0.95],5e5,'full'),R2([0.95],5e5),flush=True)
def binned(phioff):
    res=[]
    for a in edges[:-1]:
        sv=np.linspace(a+0.0025,a+0.0975,20)
        res.append(np.mean([R2f(sv,E,phioff).mean() for E in Es]))
    return np.array(res)
import sys
bk=binned('full'); bk0=binned('none'); bk2=binned('p2')
L=1.57314
def cue(a,E):
    Ne=np.log(E/(2*np.pi))/np.sqrt(12*L); y=np.linspace(a,a+0.1,1001)[1:-1]
    return (1-(np.sin(np.pi*y)/(Ne*np.sin(np.pi*y/Ne)))**2).mean()
print('bin  data  se  BK  data-BK  BK_noPhiOff  BK_p2only  CUE_Neff  GUE')
for i,a in enumerate(edges[:-1]):
    y=np.linspace(a,a+0.1,1001)[1:-1]; g=(1-np.sinc(y)**2).mean(); c=np.mean([cue(a,E) for E in Es])
    print(f'{a:.1f} {data[i]:.4f} {se[i]:.4f} {bk[i]:.4f} {data[i]-bk[i]:+.4f} {bk0[i]:.4f} {bk2[i]:.4f} {c:.4f} {g:.4f}',flush=True)
sel=(edges[:-1]>=0.8-1e-9)&(edges[:-1]<2.0-1e-9)
print('S1 max|data-BK| on [0.8,2.0):',np.abs(data-bk)[sel].max(),' bins',sel.sum())
i=9; print('bin 0.9: BK excess',bk[i]-1,' noPhiOff excess',bk0[i]-1,' p2-only excess',bk2[i]-1)
np.savez('s1.npz',edges=edges,data=data,se=se,bk=bk,bk0=bk0,bk2=bk2)
