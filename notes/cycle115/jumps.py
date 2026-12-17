
exec(open('/workspace/axiom-zero/notes/cycle115/run.py').read().split('fu1=[]')[0].replace("print(","(lambda *a,**k:None)("))
def dlist(y,drop=None):
    v=V[y]; cb,cc,mets=series(y,('35','36','45'))
    cb=[b for b in cb if b!=drop]; cc=[c for b in cb for c in mets[b]]
    cy=np.array([v['35'][c]-v['36'][c] for c in cc]); cp=np.array([v['20'][c] for c in cc]); g=cy>0
    by=np.array([sum(v['35'][c]-v['36'][c] for c in mets[b]) for b in cb]); bp=np.array([sum(v['20'][c] for c in mets[b]) for b in cb])
    return ols(np.log10(cy[g]),np.log10(cp[g]))-ols(np.log10(by),np.log10(bp)), cb
names={}
for r in csv.DictReader(open(D+'cycle112/cbsa_pop.csv',encoding='latin-1')):
    if not r['STCOU'] and not r['MDIV']: names[r['CBSA']]=r['NAME']
for y0,y1 in [('1979','1980'),('1980','1981'),('2012','2013')]:
    a,cb=dlist(y0); b,_=dlist(y1); base=b-a; inf=[]
    for x in cb:
        inf.append((base-(dlist(y1,x)[0]-dlist(y0,x)[0]),x))
    inf.sort(key=lambda t:-abs(t[0]))
    print(y0,'->',y1,'jump %.4f'%base,'top influences:',[(names.get(x,x)[:28],round(t,4)) for t,x in inf[:4]])
