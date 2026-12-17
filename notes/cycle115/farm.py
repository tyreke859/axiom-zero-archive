
exec(open('/workspace/axiom-zero/notes/cycle115/run.py').read().split('fu1=[]')[0].replace("print(","(lambda *a,**k:None)("))
for r in csv.reader(open(f,encoding='latin-1')):
    if len(r)>10 and r[4].strip()=='12':
        g=r[0].strip().strip('"').strip()
        for y in yrs:
            try: V[y]['12'][g]=float(r[yi[y]])
            except: pass
def d(y,nf):
    v=V[y]; cb,cc,mets=series(y,('35','12'))
    val=lambda c: v['35'][c]-(v['12'][c] if nf else 0)
    cy=np.array([val(c) for c in cc]); cp=np.array([v['20'][c] for c in cc]); g=cy>0
    by=np.array([sum(val(c) for c in mets[b]) for b in cb]); bp=np.array([sum(v['20'][c] for c in mets[b]) for b in cb])
    fs=sum(v['12'][c] for c in cc)/sum(v['35'][c] for c in cc)
    return ols(np.log10(cy[g]),np.log10(cp[g]))-ols(np.log10(by),np.log10(bp)), fs, len(cb), (~g).sum()
out=np.array([(int(y),*d(y,False)[:2],d(y,True)[0],d(y,True)[2]) for y in yrs])
np.save(D+'cycle115/farm.npy',out)
Y_,dg,fs,dn,nb=out.T
Dg=np.diff(dg); Dn=np.diff(dn); Df=np.diff(fs); yy=Y_[1:]
s1=Dn.std()/Dg.std()
j=lambda D,yr: D[yy==yr][0]
print('nCBSA',set(nb))
print('sd ratio %.3f'%s1)
for yr in (1980,1981,2013): print(yr,'jump L35 %.4f nonfarm %.4f'%(j(Dg,yr),j(Dn,yr)))
ok=s1<=0.6 and abs(j(Dn,1980))<=0.5*abs(j(Dg,1980)) and abs(j(Dn,2013))<=0.5*abs(j(Dg,2013))
print('LS-F ->','PASS' if ok else 'FAIL', '| (iii) corr(Dd, Dfarmshare) %.3f'%np.corrcoef(Dg,Df)[0,1])
print('nonfarm d series:',' '.join('%d:%.3f'%(a,b) for a,b in zip(Y_[::3],dn[::3])))
print('farm share:',' '.join('%d:%.3f'%(a,b) for a,b in zip(Y_[::3],fs[::3])))
from scipy import stats
print('Spearman(year, d_nonfarm) %.3f P %.2g; 1969-2009 rho %.3f; 2009-2025 rho %.3f'%(*stats.spearmanr(Y_,dn),stats.spearmanr(Y_[Y_<=2009],dn[Y_<=2009])[0],stats.spearmanr(Y_[Y_>=2009],dn[Y_>=2009])[0]))
