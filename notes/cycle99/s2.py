
import numpy as np, pickle, re, glob
res=pickle.load(open('s1.pkl','rb'))
Ob=np.array([5,5,19,8,0,0,3,3,0,0,0,0.]); Eb=np.array([1.0,6.8,18.4,17.4,4.0,0.6,3.7,12.9,15.4,5.0,1.2,0.3])
# exact values from s1.out are rounded; recompute from allN not pickled -> use rounded (note)
blocks=list(range(1985,2009,2))
def ll(rate): rate=np.maximum(rate,1e-12); return np.sum(Ob*np.log(rate*Eb)-rate*Eb)
best=(-1e9,None)
for k in range(1,len(blocks)):
    r1=Ob[:k].sum()/Eb[:k].sum(); r2=max(Ob[k:].sum()/Eb[k:].sum(),1e-12)
    L=ll(np.r_[np.full(k,r1),np.full(len(blocks)-k,r2)])
    if L>best[0]: best=(L,blocks[k],r1,r2)
x=np.arange(len(blocks)); bt=-1e9
for a in np.linspace(-6,3,451):
    for b in np.linspace(-2,1,601):
        L=ll(np.exp(a+b*x))
        if L>bt: bt,ab=L,(a,b)
print('LS-B step',best,'trend',bt,ab,'dlogL',best[0]-bt)
dpdb=set()
for fn in sorted(glob.glob('../cycle98/gDPD*.txt')):
    for ln in open(fn):
        t=ln.split()
        if len(t)>7 and t[0]=='g': dpdb.add(re.sub('[a-z]+$','',t[7]).lstrip('0'))
for lab,sel in [('core<3',lambda x:x['dmin']<3),('0-1',lambda x:x['dmin']<1),('6-10',lambda x:6<=x['dmin']<10)]:
    s=[x for x in res['NOAAm'] if sel(x)]
    print('LS-C',lab,'n',len(s),'absent from DPD',round(np.mean([x['gid'].lstrip('0') not in dpdb for x in s]),3))
print('sample',[x['gid'] for x in res['NOAAm'][:3]],sorted(dpdb)[:3])
# post hoc: N77 0-1 deg births
o=res['N77']; s=[x for x in o if x['dmin']<1]
print('N77 0-1deg n',len(s),'cont',np.mean([x['cont'] for x in s]),'live ends<=1d',np.mean([x['lend']<=1 for x in s]),'live ends<=0d',np.mean([x['lend']<=0 for x in s]))
yrs=[int(1874+x['t']/365.25) for x in s]; import collections; print('years',sorted(collections.Counter(yrs).items()))
print('pairs',[(x['gid'],x['lgid'],x['lend']) for x in s[:25]])
