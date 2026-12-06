import sys; sys.argv=['x','0']
exec(open('../session_yarus/pgls_small.py').read().split('# E042:')[0])
d2=d.assign(order=o_)
print('Tb non-missing:',d2.Tb.notna().sum(),'of',len(d2))
g=d2.groupby('order').agg(n=('Tb','size'),nTb=('Tb','count'),Tb_med=('Tb','median'),Tb_min=('Tb','min'),Tb_max=('Tb','max'))
print(g.sort_values('Tb_med').head(10).to_string())
a=d2[d2.order=='Afrosoricida']; print(a[['tip','M','W','Tb']].to_string())
