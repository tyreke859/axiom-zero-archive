
exec(open('/workspace/axiom-zero/notes/cycle114/rob.py').read().split('# cluster bootstrap')[0])
import numpy as np, collections
# LS-5
st={}
for r in csv.DictReader(open(D+'cycle112/cbsa_pop.csv',encoding='latin-1')):
    if r['STCOU'] and r['CBSA'] not in st: st[r['CBSA']]=r['STCOU'][:2]
ss=np.array([st.get(x,'00') for x in np.array(k)[mt]])
def within(y,x,grp):
    yy=y.copy(); xx=x.copy()
    for s in set(grp):
        m=grp==s; yy[m]-=yy[m].mean(); xx[m]-=xx[m].mean()
    return (xx@yy)/(xx@xx)
for nm,Y in [('NW',NW),('NR',NR)]:
    y=np.log10(Y[mt]); bp=ols(y,[lp])[0][1]; bw=within(y,lp.copy(),ss)
    print('LS-5 %s pooled %.4f within-state %.4f ratio %.3f (states %d)'%(nm,bp,bw,(bw-1)/(bp-1),len(set(ss))))
# LS-6
exec(open('/workspace/axiom-zero/notes/cycle114/rob.py').read().split('# LS-3 partial')[1].split('rk=lambda')[0])
near=[k[i] for i in range(len(k)) if M[i]==0 and ok[i] and k[i] in gz and min(hav(gz[k[i]],gz[m]) for m,p in mets)<80]
nearset=set(near); cset={c for c,b in c2b.items() if b in nearset}
yrs=list(range(1980,2022)); V=collections.defaultdict(lambda: collections.defaultdict(dict))
hdr=None
for r in csv.reader(open(D+'cycle114/CAINC4__ALL_AREAS_1969_2025.csv',encoding='latin-1')):
    if hdr is None: hdr=r; iy={y:hdr.index(str(y)) for y in yrs}; continue
    if len(r)<10: continue
    g_=r[0].strip().strip('"').strip(); lc=r[4].strip()
    if g_ in cset and lc in ('35','36','42'):
        for y in yrs:
            try: V[lc][y][g_]=float(r[iy[y]])
            except: pass
ms=[]
for y in yrs:
    sh_=[]
    for b in near:
        cs=[c for c,bb in c2b.items() if bb==b]
        try: nw=sum(V['35'][y][c]-V['36'][y][c] for c in cs); ad=sum(V['42'][y][c] for c in cs); sh_.append(ad/nw)
        except KeyError: pass
    ms.append((y,np.mean(sh_),len(sh_)))
for y,m_,n_ in ms: print(y,'%.4f'%m_,n_, end=' | ')
print()
d2119=ms[-1][1]-ms[-3][1]
print('LS-6a 2021-2019 %.4f ->'%d2119,'PASS' if abs(d2119)<0.005 else 'FAIL')
ch=[(abs(ms[i][1]-ms[i-1][1]),ms[i][0]) for i in range(1,len(ms))]
ch.sort(reverse=True); print('LS-6b top changes', [(y,round(v,4)) for v,y in ch[:5]], '->', 'PASS' if any(abs(ch[0][1]-c)<=1 for c in (1990,2000,2010)) else 'FAIL')
