import sys; sys.argv=['x','none']
exec(open('/workspace/axiom-zero/notes/cycle101/s1.py').read())
import collections
for lab,pat in [('1975-1999','old_*.csv'),('2000-2025','glob_*.csv')]:
    E=load(pat); I,J,dt,d=pairs(E,16); cr=E['net'][I]!=E['net'][J]
    s=cr&(d<50)
    for k in np.where(s)[0]: print(lab,'NEAR cross',E['id'][I[k]],E['net'][I[k]],E['m'][I[k]],E['net'][J[k]],E['m'][J[k]],f'dt {dt[k]:.1f} d {d[k]:.1f}')
    sh=cr&(d>=100)&(d<200)
    ak=sh&((E['net'][I]=='ak')|(E['net'][J]=='ak'))
    print(lab,'shell',sh.sum(),'ak-involved',ak.sum(),'ak-involved d bins 100-200/10:',list(np.histogram(d[ak],bins=np.arange(100,210,10))[0]),' non-ak:',list(np.histogram(d[sh&~ak],bins=np.arange(100,210,10))[0]))
    print('  ak-involved lat range',np.round(np.percentile(E['la'][I][ak],[0,50,100]),1) if ak.any() else '-', ' median dt shell',np.round(np.median(dt[sh]),1))
