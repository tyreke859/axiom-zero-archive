# H37.1: wind catalog core (engine = cycle99/s5_hail.py, generalised), plus LS1 state onset and time-rounding check
import numpy as np, csv, io, zipfile, collections, sys
def load(path):
    z=zipfile.ZipFile(path); nm=z.namelist()[0]
    rows=list(csv.DictReader(io.TextIOWrapper(z.open(nm),encoding='latin-1')))
    g=collections.defaultdict(list); tm=collections.defaultdict(lambda: np.zeros(3))
    for r in rows:
        y=int(r['yr'])
        if y>2023 or r['tz'] not in ('3','9'): continue
        try: hh,mm,_=map(int,r['time'].split(':')); la=float(r['slat']); lo=float(r['slon'])
        except: continue
        if la==0: continue
        t=hh*60+mm-(360 if r['tz']=='9' else 0)
        g[(r['date'],r['st'],r['stf'],r['f1'])].append((y,t,la,lo))
        tm[y]+=[1,mm%5==0,mm==0]
    return g,tm,len(rows)
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 6371*2*np.arcsin(np.sqrt(np.clip(a,0,1)))
def tab(g,keyf):
    acc=collections.defaultdict(lambda: np.zeros(4))
    for k,L in g.items():
        if len(L)<2: continue
        A=np.array(L); y=int(A[0,0]); t=A[:,1]
        D=hav(A[:,2][:,None],A[:,3][:,None],A[:,2][None,:],A[:,3][None,:])
        iu=np.triu_indices(len(L),1); d=D[iu]; dt=np.abs(t[:,None]-t[None,:])[iu]
        f15=np.mean(dt<15); f30=np.mean((dt>=15)&(dt<30)); near=d<16
        acc[keyf(k,y)]+=np.array([np.sum(near&(dt<15)),near.sum()*f15,np.sum(near&(dt>=15)&(dt<30)),near.sum()*f30])
    return acc
def rr(a): return (a[0]/a[1])/(a[2]/a[3]) if a[1]>0 and a[3]>0 and a[2]>0 else float('nan')
if __name__=='__main__':
    path=sys.argv[1]; g,tm,n=load(path); print(path,'rows',n,'groups',len(g))
    acc=tab(g,lambda k,y:y)
    for y in range(1975,2024):
        a=acc[y]
        if a[1]>0: print(y,f'core {a[0]:.0f}/{a[1]:.1f}  ctl {a[2]:.0f}/{a[3]:.1f}  core/ctl {rr(a):.2f}   min%5 {tm[y][1]/tm[y][0]:.2f} min==0 {tm[y][2]/tm[y][0]:.2f} n {tm[y][0]:.0f}')
    for lab,(a0,a1) in [('1980-83',(1980,1983)),('1985-88',(1985,1988)),('1997-2000',(1997,2000)),('1989-95',(1989,1995)),('2001-23',(2001,2023))]:
        a=sum(acc[y] for y in range(a0,a1+1)); print('POOLED',lab,f'core {a[0]:.0f}/{a[1]:.1f} ctl {a[2]:.0f}/{a[3]:.1f} core/ctl {rr(a):.2f}')
    if len(sys.argv)>2:  # LS1 state onset
        acs=tab(g,lambda k,y:(k[1],y)); states=sorted(set(s for s,y in acs))
        print('LS1 state onset (pooled y,y+1 core/ctl < 0.5), states with >=15 expected core pairs 1983-1992')
        for s in states:
            tot=sum(acs[(s,y)][1] for y in range(1983,1993))
            if tot<15: continue
            vals=[]; onset=None
            for y in range(1983,1993):
                a=acs[(s,y)]+acs[(s,y+1)]; v=rr(a); vals.append(f'{y%100:02d}:{v:.2f}({a[0]:.0f}/{a[1]:.1f})')
                if onset is None and v<0.5: onset=y
            print(s,f'exp {tot:.1f} onset {onset}',' '.join(vals))
