
import csv, numpy as np, collections
from scipy import stats
D='/workspace/axiom-zero/notes/'
c2b={}; lsad={}
for r in csv.DictReader(open(D+'cycle112/cbsa_pop.csv',encoding='latin-1')):
    if r['STCOU']: c2b[r['STCOU']]=r['CBSA']
    elif not r['MDIV']: lsad[r['CBSA']]=r['LSAD']
met={b for b,l in lsad.items() if l.startswith('Metropolitan')}
f=D+'cycle115/CAINC4__ALL_AREAS_1969_2025.csv'
hdr=None; V=collections.defaultdict(lambda: collections.defaultdict(dict))
for r in csv.reader(open(f,encoding='latin-1')):
    if hdr is None: hdr=r; yrs=[h for h in hdr if h.strip().isdigit()]; yi={y:hdr.index(y) for y in yrs}; continue
    if len(r)<10: continue
    lc=r[4].strip()
    if lc not in ('20','35','36','45','46','47'): continue
    g=r[0].strip().strip('"').strip()
    for y in yrs:
        try: V[y][lc][g]=float(r[yi[y]])
        except: pass
print('years',yrs[0],yrs[-1])
def ols(y,x):
    X=np.column_stack([np.ones(len(y)),x]); return np.linalg.lstsq(X,y,rcond=None)[0][1]
def series(y,lines):
    v=V[y]; mets=collections.defaultdict(list)
    for c,b in c2b.items():
        if b in met: mets[b].append(c)
    cb=[];cc=[]
    for b,cs in mets.items():
        if all(all(c in v[l] for l in lines+('20',)) for c in cs):
            cb.append(b); cc+=cs
    return cb,cc,mets
def Y(v,l,c):
    if l=='NW': return v['35'][c]-v['36'][c]
    if l=='NR': return v['45'][c]
    return v[l][c]
def dfor(y,ls=('NW','NR')):
    v=V[y]; need=('35','36','45') if set(ls)<= {'NW','NR'} else tuple(set(sum([('35','36','45') if l in('NW','NR') else (l,) for l in ls],())))
    cb,cc,mets=series(y,need)
    out={}
    for l in ls:
        cy=np.array([Y(v,l,c) for c in cc]); cp=np.array([v['20'][c] for c in cc]); g=(cy>0)&(cp>0)
        by=np.array([sum(Y(v,l,c) for c in mets[b]) for b in cb]); bp=np.array([sum(v['20'][c] for c in mets[b]) for b in cb])
        bk=ols(np.log10(cy[g]),np.log10(cp[g])); bc=ols(np.log10(by),np.log10(bp))
        out[l]=(bc,bk,bk-bc,len(cb),g.sum())
    return out
for y in ('2021','2010','2019'):
    o=dfor(y)
    for l,(bc,bk,d,nb,nc) in o.items(): print(y,l,'CBSA %.4f (n%d) county %.4f (n%d) d %.4f'%(bc,nb,bk,nc,d))
fu1=[]
for y in ('2010','2019'):
    o=dfor(y); dW=o['NW'][2]; dR=o['NR'][2]; ok=dW>=0.03 and abs(dW)>=2*abs(dR); fu1.append(ok); print('FU1',y,'dNW %.4f dNR %.4f'%(dW,dR),ok)
print('FU1 ->','PASS' if all(fu1) else 'FAIL')
o=dfor('2021',('46','47'))
for l in o: print('2021',l,'CBSA %.4f county %.4f d %.4f'%o[l][:3])
# employment
emp={}
for r in csv.reader(open(D+'cycle115/CAEMP25N__ALL_AREAS_2001_2022.csv',encoding='latin-1')):
    if len(r)>=29 and r[4].strip()=='10':
        try: emp[r[0].strip().strip('"').strip()]=float(r[28])
        except: pass
V['2021']['EMP']=emp
oe=dfor('2021',('EMP',))
dE=oe['EMP'][2]; print('2021 EMP CBSA %.4f county %.4f d %.4f'%oe['EMP'][:3])
print('FU2 ->','PASS' if dE>=0.03 and abs(o['46'][2])<dE/2 and abs(o['47'][2])<dE/2 else 'FAIL')
# LS-A series
ser=[]
for y in yrs:
    try: oo=dfor(y); ser.append((int(y),oo['NW'][2],oo['NR'][2],oo['NW'][3]))
    except Exception as e: print('skip',y,e)
ser=np.array(ser)
np.save(D+'cycle115/dseries.npy',ser)
rho,p=stats.spearmanr(ser[:,0],ser[:,1]); d70=ser[ser[:,0]==1970,1][0]; d19=ser[ser[:,0]==2019,1][0]
print('LS-A rho %.3f P %.2g d1970 %.4f d2019 %.4f ->'%(rho,p,d70,d19),'PASS' if rho>0 and p<0.05 and d70<d19 else 'FAIL')
for row in ser[::4]: print('  %d dNW %.4f dNR %.4f nCBSA %d'%tuple(row))
dd=np.diff(ser[:,1]); yy=ser[1:,0]; med=np.median(np.abs(dd))
j1=abs(dd[yy==2002][0]); j2=abs(dd[yy==2009][0])
print('LS-D median|D| %.4f  |D|01->02 %.4f  08->09 %.4f ratios %.1f %.1f ->'%(med,j1,j2,j1/med,j2/med),'PASS' if max(j1,j2)>3*med else 'FAIL')
top=np.argsort(-np.abs(dd))[:5]; print('  largest jumps', [(int(yy[i]),round(dd[i],4)) for i in top])
