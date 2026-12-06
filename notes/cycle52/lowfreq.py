
import numpy as np, csv
from scipy.stats import norm
ext={}
for row in csv.reader(open('../cycle51/N_09_v4.0.csv')):
    try: y=int(row[0]); e=float(row[4])
    except: continue
    if e>0: ext[y]=e
yrs=np.array(sorted(ext)); E=np.array([ext[y] for y in yrs]); n=len(E)
c={}
for r in list(csv.reader(open('../cycle51/co2.csv')))[1:]: c[int(r[2])]=float(r[3])/1e9
c[2026]=c[2025]+(c[2025]-c[2024]); C=np.array([c[y] for y in yrs])
win=yrs>=2007; t=yrs[win]; w=np.zeros(n); tc=t-t.mean(); w[win]=tc/(tc**2).sum()*10  # slope per decade functional
obs=w@E
def ar1cov(phi,var):
    i=np.arange(n); return var*phi**np.abs(i[:,None]-i[None,:])
def gls(X,S):
    A=np.column_stack([np.ones(n),X]); Si=np.linalg.inv(S)
    b=np.linalg.solve(A.T@Si@A,A.T@Si@E); r=E-A@b
    sign,ld=np.linalg.slogdet(S); ll=-0.5*(r@Si@r+ld+n*np.log(2*np.pi))
    # REML adds -0.5 log det(A' Si A)
    reml=ll-0.5*np.linalg.slogdet(A.T@Si@A)[1]
    return b,A@b,ll,reml
def cov(p): # p=(s1,phi1,s2,tau2)
    s1,phi1,s2,tau=p; S=ar1cov(phi1,s1**2)
    if s2>0: S=S+ar1cov(np.exp(-1/tau),s2**2)
    return S+1e-9*np.eye(n)
from scipy.optimize import minimize
for name,X in [('time',yrs.astype(float)),('cumCO2',C)]:
    print('==',name,'obs slope',round(obs,3))
    # best AR1 by REML
    f=lambda q: -gls(X,cov((np.exp(q[0]),np.tanh(q[1]),0,1)))[3]
    q=minimize(f,[np.log(.5),0.2],method='Nelder-Mead').x; s1,phi1=np.exp(q[0]),np.tanh(q[1])
    b,det,ll,reml0=gls(X,cov((s1,phi1,0,1)))
    S=cov((s1,phi1,0,1)); sdw=np.sqrt(w@S@w); P=1-norm.cdf((obs-w@det)/sdw)
    print(f' AR1 REML: s {s1:.3f} phi {phi1:.2f} REML {reml0:.2f} det slope {w@det:.3f} sd(noise slope) {sdw:.3f} P(final>=obs) {P:.4f}')
    for tau in [10,20,40]:
        rows=[]
        for s2 in [0,0.1,0.2,0.3,0.4,0.5,0.6]:
            # refit s1,phi1 by REML given s2,tau
            g=lambda q: -gls(X,cov((np.exp(q[0]),np.tanh(q[1]),s2,tau)))[3]
            q=minimize(g,[np.log(.45),0.1],method='Nelder-Mead').x; a,ph=np.exp(q[0]),np.tanh(q[1])
            S=cov((a,ph,s2,tau)); b,det,ll,reml=gls(X,S); sdw=np.sqrt(w@S@w)
            P=1-norm.cdf((obs-w@det)/sdw)
            rows.append(f'  tau {tau} s2 {s2:.1f}: s1 {a:.3f} phi1 {ph:+.2f} dREML {reml-reml0:+.2f} det {w@det:.3f} sdslope {sdw:.3f} P {P:.4f}')
        print('\n'.join(rows))
    # profile: max REML with free s2 per tau
    for tau in [10,20,40]:
        h=lambda q: -gls(X,cov((np.exp(q[0]),np.tanh(q[1]),np.exp(q[2]),tau)))[3]
        best=min((minimize(h,[np.log(.45),0.1,np.log(s0)],method='Nelder-Mead') for s0 in [.05,.2,.4]),key=lambda r:r.fun)
        a,ph,s2=np.exp(best.x[0]),np.tanh(best.x[1]),np.exp(best.x[2])
        print(f' free s2 tau {tau}: s1 {a:.3f} phi1 {ph:+.2f} s2 {s2:.3f} dREML {-best.fun-reml0:+.2f}')

print('== required s2 for P=0.2 (time & cumCO2), and dREML there')
for name,X in [('time',yrs.astype(float)),('cumCO2',C)]:
    f=lambda q: -gls(X,cov((np.exp(q[0]),np.tanh(q[1]),0,1)))[3]
    q=minimize(f,[np.log(.5),0.2],method='Nelder-Mead').x; reml0=-f(q)
    for tau in [10,20,40]:
        for s2 in np.arange(0.6,2.01,0.1):
            g=lambda q: -gls(X,cov((np.exp(q[0]),np.tanh(q[1]),s2,tau)))[3]
            r=minimize(g,[np.log(.42),-0.05],method='Nelder-Mead'); a,ph=np.exp(r.x[0]),np.tanh(r.x[1])
            S=cov((a,ph,s2,tau)); b,det,ll,reml=gls(X,S); sdw=np.sqrt(w@S@w); P=1-norm.cdf((obs-w@det)/sdw)
            if P>=0.2:
                print(f' {name} tau {tau}: s2 {s2:.1f} P {P:.3f} dREML {reml-reml0:+.2f} det {w@det:.3f} lowfreq var share {s2**2/(s2**2+a**2):.2f}'); break
        else: print(f' {name} tau {tau}: P<0.2 up to s2 2.0')
# leave-pause-out: does low-freq preference survive dropping 2007-2026 from likelihood? fit on 1979-2006 only
m=yrs<=2006; 
def gls_sub(X,S,m):
    A=np.column_stack([np.ones(m.sum()),X[m]]); Sm=S[np.ix_(m,m)]; Si=np.linalg.inv(Sm); Em=E[m]
    b=np.linalg.solve(A.T@Si@A,A.T@Si@Em); r=Em-A@b
    return -0.5*(r@Si@r+np.linalg.slogdet(Sm)[1])-0.5*np.linalg.slogdet(A.T@Si@A)[1]
X=yrs.astype(float)
f=lambda q: -gls_sub(X,cov((np.exp(q[0]),np.tanh(q[1]),0,1)),m)
r0=minimize(f,[np.log(.5),0.2],method='Nelder-Mead'); print('1979-2006 AR1 REML',-r0.fun,'s',np.exp(r0.x[0]),'phi',np.tanh(r0.x[1]))
for tau in [10,20]:
    h=lambda q: -gls_sub(X,cov((np.exp(q[0]),np.tanh(q[1]),np.exp(q[2]),tau)),m)
    best=min((minimize(h,[np.log(.4),0.0,np.log(s0)],method='Nelder-Mead') for s0 in [.05,.2,.5]),key=lambda r:r.fun)
    print(f' 1979-2006 free s2 tau {tau}: s2 {np.exp(best.x[2]):.3f} dREML {-best.fun+r0.fun:+.2f}')

print('== England-definition: P(2005-2024 slope >= thr) under AR1 REML null and REML-best lowfreq')
w2=np.zeros(n); m2=(yrs>=2005)&(yrs<=2024); t2=yrs[m2]-yrs[m2].mean(); w2[m2]=t2/(t2**2).sum()*10
print(' obs 2005-2024 slope', round(w2@E,3))
for name,X in [('time',yrs.astype(float)),('cumCO2',C)]:
    f=lambda q: -gls(X,cov((np.exp(q[0]),np.tanh(q[1]),0,1)))[3]
    q=minimize(f,[np.log(.5),0.2],method='Nelder-Mead').x
    for lab,p in [('AR1',(np.exp(q[0]),np.tanh(q[1]),0,1)),('AR1+lf tau20 s2 .53',(0.43,-0.08,0.53,20))]:
        S=cov(p); b,det,ll,reml=gls(X,S); sd=np.sqrt(w2@S@w2)
        print(f' {name} {lab}: det {w2@det:.3f} sd {sd:.3f} P(>=-0.29) {1-norm.cdf((-0.29-w2@det)/sd):.3f} P(>=-0.35) {1-norm.cdf((-0.35-w2@det)/sd):.3f}')
