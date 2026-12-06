import sys; sys.argv=['x','0']
exec(open('../session_yarus/pgls_small.py').read().split('# E042:')[0])
vc0=full.order.value_counts(); small=[g for g,c in vc0.items() if 3<=c<15]  # groups fixed from the full set (like-for-like with E042 main fit)
full2=full[full.Tb.notna()].copy(); setup(full2); o_=d.order.values
vc=pd.Series(o_).value_counts(); print('Tb subset n',n,'small orders',{g:int(vc.get(g,0)) for g in small})
xc=x-x.mean(); Dm=pd.get_dummies(pd.Series(o_),drop_first=True).values.astype(float); sm=np.isin(o_,small).astype(float)
tb=d.Tb.values-d.Tb.mean(); V=vcv2(trees[0])
for nm,X in [('no Tb',np.column_stack([np.ones(n),xc,Dm,sm*xc])),('with Tb',np.column_stack([np.ones(n),xc,Dm,tb,sm*xc]))]:
    op=minimize_scalar(lambda l:-reml(l,V,X,y)[0],bounds=(0,1),method='bounded'); _,b,se=reml(op.x,V,X,y)
    print(f"{nm:8s} lam={op.x:.3f} big slope {b[1]:.4f}±{se[1]:.4f} small diff {b[-1]:+.4f}±{se[-1]:.4f} z={b[-1]/se[-1]:+.2f}"+(f"  Tb coef {b[-2]:.4f}±{se[-2]:.4f}/°C" if nm=='with Tb' else ''))
