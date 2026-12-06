import sys; sys.argv=['x','0']
exec(open('../session_yarus/pgls_small.py').read().split('# E042:')[0])
vc=pd.Series(o_).value_counts(); small=[g for g,c in vc.items() if 3<=c<15]
xc=x-x.mean(); Dm=pd.get_dummies(pd.Series(o_),drop_first=True).values.astype(float); V=vcv2(trees[0])
print({g:int(vc[g]) for g in small})
for drop in [None]+small:
    s=[g for g in small if g!=drop]; sm=np.isin(o_,s).astype(float)
    X=np.column_stack([np.ones(n),xc,Dm,sm*xc])
    op=minimize_scalar(lambda l:-reml(l,V,X,y)[0],bounds=(0,1),method='bounded'); _,b,se=reml(op.x,V,X,y)
    print(f"drop {str(drop):18s} small diff {b[-1]:+.4f}±{se[-1]:.4f}  z={b[-1]/se[-1]:+.2f}")
