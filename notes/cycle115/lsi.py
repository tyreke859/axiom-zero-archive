
exec(open('/workspace/axiom-zero/notes/cycle115/farm.py').read().split('def d(y,nf)')[0].replace("print(","(lambda *a,**k:None)("))
rng=np.random.default_rng(1151)
def parts(y,fn):
    v=V[y]; cb,cc,mets=series(y,('35','12','45'))
    by=np.array([sum(fn(v,c) for c in mets[b]) for b in cb]); bp=np.array([sum(v['20'][c] for c in mets[b]) for b in cb])
    cy=np.array([fn(v,c) for c in cc]); cp=np.array([v['20'][c] for c in cc]); g=cy>0
    return ols(np.log10(by),np.log10(bp)), ols(np.log10(cy[g]),np.log10(cp[g])), cb, np.log10(by), np.log10(bp)
nf=lambda v,c: v['35'][c]-v['12'][c]; rs=lambda v,c: v['45'][c]; pi=lambda v,c: v['10'][c] if '10' in v and c in v['10'] else np.nan
for nm,fn in [('nonfarm work',nf),('residence L45',rs)]:
    out={}
    for y in ('1969','1990','2000','2009','2015','2019','2023','2025'):
        bc,bk,cb,ly,lp=parts(y,fn); out[y]=(bc,bk,dict(zip(cb,zip(ly,lp))))
        print(nm,y,'beta CBSA %.4f county %.4f d %.4f'%(bc,bk,bk-bc))
    A=out['2009'][2]; B=out['2023'][2]; bs=sorted(set(A)&set(B))
    dB=out['2023'][0]-out['2009'][0]; dd=(out['2023'][1]-out['2023'][0])-(out['2009'][1]-out['2009'][0])
    bt=[]
    for _ in range(1000):
        s=rng.choice(bs,len(bs))
        b1=ols(np.array([B[x][0] for x in s]),np.array([B[x][1] for x in s])); b0=ols(np.array([A[x][0] for x in s]),np.array([A[x][1] for x in s])); bt.append(b1-b0)
    print(nm,'Delta beta_CBSA %.4f CI [%.4f,%.4f]; Delta d %.4f; share of -Dd from Dbeta_CBSA %.2f'%(dB,*np.percentile(bt,[2.5,97.5]),dd,dB/(-dd) if dd!=0 else np.nan))
    if nm=='nonfarm work': print('LS-I ->','PASS' if dB>=0.02 and dB>=(2/3)*(-dd) else 'FAIL')
