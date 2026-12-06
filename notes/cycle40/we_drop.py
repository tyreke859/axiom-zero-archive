
import numpy as np
exec(open('we_area.py').read().split("c1=24")[0])
for lab,f in [('13mo',sm13),('g12',lambda x:gauss(x,12))]:
    CA=cyc(tA,f(xA),12,25); CS=cyc(tS,f(xS),12,25)
    for nm,C in [('AREA',CA),('SN',CS)]:
        A=np.array([c[1] for c in C]); T=np.array([c[2]['peak'] for c in C]); cy=np.array([c[0] for c in C])
        keep=~np.isin(cy,[16,21]); loo=[np.corrcoef(np.delete(T,i),np.delete(A,i))[0,1] for i in range(14)]
        print(lab,nm,'all %.2f  drop16,21 %.2f  LOO range [%.2f,%.2f] most influential cycle %d'%(np.corrcoef(T,A)[0,1],np.corrcoef(T[keep],A[keep])[0,1],min(loo),max(loo),cy[np.argmax(np.abs(np.array(loo)-np.corrcoef(T,A)[0,1]))]))
    print('  area T:',' '.join(f"{c[0]}:{c[2]['peak']:.1f}" for c in CA)); print('  SN   T:',' '.join(f"{c[0]}:{c[2]['peak']:.1f}" for c in CS))
