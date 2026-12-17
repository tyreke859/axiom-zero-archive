
exec(open('/workspace/axiom-zero/notes/cycle115/run.py').read().split('fu1=[]')[0].replace("print(","(lambda *a,**k:None)("))
rng=np.random.default_rng(115)
# P1 post hoc: gross L35 series around 2010-2014 and 2019-2023
def dgross(y):
    v=V[y]; cb,cc,mets=series(y,('35',))
    cy=np.array([v['35'][c] for c in cc]); cp=np.array([v['20'][c] for c in cc]); g=(cy>0)
    by=np.array([sum(v['35'][c] for c in mets[b]) for b in cb]); bp=np.array([sum(v['20'][c] for c in mets[b]) for b in cb])
    return ols(np.log10(cy[g]),np.log10(cp[g]))-ols(np.log10(by),np.log10(bp))
print('P1 gross L35 d:', ' '.join('%s:%.3f'%(y,dgross(y)) for y in ['1969','1980','1990','2000','2009','2010','2011','2012','2013','2014','2019','2020','2021','2022','2025']))
# LS-B within-CBSA FE, 2021
v=V['2021']; cb,cc,mets=series('2021',('35','36','45'))
multi=[b for b in cb if len(mets[b])>=2]
def within(bs):
    ys={'NW':[],'NR':[]}; xs=[]
    for b in bs:
        cs=[c for c in mets[b] if v['35'][c]-v['36'][c]>0 and v['45'][c]>0]
        if len(cs)<2: continue
        lp=np.log10([v['20'][c] for c in cs]); xs.append(lp-lp.mean())
        for l in ys:
            yv=np.log10([Y(v,l,c) for c in cs]); ys[l].append(yv-yv.mean())
    x=np.concatenate(xs)
    return {l:np.sum(x*np.concatenate(ys[l]))/np.sum(x*x) for l in ys}
w=within(multi); bs=[within(rng.choice(multi,len(multi))) for _ in range(1000)]
ci={l:np.percentile([b[l] for b in bs],[2.5,97.5]) for l in w}
print('LS-B nCBSA %d within beta NW %.3f CI [%.3f,%.3f]  NR %.3f CI [%.3f,%.3f]'%(len(multi),w['NW'],*ci['NW'],w['NR'],*ci['NR']))
# LS-C Hill tails top 200 over all counties 2021
cs=[c for c in v['45'] if c in v['35'] and c in v['36'] and len(c)==5 and not c.endswith('000')]
nw=np.array([v['35'][c]-v['36'][c] for c in cs]); nr=np.array([v['45'][c] for c in cs])
def hill(x,k=200):
    s=np.sort(x[x>0])[::-1]; return 1/np.mean(np.log(s[:k]/s[k]))
z=(hill(nr)-hill(nw)); bz=[]
for _ in range(1000):
    i=rng.integers(0,len(cs),len(cs)); bz.append(hill(nr[i])-hill(nw[i]))
print('LS-C n %d zeta NW %.3f NR %.3f diff %.3f CI [%.3f,%.3f]'%(len(cs),hill(nw),hill(nr),z,*np.percentile(bz,[2.5,97.5])))
