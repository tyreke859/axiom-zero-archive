
exec(open('/workspace/axiom-zero/notes/cycle114/run.py').read().split('# LS-1')[0].replace("print(","(lambda *a,**k:None)("))
I=np.where(ov)[0]; rng=np.random.default_rng(1142); rs=[]
for _ in range(2000):
    j=rng.choice(I,len(I)); x=[np.log10(P[j]),M[j]]
    a=ols(np.log10(NR[j]/P[j]),x)[0][2]; b=ols(np.log10(NW[j]/P[j]),x)[0][2]; rs.append(a/b)
print('post hoc FU-A ratio bootstrap median %.3f 95%% [%.3f, %.3f]; P(ratio<=0.4) %.3f'%(np.median(rs),*np.percentile(rs,[2.5,97.5]),np.mean(np.array(rs)<=0.4)))
b,e=ols(np.log10(NR/P)[ov],[np.log10(P[ov]),M[ov]]); print('residence step z %.2f'%(b[2]/e[2]))
