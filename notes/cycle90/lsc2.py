import numpy as np, gzip
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
u=z/(2*np.pi)*np.log(z/(2*np.pi*np.e))+7/8
x=np.concatenate([(u[k:]-u[:-k]) for k in range(1,8)]); x=x[x<3]
h,e=np.histogram(x,bins=np.arange(0,3.0001,0.1)); r=h/(len(u)*0.1)
g=lambda y: 1-np.sinc(y)**2
for a,b in zip(e[:-1],r): print(f'{a:.1f} {b:.4f} GUE {g(np.linspace(a,a+0.1,1001)).mean():.4f}')
