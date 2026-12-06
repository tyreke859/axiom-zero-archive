"""H5.6: first-digit MAD vs Benford for a lognormal, as a function of the
log10-scale sd s and the location phase mu mod 1.
Route A: exact Fourier (Poisson-summation) series for the density of frac(log10 X).
Route B: direct numerical integration of the normal density of Y=log10 X over
          digit intervals [k+log10 d, k+log10(d+1)) for all decades k (erf-based).
Route C: Monte Carlo (numpy RNG, seed fixed).
MAD = mean over d=1..9 of |P(d)-log10(1+1/d)| (same definition as E045/E053)."""
import numpy as np, math, json
LB = np.log10(1+1/np.arange(1,10))
ld = np.log10(np.arange(1,11))  # log10 d, d=1..10

def probs_fourier(mu, s, K=200):
    p = LB.copy()
    for k in range(1, K+1):
        a = math.exp(-2*math.pi**2*k*k*s*s)
        if a < 1e-300: break
        ph = 2*math.pi*k*(ld-mu)
        sn = np.sin(ph)
        p = p + a/(math.pi*k)*(sn[1:]-sn[:-1])
    return p

def probs_direct(mu, s):
    from math import erf, sqrt
    p = np.zeros(9)
    kmin = int(math.floor(mu-40*s))-1; kmax = int(math.ceil(mu+40*s))+1
    Phi = lambda x: 0.5*math.erfc(-(x-mu)/(s*sqrt(2)))
    for k in range(kmin, kmax+1):
        for d in range(9):
            p[d] += Phi(k+ld[d+1]) - Phi(k+ld[d])
    return p

def mad(p): return float(np.mean(np.abs(p-LB)))

out = {}
# 1. agreement of routes A and B
chk = []
for s in [0.05,0.1,0.2,0.3,0.4,0.5]:
    for mu in [0.0,0.13,0.37,0.81]:
        pa, pb = probs_fourier(mu,s), probs_direct(mu,s)
        chk.append(float(np.max(np.abs(pa-pb))))
out['max|A-B|'] = max(chk)
# 2. Monte Carlo check at s=0.25
rng = np.random.default_rng(24)
N = 10**7
for (mu,s) in [(0.3,0.25),(0.0,0.15)]:
    y = rng.normal(mu, s, N)
    m = 10**(y-np.floor(y)); d = np.floor(m).astype(int)
    pmc = np.bincount(d, minlength=10)[1:10]/N
    out[f'MC mu={mu} s={s}'] = dict(mad_mc=mad(pmc), mad_th=mad(probs_fourier(mu,s)),
        maxdiff=float(np.max(np.abs(pmc-probs_fourier(mu,s)))), se=float(np.sqrt(0.3/N)))
# 3. MAD vs s: max / mean / min over 400 phases
phases = np.linspace(0,1,400,endpoint=False)
rows=[]
for s in [0.05,0.08,0.1,0.12,0.15,0.2,0.25,0.3,0.35,0.4,0.45,0.5,0.6]:
    m = np.array([mad(probs_fourier(mu,s)) for mu in phases])
    first = math.exp(-2*math.pi**2*s*s)
    rows.append(dict(s=s, sigma_ln=s*math.log(10), mad_max=m.max(), mad_mean=m.mean(), mad_min=m.min(),
                     e1=first, ratio_max=m.max()/first, ratio_mean=m.mean()/first))
out['rows']=rows
# 4. first-harmonic prefactor: MAD ~ C(mu)*exp(-2pi^2 s^2); C from k=1 term only
def c1(mu):
    ph=2*math.pi*(ld-mu); sn=np.sin(ph)
    return float(np.mean(np.abs((sn[1:]-sn[:-1])/math.pi)))
cs=np.array([c1(mu) for mu in phases])
out['C1 max/mean/min']=[cs.max(),cs.mean(),cs.min()]
json.dump(out, open('h56.json','w'), indent=1, default=float)
print('max |FourierA - DirectB| =', out['max|A-B|'])
for k,v in out.items():
    if k.startswith('MC'): print(k, v)
print(f"{'s':>5} {'sig_ln':>6} {'MADmax':>10} {'MADmean':>10} {'MADmin':>10} {'e^-2pi2s2':>10} {'max/e1':>7} {'mean/e1':>7}")
for r in rows:
    print(f"{r['s']:5.2f} {r['sigma_ln']:6.3f} {r['mad_max']:10.3e} {r['mad_mean']:10.3e} {r['mad_min']:10.3e} {r['e1']:10.3e} {r['ratio_max']:7.4f} {r['ratio_mean']:7.4f}")
print('C1(mu) max/mean/min', out['C1 max/mean/min'])
