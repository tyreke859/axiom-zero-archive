import numpy as np, gzip
exec(open('ls2.py').read().split("sel=u>=5")[0].split("for X in")[0])
# independent check of psi at one grid point by direct python sieve
j=np.argmin(abs(u-14.0)); X=x[j]
n=int(X); s=np.ones(n+1,bool); s[:2]=False
for i in range(2,int(n**.5)+1):
    if s[i]: s[i*i::i]=False
P=np.nonzero(s)[0]; ps=0.0
for pp in P:
    q=pp
    while q<=X: ps+=np.log(pp); q*=pp
print(f"independent psi(e^14)={ps:.4f} vs pipeline {psi[j]:.4f}")
sel=u>=5; U=u[sel]; xx=x[sel]
E2=(psi[sel]-xx+np.log(2*np.pi)+0.5*np.log(1-xx**-2))/np.exp(U/2)
def haar(xv,S):
    cc=np.concatenate([[0],np.cumsum(xv)]); out=[]
    for s_ in S:
        h=s_//2; i=np.arange(0,len(xv)-s_+1); out.append(np.sqrt(np.mean(((cc[i+s_]-cc[i+h])-(cc[i+h]-cc[i]))**2))/h)
    return np.array(out)
S=np.unique((np.geomspace(20,6000,80)/2).astype(int)*2); st=S*0.001
g=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'),max_rows=100000); amp=2/np.sqrt(0.25+g**2)
def cf(su,w,a):
    return np.sqrt(np.array([np.sum(a**2*8*np.sin(w*hh/2)**4/(w*hh)**2)/2 for hh in su/2]))
def mins(F,lo=0.3):
    for j in range(1,len(F)-1):
        if st[j]>=lo and F[j]<F[j-1] and F[j]<=F[j+1]:
            A=np.polyfit(st[j-1:j+2],np.log(F[j-1:j+2]),2); return round(-A[1]/(2*A[0]),3)
Fc=cf(st,g,amp); big=(st>=1.5)&(st<=6)
print(f"E2 mean {E2.mean():.4f} sd {E2.std():.4f}")
for name,mask in (('u 5-23',U>=5),('u 5-14',U<14),('u 14-23',U>=14)):
    e=E2[mask]; F=haar(e-e.mean(),S); sl=np.polyfit(np.log(st[big]),np.log(F[big]),1)[0]; r=F/Fc
    print(f"{name}: slope 1.5-6 u {sl:+.2f}; first min {mins(F)}; F/closed-form median {np.median(r[st>=0.3]):.3f} range {r[st>=0.3].min():.3f}-{r[st>=0.3].max():.3f}")
# is the 1.15-1.17 ratio shared structure? first-min / dominant null, truncated sums (uniform sampling closed form, fine grid)
sf=np.linspace(0.5,1.6,2201)
def fmin_fine(w,a,P):
    stt=sf*P; F=np.sqrt(np.array([np.sum(a**2*8*np.sin(w*hh/2)**4/(w*hh)**2) for hh in stt/2])); j=np.argmin(F); return stt[j]/P
pr=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47]
w=[];a=[]
for p in pr:
    m=1
    while p**m<=50: w.append(m*np.log(p)); a.append(1/(m*p**(m/2))); m+=1
w=np.array(w); a=np.array(a); o=np.argsort(w); w=w[o]; a=a[o]
P2=2*2*np.pi/np.log(2); P1=2*2*np.pi/g[0]
for k in (1,2,3,5,len(w)):
    print(f"zeros-side, first {k} prime-power terms: min/null {fmin_fine(w[:k],a[:k],P2):.3f}   | primes-side first {k} zeros: {fmin_fine(g[:k],amp[:k],P1):.3f}")
print(f"primes-side 1e5 zeros: {fmin_fine(g,amp,P1):.3f}")
# two-tone family: ratio depends on (freq ratio, amp ratio)?
for fr,ar in ((np.log(3)/np.log(2),np.sqrt(2/3)),(g[1]/g[0],np.sqrt(0.25+g[0]**2)/np.sqrt(0.25+g[1]**2)),(1.5,0.8),(2.0,0.8),(1.3,0.8)):
    print(f"two tones freq ratio {fr:.3f} amp ratio {ar:.3f}: min/null {fmin_fine(np.array([1,fr]),np.array([1,ar]),4*np.pi):.3f}")
