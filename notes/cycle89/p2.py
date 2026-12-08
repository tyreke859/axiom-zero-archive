exec(open('/workspace/axiom-zero/notes/cycle89/knox2.py').read())
import pandas as pd
def nearpairs(defn,R=750,T=3):
    S=G[(G['def']==defn)&(G.basin=='WP')&(G.season>=1981)]
    P={}
    for s,g in S.groupby('season'):
        g=g.reset_index(drop=True)
        for i in range(len(g)):
            for j in range(i+1,len(g)):
                d=hav(g.lat[i],g.lon[i],g.lat[j],g.lon[j]); dt=abs(g.t[i]-g.t[j])
                if d<R and dt<T: P[tuple(sorted((g.sid[i],g.sid[j])))]=(round(d),round(dt,2))
    return P
U=nearpairs('usa'); K=nearpairs('tok')
print('USA near pairs',len(U),'Tokyo',len(K),'shared',len(set(U)&set(K)))
for k in sorted(set(U)|set(K)): print(k,'USA',U.get(k),'TOK',K.get(k))
# storms TS by one agency but not other
S=G[(G.basin=='WP')&(G.season>=1981)]
u=set(S[S['def']=='usa'].sid); k=set(S[S['def']=='tok'].sid)
print('WP storms TS in USA only',len(u-k),'Tokyo only',len(k-u),'both',len(u&k))
# genesis time difference between agencies for shared
a=S[S['def']=='usa'].set_index('sid'); b=S[S['def']=='tok'].set_index('sid'); c=list(u&k)
dd=(b.loc[c,'t']-a.loc[c,'t']); print('Tokyo minus USA genesis time (d): median',dd.median(),'IQR',dd.quantile([.25,.75]).values)
