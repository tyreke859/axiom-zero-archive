
import numpy as np, gzip
z=np.loadtxt(gzip.open("../cycle70/zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)
x=th(z[1000000:2000000])/np.pi+1
rng=np.random.default_rng(1)
Lt=np.log(8.5e5/(2*np.pi)); print("ln(t/2pi)",round(Lt,3),"Lmax",round(Lt/(2*np.pi*np.log(2)),3),"Berry plateau",round((np.log(Lt)+1.4009)/np.pi**2,4))
for L in [0.5,1,2,3,5,10,30,100,1000]:
    st=rng.uniform(x[0],x[-1]-L,200000); n=np.searchsorted(x,st+L)-np.searchsorted(x,st)
    gue=(np.log(2*np.pi*L)+np.euler_gamma+1)/np.pi**2
    print(f"L={L}: zeros Sigma2 {n.var():.4f}  GUE approx {gue:.4f}")

