
import numpy as np
exec(open('hemi.py').read().split("for lab,f in")[0])
B=np.genfromtxt('catB.txt',dtype=str)
tB=np.array([int(x[:4])+(int(x[5:7])-.5)/12 for x in B[:,0]]); hN=B[:,1].astype(float); hS=B[:,2].astype(float)
for lab,f in [('13mo',sm13),('g12',lambda x:gauss(x,12))]:
    print('==',lab)
    CN=cyc(tN,f(xN),12,23); CSo=cyc(tSo,f(xSo),12,23); CT=cyc(tM,f(xM),12,23); CS=cyc(tS,f(xS),12,23)
    HN=cyc(tB,f(hN),12,23); HS=cyc(tB,f(hS),12,23)
    print(' cyc dt_area(N-S) dt_HSN(N-S)  logratio_area(N/S) logratio_HSN  |A-SN|peak  flip')
    fl=[];dd=[]
    for a,b,c,d,e,g in zip(CN,CSo,CT,CS,HN,HS):
        ra=np.log(a[1]/b[1]); rh=np.log(e[1]/g[1]); flip=np.sign(ra)!=np.sign(rh)
        fl.append(flip); dd.append(abs(c[3]-d[3]))
        print(f"  {a[0]:2d}  {a[3]-b[3]:+5.1f}  {e[3]-g[3]:+5.1f}   {ra:+.2f}  {rh:+.2f}   {abs(c[3]-d[3]):.1f}  {'FLIP' if flip else ''}")
    fl=np.array(fl);dd=np.array(dd); print(' mean |A-SN| flip %.2f (n%d) noflip %.2f (n%d)'%(dd[fl].mean(),fl.sum(),dd[~fl].mean(),(~fl).sum()))

