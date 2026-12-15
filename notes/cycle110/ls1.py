import os,sys
os.chdir('/workspace/axiom-zero/notes/cycle57')
src=open('cluster_null.py').read()
src=src.replace("N=sel.sum(); return obs/N, out.mean()/N, ((out>=obs).sum()+1)/(n+1), len(u)","N=sel.sum(); return obs/N, out.mean()/N, ((out>=obs).sum()+1)/(n+1), len(u), out.std()/N")
src=src.replace("r,mn,p,ng=cluster_null(sel,grp,k)","r,mn,p,ng,sd=cluster_null(sel,grp,k)")
src=src.replace("cluster-p={p:.3f}')","cluster-p={p:.3f} null-sd={sd:.3f} (iid=1)')")
src=src.split('# amplitude upper bound')[0]
exec(src)
