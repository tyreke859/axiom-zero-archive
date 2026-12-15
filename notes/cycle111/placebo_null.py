exec(open('/workspace/axiom-zero/notes/cycle111/ls.py').read().split("print('== LS1')")[0])
import time
rng=np.random.default_rng(2026)
s=S; y=fx[s]; B=base2(s)
dE,_=logit(np.column_stack([B,H(UT[s]),H(LT[s])]),y)
def gain(proxy):
    LTp=(UT[s]+proxy[s]/15)%24
    dEP,_=logit(np.column_stack([B,H(UT[s]),H(LT[s]),H(LTp)]),y); return dE-dEP
obs=gain(lon30); obs1=gain(lonland)
cell=((LAT+90)//10).astype(int)*36+((LON+180)//10).astype(int)%36
G=[]; t0=time.time()
for k in range(150):
    off=rng.uniform(-180,180,cell.max()+1); G.append(gain((LON+off[cell]+180)%360-180))
    if time.time()-t0>400: break
G=np.array(G)
print('draws',len(G),'null mean',round(G.mean(),2),'sd',round(G.std(),2),'95%',round(np.quantile(G,0.95),2))
print('observed lon30 gain',round(obs,2),'perm p',(1+np.sum(G>=obs))/(1+len(G)))
print('observed nearest-land gain',round(obs1,2),'perm p',(1+np.sum(G>=obs1))/(1+len(G)))
