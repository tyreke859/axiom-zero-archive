import numpy as np, gzip
z=np.loadtxt(gzip.open('/workspace/axiom-zero/notes/cycle72/zeros6.gz'))
th=lambda t: t/2*np.log(t/(2*np.pi))-t/2-np.pi/8+1/(48*t)+7/(5760*t**3)
dl=th(z)/np.pi+1-np.arange(1,len(z)+1)
def haarF(x,S):
    c=np.concatenate([[0],np.cumsum(x)]); out=[]
    for s in S:
        h=s//2; i=np.arange(0,len(x)-s+1); out.append(np.sqrt(np.mean(((c[i+s]-c[i+h])-(c[i+h]-c[i]))**2))/h)
    return np.array(out)
def primepowers(X):
    P=[p for p in range(2,int(X)+1) if all(p%q for q in range(2,int(p**.5)+1))]
    out=[]
    for p in P:
        m=1
        while p**m<=X: out.append((m*np.log(p),1/(m*p**(m/2)))); m+=1
    return np.array(out)
W=90000; I0=np.linspace(10000,len(z)-W-1,12).astype(int)
if __name__=='__main__':
    S=np.arange(2,61,2)
    print('SV1 threshold robustness: s* (zeros) and s*/rho (t units) per window')
    res={}
    for thr in (-0.25,-0.40,-0.55):
        ss=[];st=[]
        for i0 in I0:
            x=dl[i0:i0+W]; F=haarF(x,S); tm=np.median(z[i0:i0+W]); rho=np.log(tm/(2*np.pi))/(2*np.pi)
            ls=np.diff(np.log(F))/np.diff(np.log(S)); mid=np.sqrt(S[1:]*S[:-1]); k=np.where(ls<thr)[0][0]
            s_star=np.exp(np.interp(thr,[ls[k],ls[k-1]],[np.log(mid[k]),np.log(mid[k-1])])); ss.append(s_star); st.append(s_star/rho)
        ss=np.array(ss); st=np.array(st)
        print(f" thr {thr}: s* zeros {ss[0]:.2f}->{ss[-1]:.2f} (x{ss[-1]/ss[0]:.3f}); t-units w1 {st[0]:.2f}, w2-12 mean {st[1:].mean():.3f} sd {st[1:].std():.3f} cv {st[1:].std()/st[1:].mean():.3f}; all cv {st.std()/st.mean():.3f}")
    # SV2
    SL=np.arange(2,402,2)
    def firstmin_t(F,S,rho):
        # first local minimum at t-units >= 8 (skip small-scale part)
        st=S/rho
        for j in range(1,len(F)-1):
            if st[j]>=8 and F[j]<F[j-1] and F[j]<=F[j+1]: return st[j]
        return np.nan
    TG=np.geomspace(10,200,60)
    PP={X:primepowers(X) for X in (10,100,1e4)}
    print('\nSV2 prime-sum model sampled at zeros; first local min of F (t units, >=8) and corr(logF) over 10-200 t')
    for wi in (0,6,11):
        i0=I0[wi]; zz=z[i0:i0+W]; x=dl[i0:i0+W]+0.5; tm=np.median(zz); rho=np.log(tm/(2*np.pi))/(2*np.pi)
        Fz=haarF(x-x.mean(),SL); mz=firstmin_t(Fz,SL,rho)
        lz=np.interp(np.log(TG),np.log(SL/rho),np.log(Fz))
        line=f" window {wi+1} t~{tm:.0f}: zeros min {mz:.2f}"
        for X,pp in PP.items():
            M=np.zeros(W)
            for j in range(0,len(pp),200):
                b=pp[j:j+200]; M+= (np.sin(np.outer(zz,b[:,0]))*b[:,1]).sum(1)
            M/=np.pi
            Fm=haarF(M-M.mean(),SL); mm=firstmin_t(Fm,SL,rho); lm=np.interp(np.log(TG),np.log(SL/rho),np.log(Fm))
            small=(SL/rho)<4; ratio=np.median(Fm[small]/Fz[small])
            # closed form uniform-t
            h=(SL/rho)/2; Fu=np.sqrt(np.array([np.sum((pp[:,1]/np.pi)**2*8*np.sin(pp[:,0]*hh/2)**4/(pp[:,0]*hh)**2) for hh in h]))
            mu=firstmin_t(Fu,SL,rho); lu=np.interp(np.log(TG),np.log(SL/rho),np.log(Fu))
            line+=f" | X={X:g}: min {mm:.2f} (closed-form {mu:.2f}), corr {np.corrcoef(lz,lm)[0,1]:.3f} (cf {np.corrcoef(lz,lu)[0,1]:.3f}), model/zeros F at <4t {ratio:.2f}, sd M {M.std():.3f} vs {x.std():.3f}"
        print(line)
        if wi==11:
            np.save('sv2_high.npy',np.vstack([SL/rho,Fz,Fm,Fu]))
    