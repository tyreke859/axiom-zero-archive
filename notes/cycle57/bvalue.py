
import numpy as np
exec(open('phase.py').read().split('# Gardner')[0].replace("for lab,s,exp","for lab,s,exp in []:#"))
main=np.load('main.npy'); rng=np.random.default_rng(3)
def b(m,mc=5.5,dm=0.1): return np.log10(np.e)/(m.mean()-(mc-dm/2))
for lab,sel in [('all',np.ones(len(M),bool)),('decl',main)]:
    syz=np.abs(np.cos(E))>np.sqrt(0.5)
    m1=M[sel&syz]; m2=M[sel&~syz]
    d=b(m1)-b(m2)
    bs=[b(rng.choice(m1,len(m1)))-b(rng.choice(m2,len(m2))) for _ in range(2000)]
    print(f'{lab}: b syzygy-half {b(m1):.3f} (N={len(m1)}, M>=7 frac {(m1>=7).mean():.4f}) vs quadrature-half {b(m2):.3f} (N={len(m2)}, M>=7 frac {(m2>=7).mean():.4f}); diff {d:+.3f}, bootstrap 95% [{np.percentile(bs,2.5):+.3f},{np.percentile(bs,97.5):+.3f}]')
