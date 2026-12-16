import pickle, numpy as np, collections
rows=pickle.load(open('rows.pkl','rb'))
def ols(X,y,cl=None):
    X=np.column_stack(X); b,_,_,_=np.linalg.lstsq(X,y,rcond=None); e=y-X@b; n,k=X.shape
    XtXi=np.linalg.inv(X.T@X); S=(X*e[:,None]).T@(X*e[:,None])*n/(n-k); V=XtXi@S@XtXi
    if cl is not None:
        g=collections.defaultdict(lambda: np.zeros(k))
        for i,c in enumerate(cl): g[c]+=X[i]*e[i]
        G=len(g); S2=sum(np.outer(v,v) for v in g.values())*G/(G-1)*(n-1)/(n-k); Vc=XtXi@S2@XtXi
        return b,np.sqrt(np.diag(V)),np.sqrt(np.diag(Vc))
    return b,np.sqrt(np.diag(V)),None
A=np.array([[r[4],r[5],r[6],r[7],r[2]] for r in rows]); st=np.array([r[3] for r in rows])
P,E,PAY,EST,M=A.T; lp=np.log10(P)
m=M==1; one=np.ones
# LS1
b,se,sc=ols([one(m.sum()),lp[m]],np.log10(PAY[m]),st[m]); bp=b[1]; print('LS1 pooled beta %.4f HC1 %.4f cl %.4f n %d'%(b[1],se[1],sc[1],m.sum()))
c=collections.Counter(st[m]); keep=m&np.array([c[s]>=3 for s in st]); ss=sorted(set(st[keep]))
D=[(st[keep]==s).astype(float) for s in ss]
b,se,sc=ols([lp[keep]]+D,np.log10(PAY[keep]),st[keep]); print('LS1 within beta %.4f HC1 %.4f cl %.4f n %d states %d'%(b[0],se[0],sc[0],keep.sum(),len(ss)))
b2,_,_=ols([one(keep.sum()),lp[keep]],np.log10(PAY[keep])); print('  pooled on same subset %.4f'%b2[1])
print('  ratio (bw-1)/(bp-1) = %.3f ; same-subset %.3f ; PASS=%s'%((b[0]-1)/(bp-1),(b[0]-1)/(b2[1]-1),(b[0]-1)<=0.5*(bp-1)))
# LS2
med=np.median(P[m]); lo=m&(P<=med); hi=m&(P>med)
bl,sl,_=ols([one(lo.sum()),lp[lo]],np.log10(PAY[lo])); bh,sh,_=ols([one(hi.sum()),lp[hi]],np.log10(PAY[hi]))
z=(bh[1]-bl[1])/np.hypot(sh[1],sl[1]); from math import erfc,sqrt
print('LS2 low %.4f±%.4f (CI %.3f–%.3f) high %.4f±%.4f diff z %.2f p1 %.4f'%(bl[1],sl[1],bl[1]-1.96*sl[1],bl[1]+1.96*sl[1],bh[1],sh[1],z,0.5*erfc(z/sqrt(2))))
# LS3
lo_,hi_=P[m].min(),P[~m].max(); ov=(P>=lo_)&(P<=hi_)
b,se,sc=ols([one(ov.sum()),lp[ov],M[ov]],np.log10(PAY[ov]/P[ov]),st[ov]); zz=b[2]/se[2]
print('LS3 metro coef %.4f (x%.3f) HC1 se %.4f z %.2f p %.4f cl se %.4f n %d'%(b[2],10**b[2],se[2],zz,erfc(abs(zz)/sqrt(2)),sc[2],ov.sum()))
# LS4
b,se,_=ols([one(m.sum()),lp[m]],np.log10(EST[m])); b5,se5,_=ols([one(m.sum()),lp[m]],np.log10(E[m]/EST[m])); b6,se6,_=ols([one(m.sum()),lp[m]],np.log10(E[m]))
b7,se7,_=ols([one(m.sum()),lp[m]],np.log10(PAY[m]/E[m]))
print('LS4 beta_est %.4f±%.4f ; firm size %.4f±%.4f ; emp %.4f±%.4f ; wage %.4f±%.4f'%(b[1],se[1],b5[1],se5[1],b6[1],se6[1],b7[1],se7[1]))
