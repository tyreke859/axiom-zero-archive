import numpy as np, gzip
d=np.loadtxt('theta.txt'); u=d[:,0]; th=d[:,1]
def theta_small(xmax):
    n=int(xmax)+1; s=np.ones(n+1,bool); s[:2]=False
    for i in range(2,int(n**.5)+1):
        if s[i]: s[i*i::i]=False
    p=np.nonzero(s)[0]; c=np.cumsum(np.log(p)); return p,c
x=np.exp(u); psi=th.copy()
p,c=theta_small(np.exp(u.max()/2)+2)
m=2
while np.exp(u.max()/m)>=2:
    y=x**(1/m); k=np.searchsorted(p,y,side='right'); psi+=np.where(k>0,c[np.maximum(k-1,0)],0); m+=1
# sanity: psi(e^u) at round numbers vs known psi(10^k)? print a few
for X in (1e6,1e9):
    j=np.argmin(abs(x-X)); print(f"check: x={x[j]:.6g} psi={psi[j]:.6f} psi-x={psi[j]-x[j]:.3f}")
sel=u>=5; U=u[sel]; E=(psi[sel]-x[sel])/np.exp(U/2)
print(f"E(u) u 5-23: mean {E.mean():.4f} sd {E.std():.4f}  (n {len(E)})")
du=0.001
def haar(xv,S):
    cc=np.concatenate([[0],np.cumsum(xv)]); out=[]
    for s in S:
        h=s//2; i=np.arange(0,len(xv)-s+1); out.append(np.sqrt(np.mean(((cc[i+s]-cc[i+h])-(cc[i+h]-cc[i]))**2))/h)
    return np.array(out)
S=np.unique((np.geomspace(20,6000,80)/2).astype(int)*2)
g=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'),max_rows=100000)
amp=2/np.sqrt(0.25+g**2)
def cf(su):
    h=su/2; return np.sqrt(np.array([np.sum(amp**2*8*np.sin(g*hh/2)**4/(g*hh)**2)/2 for hh in h]))
def mins(F,st,lo=0.3):
    out=[]
    for j in range(1,len(F)-1):
        if st[j]>=lo and F[j]<F[j-1] and F[j]<=F[j+1]:
            A=np.polyfit(st[j-1:j+2],np.log(F[j-1:j+2]),2); out.append(round(-A[1]/(2*A[0]),3))
    return out
for name,mask in (('u 5-23',U>=5),('u 5-14',U<14),('u 14-23',U>=14)):
    e=E[mask]; F=haar(e-e.mean(),S); st=S*du
    big=(st>=1.5)&(st<=6); sl=np.polyfit(np.log(st[big]),np.log(F[big]),1)[0]
    print(f"{name}: n {len(e)} sd {e.std():.4f}; Haar slope 1.5-6 u {sl:+.2f}; local minima (u) {mins(F,st)[:5]}")
st=S*du; Fc=cf(st)
big=(st>=1.5)&(st<=6)
print(f"explicit-formula closed form (1e5 zeros, uniform u): slope {np.polyfit(np.log(st[big]),np.log(Fc[big]),1)[0]:+.2f}; minima {mins(Fc,st)[:5]}; 2*2pi/gamma1={4*np.pi/g[0]:.4f}, prereg target 1.15x = {1.15*4*np.pi/g[0]:.3f}")
F=haar(E-E.mean(),S); r=F/Fc; print('primes F / closed-form F over 0.3-6 u: median %.3f range %.3f-%.3f'%(np.median(r[st>=0.3]),r[st>=0.3].min(),r[st>=0.3].max()))
np.save('ls2_F.npy',np.vstack([st,F,Fc]))
