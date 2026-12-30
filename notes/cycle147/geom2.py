
exec(open('/workspace/axiom-zero/notes/cycle147/geom.py').read().split("for vs in")[0].replace("print(base[['ml'","_=(base[['ml'"))
def show(lab,p,vs,out='red'):
    r,ll,N=fit(p,vs,out); print(lab,'n',N,'ll %.1f'%ll,{k:('%+.3f'%v[0],'z%+.2f'%v[1]) for k,v in r.items()})
base['S_e']=KS(15,(pole_az+90)%360); base['S_w']=KS(15,(pole_az+270)%360)
show('placebo east vs west',base,['S_e','S_w'])
show('pole vs east',base,['S_pole','S_e'])
show('pole vs west',base,['S_pole','S_w'])
for lab,m in [('|mlat|<55',base.mlu<55),('55-60',(base.mlu>=55)&(base.mlu<60)),('>=60',base.mlu>=60)]:
    show('pole vs eq '+lab,base[m],['S_pole','S_eq'])
show('image only pole vs eq',base[base.image==True],['S_pole','S_eq'])
show('no image pole vs eq',base[base.image==False],['S_pole','S_eq'])
# target altitude sensitivity
for ta in [5,30,50]:
    base['Sp']=KS(ta,pole_az); base['Se']=KS(ta,(pole_az+180)%360)
    show(f'pole vs eq at alt {ta}',base,['Sp','Se'])
