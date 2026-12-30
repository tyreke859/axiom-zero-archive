
import csv, glob, math, random, collections
rows=[]
for f in sorted(glob.glob('/workspace/axiom-zero/notes/cycle148/kyoto/*.csv')):
    with open(f, encoding='latin-1') as fh:
        r=list(csv.reader(fh))
    h=[x.strip() for x in r[0]]
    if 'Moon Phase' not in h: print('nophase',f); continue
    iy=h.index('Year'); ic=h.index('Color'); im=h.index('Moon Phase'); idt=h.index('Date')
    for row in r[1:]:
        if len(row)<=im or not row[iy].strip(): continue
        try: ph=float(row[im])
        except: ph=None
        rows.append(dict(file=f.split('/')[-1],year=row[iy],date=row[idt],color=row[ic].strip(),ph=ph))
print('records',len(rows))
c=collections.Counter(x['color'] for x in rows); print(c.most_common(15))
good=[x for x in rows if x['ph'] is not None and 0<=x['ph']<=1]
print('with phase',len(good))
def cls(col):
    col=col.upper()
    hasR='R' in col and 'BR' not in col.replace('R','R')  # crude
    if col in ('R','RED') or (col.startswith('R') and 'W' not in col): return 'red'
    if col in ('W','WHITE'): return 'white'
    if col=='' : return 'none'
    return 'other'
for x in good: x['k']=cls(x['color']); x['f']=(1-math.cos(2*math.pi*x['ph']))/2
for k in ['red','white','other','none']:
    fs=[x['f'] for x in good if x['k']==k]
    if not fs: continue
    near=sum(1 for x in good if x['k']==k and abs(x['ph']-0.5)<0.125)
    print(k,len(fs),'mean f %.3f'%(sum(fs)/len(fs)),'near-full(|ph-.5|<.125) %d (exp %.1f)'%(near,len(fs)*0.25))
# Rayleigh-like test vs uniform: mean f under uniform = 0.5, var of f = 1/8
for k in ['red','white']:
    fs=[x['f'] for x in good if x['k']==k]; n=len(fs)
    z=(sum(fs)/n-0.5)/math.sqrt(0.125/n); print(k,'z(mean f vs uniform)=%.2f'%z)
# red vs white permutation on mean f
R=[x['f'] for x in good if x['k']=='red']; W=[x['f'] for x in good if x['k']=='white']
obs=sum(R)/len(R)-sum(W)/len(W); allf=R+W; cnt=0; random.seed(1)
for i in range(20000):
    random.shuffle(allf); d=sum(allf[:len(R)])/len(R)-sum(allf[len(R):])/len(W)
    if d<=obs: cnt+=1
print('red-white mean f diff %.3f, one-sided p(red lower)=%.4f'%(obs,cnt/20000))
# histogram in 8 phase bins
for k in ['red','white']:
    b=[0]*8
    for x in good:
        if x['k']==k: b[min(7,int(x['ph']*8))]+=1
    print(k,b)
