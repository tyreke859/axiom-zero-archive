
exec(open('/workspace/axiom-zero/notes/cycle115/farm.py').read().split('def d(y,nf)')[0].replace("print(","(lambda *a,**k:None)("))
rng=np.random.default_rng(1150)
def prep(y,fn):
    v=V[y]; cb,cc,mets=series(y,('35','12','45'))
    G={}
    for b in cb:
        cs=[c for c in mets[b] if fn(v,c)>0 and v['20'][c]>0]
        if len(cs)>=2: G[b]=(np.log10([v['20'][c] for c in cs]),np.log10([fn(v,c) for c in cs]),cs)
    return G
nf=lambda v,c: v['35'][c]-v['12'][c]; rs=lambda v,c: v['45'][c]
def slope(G,bs):
    x=np.concatenate([G[b][0]-G[b][0].mean() for b in bs]); yv=np.concatenate([G[b][1]-G[b][1].mean() for b in bs]); return np.sum(x*yv)/np.sum(x*x)
for nm,fn in [('nonfarm work',nf),('residence L45',rs)]:
    A=prep('2009',fn); B=prep('2023',fn); bs=sorted(set(A)&set(B))
    d0=slope(B,bs)-slope(A,bs); bt=[]
    for _ in range(1000):
        s=rng.choice(bs,len(bs)); bt.append(slope(B,s)-slope(A,s))
    print('LS-G %s n %d slope2009 %.3f slope2023 %.3f diff %.4f CI [%.4f,%.4f]'%(nm,len(bs),slope(A,bs),slope(B,bs),d0,*np.percentile(bt,[2.5,97.5])))
    if nm=='nonfarm work': print('LS-G ->','PASS' if d0<=-0.03 and np.percentile(bt,97.5)<0 else 'FAIL')
# LS-H
v9=V['2009']; v3=V['2023']; A=prep('2009',nf); B=prep('2023',nf); bs=sorted(set(A)&set(B))
fe=fp=0; n=0; pe=[]; pp=[]
for b in bs:
    cs=A[b][2]
    if set(cs)!=set(B[b][2]): continue
    core=max(cs,key=lambda c:v9['20'][c]); n+=1
    se=lambda v: nf(v,core)/sum(nf(v,c) for c in cs); sp=lambda v: v['20'][core]/sum(v['20'][c] for c in cs)
    pe.append(se(v3)-se(v9)); pp.append(sp(v3)-sp(v9))
pe=np.array(pe); pp=np.array(pp)
print('LS-H n %d core earn share fell in %.3f; core pop share fell in %.3f; median d earn %.4f d pop %.4f ->'%(n,np.mean(pe<0),np.mean(pp<0),np.median(pe),np.median(pp)),'PASS' if np.mean(pe<0)>0.6 and np.mean(pp<0)<0.5 else 'FAIL')
# post hoc: earnings-per-capita gap core vs rest
print('post hoc: share of metros where core earnings share fell MORE than core pop share: %.3f'%np.mean(pe<pp))
