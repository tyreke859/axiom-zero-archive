import re, json, math, numpy as np
K=2/math.log(4/3); mu=0.5*math.log(3/4); s2=(math.log(3))**2/4
rows=[]
for f in ["modeB_s1.out","modeB_s2.out"]:
    for L in open(f):
        d=dict(re.findall(r"(\w+)=([-\d.]+)",L)); rows.append({k:float(v) for k,v in d.items()})
# pool seeds by decade
dec={}
for r in rows: dec.setdefault(int(r['d']),[]).append(r)
X=[];Y=[];W=[];V=[];
out={"K":K,"mu":mu,"step_var":s2,"RW_var_coeff":s2/abs(mu)**3,"decades":{}}
for d,rs in sorted(dec.items()):
    ln=np.mean([r['meanLn'] for r in rs]); md=np.mean([r['meanDev'] for r in rs]); se=math.sqrt(sum(r['seDev']**2 for r in rs))/len(rs)
    var=np.mean([r['var'] for r in rs]); vd=np.mean([r['varDev'] for r in rs])
    out["decades"][d]=dict(meanLn=ln,meanDev=md,seDev=se,var=var,varDev=vd,var_over_ln=var/ln, varDev_over_ln=vd/ln)
    if d>=4: X.append(ln);Y.append(md);W.append(1/se**2);V.append(vd)
X=np.array(X);Y=np.array(Y);W=np.array(W);V=np.array(V)
A=np.vstack([np.ones_like(X),X]).T
cov=np.linalg.inv(A.T@(A*W[:,None])); beta=cov@A.T@(W*Y)
chi=np.sum(W*(Y-A@beta)**2)
out["fit_dev_vs_ln"]=dict(intercept=beta[0],slope=beta[1],se_int=math.sqrt(cov[0,0]),se_slope=math.sqrt(cov[1,1]),chi2=chi,dof=len(X)-2,
  implied_coeff=K+beta[1])
c0=np.sum(W*Y)/np.sum(W); out["const_offset_fit"]=dict(C=c0,se=math.sqrt(1/np.sum(W)),chi2=float(np.sum(W*(Y-c0)**2)),dof=len(X)-1)
# variance slope (unweighted OLS of varDev on ln)
b=np.polyfit(X,V,1); out["var_fit"]=dict(slope=b[0],intercept=b[1])
print(json.dumps(out,indent=1))
json.dump(out,open("analysis.json","w"),indent=1)
