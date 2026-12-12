# LS2: ComCat association-window core (16 s / 100 km) — ordered pairs dt in [0,64) s, binned by dt and epicentral distance
import csv, glob, sys, numpy as np, datetime as dtm
def load(pat, net=None, eqonly=True):
    E=[]
    for f in sorted(glob.glob(pat)):
        for r in csv.DictReader(open(f)):
            if eqonly and r['type']!='earthquake': continue
            if net and r['net']!=net: continue
            t=dtm.datetime.strptime(r['time'],'%Y-%m-%dT%H:%M:%S.%fZ').replace(tzinfo=dtm.timezone.utc).timestamp()
            E.append((t,float(r['latitude']),float(r['longitude']),float(r['mag']),r['net'],r['id']))
    E.sort(); return E
def hav(la1,lo1,la2,lo2):
    la1,lo1,la2,lo2=map(np.radians,(la1,lo1,la2,lo2))
    a=np.sin((la2-la1)/2)**2+np.cos(la1)*np.cos(la2)*np.sin((lo2-lo1)/2)**2
    return 6371*2*np.arcsin(np.sqrt(np.clip(a,0,1)))
def pairs(E,tmax=64):
    t=np.array([e[0] for e in E]); la=np.array([e[1] for e in E]); lo=np.array([e[2] for e in E])
    out=[]; j0=0
    for i in range(len(E)):
        j=i+1
        while j<len(E) and t[j]-t[i]<tmax:
            out.append((t[j]-t[i],hav(la[i],lo[i],la[j],lo[j]),i,j)); j+=1
    return np.array(out) if out else np.zeros((0,4))
def report(lab,E):
    P=pairs(E); print(f'== {lab}: events {len(E)}, ordered pairs dt<64 s: {len(P)}')
    dts=[0,4,8,12,16,20,24,28,32,48,64]; dbs=[0,50,100,150,200,300,500,1000,20000]
    print('dt\\d  '+' '.join(f'{a}-{b}'.rjust(9) for a,b in zip(dbs[:-1],dbs[1:])))
    for a,b in zip(dts[:-1],dts[1:]):
        m=(P[:,0]>=a)&(P[:,0]<b) if len(P) else []
        print(f'{a:>2}-{b:<3} '+' '.join(f'{int(np.sum(m&(P[:,1]>=c)&(P[:,1]<d))):9d}' for c,d in zip(dbs[:-1],dbs[1:])))
    def R(c,d):
        n1=np.sum((P[:,0]<16)&(P[:,1]>=c)&(P[:,1]<d)); n2=np.sum((P[:,0]>=16)&(P[:,0]<32)&(P[:,1]>=c)&(P[:,1]<d))
        return n1,n2,(n1/n2 if n2 else float('nan'))
    r1=R(0,100); r2=R(100,200); r3=R(200,500)
    print(f'R(<100)={r1[0]}/{r1[1]}={r1[2]:.2f}  R(100-200)={r2[0]}/{r2[1]}={r2[2]:.2f}  R(200-500)={r3[0]}/{r3[1]}={r3[2]:.2f}  ratio R<100/R100-200 = {r1[2]/r2[2]:.2f}')
    print('dt==0 exactly, <100 km:', int(np.sum((P[:,0]==0)&(P[:,1]<100))) if len(P) else 0)
    return P
if __name__=='__main__':
    G=load('glob_*.csv'); Pg=report('global M>=4.5 2000-2025 (all nets)',G)
    C=load('ci_*.csv',net='ci'); Pc=report('S California box, net=ci, M>=2.5',C)
    Ca=load('ci_*.csv'); report('S California box, all nets, M>=2.5',Ca)
    import pickle; pickle.dump(dict(G=G,Pg=Pg,C=C,Pc=Pc),open('s2.pkl','wb'))
