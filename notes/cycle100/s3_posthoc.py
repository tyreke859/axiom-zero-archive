# post hoc: finer distance split and network composition of near, short-dt pairs (global)
import pickle, numpy as np, collections
D=pickle.load(open('s2.pkl','rb')); G=D['G']; P=D['Pg']
dts=[0,4,8,16,32,64]; dbs=[0,25,50,75,100,150,200]
print('global: counts per 4 s (normalised) by dt bin x distance bin')
print('dt\\d '+' '.join(f'{a}-{b}'.rjust(8) for a,b in zip(dbs[:-1],dbs[1:])))
for a,b in zip(dts[:-1],dts[1:]):
    m=(P[:,0]>=a)&(P[:,0]<b); s=(b-a)/4
    print(f'{a}-{b}'.ljust(6)+' '.join(f'{np.sum(m&(P[:,1]>=c)&(P[:,1]<d))/s:8.1f}' for c,d in zip(dbs[:-1],dbs[1:])))
near=P[(P[:,1]<100)&(P[:,0]<64)]
def typ(i,j):
    a,b=G[int(i)][4],G[int(j)][4]; return 'same:'+a if a==b else 'diff'
for lab,(a,b) in [('0-8',(0,8)),('8-16',(8,16)),('16-32',(16,32)),('32-64',(32,64))]:
    m=near[(near[:,0]>=a)&(near[:,0]<b)]; c=collections.Counter(typ(i,j) for _,_,i,j in m)
    print(lab,len(m),dict(c.most_common(6)))
# by era (rule/PDL era ~ ComCat): 2000-2012 vs 2013-2025
import datetime
cut=datetime.datetime(2013,1,1,tzinfo=datetime.timezone.utc).timestamp()
for lab,sel in [('2000-12',lambda t:t<cut),('2013-25',lambda t:t>=cut)]:
    m=np.array([sel(G[int(i)][0]) for i in P[:,2]])
    Q=P[m]; f=lambda a,b,c,d: np.sum((Q[:,0]>=a)&(Q[:,0]<b)&(Q[:,1]>=c)&(Q[:,1]<d))
    print(lab,'<100km per 4s: 0-8',f(0,8,0,100)/2,' 8-16',f(8,16,0,100)/2,' 16-32',f(16,32,0,100)/4,' 32-64',f(32,64,0,100)/8,'| far>1000 0-8',f(0,8,1000,2e4)/2,' 16-32',f(16,32,1000,2e4)/4)
# magnitude of the earlier event for near 0-8 s pairs vs 16-32
for lab,(a,b) in [('0-8',(0,8)),('16-32',(16,32)),('32-64',(32,64))]:
    m=near[(near[:,0]>=a)&(near[:,0]<b)]
    mx=[max(G[int(i)][3],G[int(j)][3]) for _,_,i,j in m]; print(lab,'median larger mag',np.median(mx),'share larger>=6',np.mean(np.array(mx)>=6).round(2))
