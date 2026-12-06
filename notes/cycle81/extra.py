
import sys, warnings; warnings.filterwarnings("ignore")
exec(open("/workspace/axiom-zero/notes/cycle81/annual.py").read().split("for end in")[0])
rng=np.random.default_rng(814)
end=2024; taus=np.arange(1985.5,end-4+0.6,1.0); Y,t,E,Aa=annual(end)
run("annual 1970-2024 no cov",Y,t,[],taus); run("annual 1970-2024 ENSO+AOD",Y,t,[E,Aa],taus)
# phi of residuals under the hinge model (tau 2014) vs null, 1970-2025 ENSO+AOD
Y,t,E,Aa=annual(2025)
X0=np.column_stack([np.ones_like(t),t-2000,E,Aa]); r0=[email redacted](X0,Y,rcond=None)[0]
X1=np.column_stack([X0,np.clip(t-2014.5,0,None)]); r1=[email redacted](X1,Y,rcond=None)[0]
print("lag1 autocorr null", np.corrcoef(r0[:-1],r0[1:])[0,1].round(2), "hinge", np.corrcoef(r1[:-1],r1[1:])[0,1].round(2))
