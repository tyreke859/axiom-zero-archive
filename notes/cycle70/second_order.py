
import numpy as np, gzip
from numpy.polynomial.legendre import leggauss
d0=np.load("gue_p0p1.npz"); sg=d0["s"]; p0=d0["p0"]; p1=d0["p1"]; h=sg[1]-sg[0]
xg,wg=leggauss(40)
def E(s,e):
    if s==0: return 1.0
    x=(xg+1)*s/2; w=wg*s/2; d=x[:,None]-x[None,:]; S=np.sinc(d); u=(np.pi*d)**2
    K=S*(1+e*u/6+e*e*7*u*u/360)
    return np.linalg.det(np.eye(len(x))-np.sqrt(w)[:,None]*K*np.sqrt(w)[None,:])
def p(e):
    Ev=np.array([E(s,e) for s in sg]); return np.gradient(np.gradient(Ev,h),h)
e=0.02; pp=p(e); pm=p(-e)
p1b=(pp-pm)/(2*e); p2=(pp+pm-2*p0)/(2*e*e)
print("p1 consistency max diff",np.abs(p1b-p1).max(), " max|p2|",np.abs(p2).max())
np.save("p2.npy",p2)
# integer-N check: exact CUE_N vs p0+p1/N^2+p2/N^4 at N=3,6 (Toeplitz det, BBLM eq 22)
def Et(s,N):
    j=np.arange(N); D=j[:,None]-j[None,:]
    M=np.where(D==0, s/N, np.sin(np.pi*s/N*D)/(np.pi*np.where(D==0,1,D))); return np.linalg.det(np.eye(N)-M)
for N in (2,3,6):
    sN=sg[sg<=min(N,3.0)]
    Ev=np.array([Et(s,N) for s in sN]); pex=np.gradient(np.gradient(Ev,h),h)
    m=len(sN); r1=np.abs(pex-(p0[:m]+p1[:m]/N**2)).max(); r2=np.abs(pex-(p0[:m]+p1[:m]/N**2+p2[:m]/N**4)).max()
    print(f"N={N}: max|exact-p0|={np.abs(pex-p0[:m]).max():.4f}, resid after 1/N^2 {r1:.4f}, after 1/N^4 {r2:.4f}")
Lam=1.573151; C=1.472107
z=np.loadtxt(gzip.open("zeros6.gz")); th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)
x=th(z)/np.pi+1; s=np.diff(x); tm=0.5*(z[1:]+z[:-1])
bw=0.1; edges=np.arange(0,3.0001,bw); fine=np.linspace(0,3,3001); k=100
ba=lambda f: np.array([np.interp(fine,sg,f,right=0)[i*k:(i+1)*k+1].mean() for i in range(30)])
for lo,hi in [(100000,500000),(1000000,2001051)]:
    ss=s[lo:hi]; n=len(ss); L=np.log(np.median(tm[lo:hi])/(2*np.pi)); Ne=L/np.sqrt(12*Lam); al=1+C/L
    H,_=np.histogram(ss,edges); d=H/(n*bw)-ba(p0)
    v1=ba(np.interp(al*sg,sg,p1,right=0))/Ne**2
    v2=v1+ba(np.interp(al*sg,sg,p2,right=0))/Ne**4
    v2n=ba(p1)/Ne**2+ba(p2)/Ne**4
    for name,v in [("1/N^2 alpha",v1),("+1/N^4 alpha",v2),("+1/N^4 no alpha",v2n)]:
        A=np.dot(d,v)/np.dot(v,v)
        print(lo, name, "A(LS)",round(A,3)," rms resid A=1:",round(np.sqrt(np.mean((d-v)**2)),5)," rms d:",round(np.sqrt(np.mean(d**2)),5))
