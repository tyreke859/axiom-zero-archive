"""Cycle 119 F3: White, Phillips & Seymour 2006 reptile RMR (via Gillooly et al. 2017 SI Appendix 1) with original trial temperatures."""
import numpy as np, collections
import fu_dupoue as F
exec(open('outlier.py').read().split("sn=[s")[0])
L=open('gillooly_si.txt').read().split('\n')
W=[]
for l in L[:1122]:
    p=l.split()
    if len(p)>=6 and p[0]=='reptiles':
        mm=float(p[3])
        if mm==0: mm=0.4  # Sphaerodactylus masses printed as 0.00 (rounded); BAS gives 0.4 g
        W.append(dict(name=p[1]+' '+p[2], g=p[1], m=mm, T=float(p[4]), vo2=float(p[5])))
# snake genus set: BAS list + White spellings/synonyms
syn={'Acrantophis':'Boa','Cyclagras':'Hydrodynastes','Elaphe':'Pantherophis','Eryx':'Gonglyophis','Leimadophis':'Liophis','Masticodryas':'Mastigodryas','Lampropeltis miliaris':'Liophis','Philodryas serra':'Tropidodryas','Sibynomorphis':'Sibynomorphus','Thamnodyastes':'Thamnodynastes','Xenodon merremii':'Waglerophis'}
snake_g=set(SERPENTES)|{'Acrantophis','Cyclagras','Elaphe','Eryx','Leimadophis','Masticodryas','Sibynomorphis','Thamnodyastes'}
nonsq={'Alligator','Chelydra','Terrapene','Pseudemys','Sphenodon'}
for w in W:
    w['g2']=syn.get(w['name'], syn.get(w['g'], w['g']))
    w['clade']='S' if w['g'] in snake_g else ('X' if w['g'] in nonsq else 'L')
    w['lm']=np.log10(w['m']); w['lv']=np.log10(w['vo2'])
print('White rows',len(W),collections.Counter(w['clade'] for w in W))
def rep(name,sub,cov=False):
    S=[dict(lm=w['lm'],lv=w['lv'],g=w['g2'],T=w['T']) for w in sub]
    return F.report(name,S,['T'] if cov else None)
if __name__=='__main__':
    sn=[w for w in W if w['clade']=='S']; lz=[w for w in W if w['clade']=='L']
    rep('White snakes, uncorrected MR, original T',sn)
    rep('White snakes + T covariate',sn,True)
    rep('White lizards, uncorrected',lz)
    rep('White lizards + T covariate',lz,True)
    rep('White all reptiles',W)
    rep('White all reptiles + T',W,True)
    # exclude Masticophis
    rep('White snakes excl. Masticophis flagellum',[w for w in sn if 'Masticophis' not in w['name']])
    # BAS: exclude Masticophis
    import fu_bas_audit as B
    B.summ('BAS snakes excl. Masticophis flagellum',[s for s in S if s[2]=='S' and 'Masticophis' not in s[0]])
    B.summ('BAS reptiles excl. Masticophis flagellum',[s for s in S if 'Masticophis' not in s[0]])
    for w in sn:
        if 'Masticophis' in w['name'] or 'Spalerosophis' in w['name']: print(w)
    # T distribution by clade
    for c in 'SL':
        t=np.array([w['T'] for w in W if w['clade']==c]); print(c,'White T mean %.2f sd %.2f'%(t.mean(),t.std()), collections.Counter(t))
