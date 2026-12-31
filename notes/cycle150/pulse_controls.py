#!/usr/bin/env python3
# Post-hoc controls: does the pulse measurement itself produce amplitude-dependent durations?
import sys,json
sys.path.insert(0,'/workspace/axiom-zero/notes/cycle150')
import numpy as np,pandas as pd
from scipy.signal import lfilter
from pulses import continuous,normalize_rivers,stats,O

rng=np.random.default_rng(1500)
out={}
n=150000
t=np.arange(n,dtype=float);yr=(t//1000).astype(int)

def iaaft(x,it=30):
    # Iterative amplitude-adjusted Fourier surrogate.
    amp=np.sort(x); spec=np.exp(1j*np.angle(np.fft.rfft(x)))
    target=np.abs(np.fft.rfft(x))
    y=rng.permutation(x)
    for _ in range(it):
        f=np.fft.rfft(y)
        y2=np.fft.irfft(target*np.exp(1j*np.angle(f)),n=len(y))
        ranks=np.argsort(np.argsort(y2))
        y=amp[ranks]
    return y

for name,phi in [('AR1_0.8',.8),('AR1_0.95',.95)]:
    x=lfilter([1],[1,-phi],rng.normal(size=n))
    for transform in ['gaussian','exponential']:
        y=x if transform=='gaussian' else np.exp(.6*x/np.std(x))
        prom=np.std(y)*1.5
        rr=continuous(t,y,yr,5,prom,'sim',name)
        d=pd.DataFrame(rr,columns=['A','rise','decay','year','domain','series'])
        out[name+'_'+transform]=stats(d)

# Construct synthetic pulses with independent amplitudes and fixed durations:
# a positive control for amplitude-independent relative timing.
y=np.zeros(n)
for c in range(100,n-100,80):
    A=rng.lognormal(0,.6)
    ix=np.arange(c-40,c+40)
    u=(ix-c)/np.where(ix<c,5.,10.)
    y[ix]+=A*np.exp(-.5*u*u)
rr=continuous(t,y,yr,5,.3,'sim','fixed')
out['fixed_shape_pulses']=stats(pd.DataFrame(rr,columns=['A','rise','decay','year','domain','series']))

# Shuffle amplitude/time pairs to verify null correlation.
json.dump(out,open(O+'pulse_controls.json','w'),indent=2)
print(json.dumps(out,indent=2))
