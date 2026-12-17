
exec(open('/workspace/axiom-zero/notes/cycle115/lsi.py').read().split('for nm,fn in')[0].replace("print(","(lambda *a,**k:None)("))
from scipy import stats
rnf=lambda v,c: v['45'][c]-v['12'][c]
rows=[]
for y in yrs:
    bw,kw,*_=parts(y,nf); br,kr,*_=parts(y,rnf); rows.append((int(y),kw-bw,kr-br,(kw-bw)-(kr-br)))
R=np.array(rows); np.save(D+'cycle115/diff_series.npy',R)
print('post hoc diff series (d_work_nf - d_res_nf):',' '.join('%d:%.3f'%(a,b) for a,b in zip(R[::4,0],R[::4,3])))
print('mean %.4f sd %.4f min %.4f max %.4f; Spearman(year,diff) %.3f P %.2g; sd of common d_res_nf %.4f'%(R[:,3].mean(),R[:,3].std(),R[:,3].min(),R[:,3].max(),*stats.spearmanr(R[:,0],R[:,3]),R[:,2].std()))
print('2009 %.4f 2023 %.4f'%(R[R[:,0]==2009,3][0],R[R[:,0]==2023,3][0]))
