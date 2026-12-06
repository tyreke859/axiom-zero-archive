"""Kolmogorov distance of significand of lognormal vs Benford.
Check Berger-Hill (JAP, uniform_jap.pdf eq. after 1.3): lnX~N(0,sig^2) => KD < (1/3)exp(-2pi^2 sig^2 (log10 e)^2) for sig>=1.
Check Dumbgen-Leuenberger 2008 Thm 6: Y=log10 X ~ N(mu,s^2), s>=1/6 => KD <= 0.75*h(floor(36 s^2)), h(m)=sqrt(m!/m^m)."""
import numpy as np, math
u = np.linspace(0,1,20001)
def F_minus_u(mu, s, K=60):
    r = np.zeros_like(u)
    for k in range(1,K+1):
        a = math.exp(-2*math.pi**2*k*k*s*s)
        if a < 1e-300: break
        r += a/(math.pi*k)*(np.sin(2*math.pi*k*(u-mu)) + math.sin(2*math.pi*k*mu))
    return r
def KD(mu,s): return float(np.max(np.abs(F_minus_u(mu,s))))
L=math.log10(math.e)
def h(m): return math.exp(0.5*(math.lgamma(m+1)-m*math.log(m)))
print('Berger-Hill check (mu=0) and sup over 200 phases:')
print(f"{'sig_ln':>6} {'s':>6} {'KD(mu=0)':>11} {'KDsup_mu':>11} {'BH bound':>11} {'mu0/BH':>7} {'sup/BH':>7}")
for sig in [0.8,1.0,1.2,1.5]:
    s=sig*L; b=math.exp(-2*math.pi**2*s*s)/3
    k0=KD(0,s); ks=max(KD(m,s) for m in np.linspace(0,1,200,endpoint=False))
    print(f"{sig:6.2f} {s:6.3f} {k0:11.4e} {ks:11.4e} {b:11.4e} {k0/b:7.3f} {ks/b:7.3f}")
print('Dumbgen-Leuenberger Thm 6 check (sup over phases):')
for s in [1/6,0.25,0.35,0.5,0.75,1.0]:
    m=int(math.floor(36*s*s)); b=0.75*h(m)
    ks=max(KD(mm,s) for mm in np.linspace(0,1,200,endpoint=False))
    print(f"s={s:.3f} m={m} KDsup={ks:.4e} bound={b:.4e} ratio={ks/b:.2e}")
print('0.75*h(36)=',0.75*h(36))
