
exec(open('/workspace/axiom-zero/notes/cycle147/geom.py').read().split("for vs in")[0].replace("print(base[['ml'","_=(base[['ml'"))
import numpy as np
def show(lab,p,vs,out='red'):
    r,ll,N=fit(p,vs,out); print(lab,'n',N,'ll %.1f'%ll,{k:('%+.3f'%v[0],'z%+.2f'%v[1]) for k,v in r.items()})
base['kpu']=base.kpmax.fillna(base.kp).astype(float)
base['bnd']=66.0-2.0*base.kpu
base['E']=base.mlu-base.bnd   # >0: observer poleward of rough equatorward oval edge
print('E quantiles',np.nanpercentile(base.E,[10,25,50,75,90]).round(1))
b=base[base.E.notna()].copy()
b['Ec']=(b.E-b.E.mean())/b.E.std(); b['ml_E']=b.ml*b.Ec
show('ml + ml*E (std)',b,['ml','ml_E'])
b['kc']=(b.kpu-b.kpu.mean())/b.kpu.std(); b['ml_k']=b.ml*b.kc
show('ml + ml*kp (std)',b,['ml','ml_k'])
b['Sp_E']=b.S_pole*b.Ec; show('S_pole + S_pole*E',b,['S_pole','Sp_E'])
q=np.nanpercentile(b.E,[33.3,66.7])
for lab,m in [('E low (far equatorward)',b.E<q[0]),('E mid',(b.E>=q[0])&(b.E<q[1])),('E high (under oval)',b.E>=q[1])]:
    s=b[m]; show(lab+' red-rate %.2f'%s.red.mean(),s,['ml'])
for lab,m in [('kp<5',b.kpu<5),('5<=kp<7',(b.kpu>=5)&(b.kpu<7)),('kp>=7',b.kpu>=7)]:
    s=b[m]; show(lab+' red-rate %.2f'%s.red.mean(),s,['ml'])
