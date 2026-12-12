import pickle, numpy as np, collections, datetime
D=pickle.load(open('s2.pkl','rb')); G=D['G']; P=D['Pg']
def show(sel,lab,maxn=40):
    Q=P[sel]; print('==',lab,len(Q)); c=collections.Counter()
    for dt,d,i,j in Q:
        a,b=G[int(i)],G[int(j)]; c['same:'+a[4] if a[4]==b[4] else 'diff:'+a[4]+'/'+b[4]]+=1
    print(dict(c))
    for dt,d,i,j in Q[:maxn]:
        a,b=G[int(i)],G[int(j)]
        print(f'{datetime.datetime.utcfromtimestamp(a[0]):%Y-%m-%d %H:%M:%S} dt {dt:5.1f}s d {d:6.1f}km  M{a[3]}/{b[3]} {a[4]}/{b[4]} {a[5]} {b[5]}')
show((P[:,0]<8)&(P[:,1]>=100)&(P[:,1]<200),'100-200 km, dt<8 s')
show((P[:,0]<8)&(P[:,1]<100),'<100 km, dt<8 s',maxn=0)
show((P[:,0]>=16)&(P[:,0]<32)&(P[:,1]>=100)&(P[:,1]<200),'100-200 km, 16-32 s',maxn=0)
