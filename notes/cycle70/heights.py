
import numpy as np, gzip
d0=np.load("gue_p0p1.npz"); sg=d0["s"]; p0=d0["p0"]; p1=d0["p1"]
print("max|p1|",np.abs(p1).max()," at s",sg[np.argmax(np.abs(p1))])
Lam=1.573151; C=1.472107
def fitA(s, L, bw=0.1):
    edges=np.arange(0,3.0001,bw); n=len(s)
    H,_=np.histogram(s,edges); emp=H/(n*bw)
    Ne=L/np.sqrt(12*Lam); al=1+C/L
    fine=np.linspace(0,3,3001); k=int(round(bw/0.001))
    ba=lambda f: np.array([np.interp(fine,sg,f,right=0)[i*k:(i+1)*k+1].mean() for i in range(len(edges)-1)])
    b0=ba(p0); pred=ba(np.interp(al*sg,sg,p1,right=0))/Ne**2
    err=np.sqrt(np.maximum(b0,1e-6)/(n*bw))  # expected-count errors under GUE
    d=emp-b0
    A=np.sum(d*pred/err**2)/np.sum(pred**2/err**2); Ae=1/np.sqrt(np.sum(pred**2/err**2))
    return Ne,al,A,Ae,np.sum((d/err)**2),np.sum(((d-pred)/err)**2),len(edges)-1
def load_off(f):
    lines=open(f).read().split("\n"); base=float(lines[0].split("-")[1].split(",")[0].split()[0])
    vals=[]
    for l in lines:
        try: vals.append(float(l))
        except: pass
    return base,np.array(vals)
for f in ["zeros3","zeros4","zeros5"]:
    base,v=load_off(f); v=v[v<1e4] if v.max()>1e6 else v
    t=base+v.mean(); L=np.log(t/(2*np.pi)); s=np.diff(v)*L/(2*np.pi)
    print(f,"base",base,"n",len(v),"mean s",round(s.mean(),5), "fit:",[round(float(x),3) for x in fitA(s,L)])
# low-height windows with same estimator (independent of earlier bin errors)
z=np.loadtxt(gzip.open("zeros6.gz"))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)
x=th(z)/np.pi+1; s=np.diff(x); tm=0.5*(z[1:]+z[:-1])
for lo,hi in [(1000,100000),(100000,500000),(500000,1000000),(1000000,2001051)]:
    L=np.log(np.median(tm[lo:hi])/(2*np.pi))
    print("zeros6",lo,hi,[round(float(x),3) for x in fitA(s[lo:hi],L)])
# block-subsample check of A error (correlated spacings): split last window into 10 blocks
As=[fitA(s[lo:lo+100000],np.log(np.median(tm[lo:lo+100000])/(2*np.pi)))[2] for lo in range(1000000,2000000,100000)]
print("10 blocks of 1e5 (t 6e5-1.13e6): A mean",np.mean(As),"sd",np.std(As,ddof=1),"-> se of mean",np.std(As,ddof=1)/np.sqrt(10))
print("naive Ae for one 1e5 block", fitA(s[1000000:1100000],np.log(np.median(tm[1000000:1100000])/(2*np.pi)))[3])
