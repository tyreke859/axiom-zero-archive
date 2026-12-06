
exec(open('hinge_cov.py').read().split("for name,S in series.items():")[0])
S=series['MLO_thoning_1960_2025']; yy=S.index.values.astype(float); z=S.values; P=np.array([pdo[int(y)] for y in yy]); dp=P-np.polyval(np.polyfit(yy,P,1),yy)
def sl(cov):
    _,b,_=rss(design(yy,cov,1985),z); return b[1]*10,(b[1]+b[-1])*10
obs=sl(dp); d_obs=obs[1]-obs[0]; d_none=np.subtract(*sl(None)[::-1])
ds=[];rs=[]
for _ in range(5000):
    c=phase_rand(dp); a,b2=sl(c); ds.append(b2-a); rs.append(np.corrcoef(c,z-np.polyval(np.polyfit(yy,z,1),yy))[0,1])
ds=np.array(ds); rs=np.array(rs)
print('obs post-pre with PDO %.3f; without cov %.3f'%(d_obs,d_none))
print('placebo: frac post>=pre %.3f; frac diff >= obs %.4f; median diff %.3f'%(np.mean(ds>=0),np.mean(ds>=d_obs),np.median(ds)))
m=np.abs(rs)>=0.4; print('placebos with |r|>=0.4: n %d, frac post>=pre %.3f'%(m.sum(),np.mean(ds[m]>=0) if m.sum() else np.nan))

