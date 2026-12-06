"""Cycle 25 (T02): how much does small-scale intensity noise shift the mean local
photon wave vector k_z seen by atoms, and does an intensity-only (CCD) model get it right?

Model: plane wave (lambda=780.24 nm) times weak random intensity noise n(x,y),
rms sigma_I, Gaussian correlation C(r)=sigma^2 exp(-r^2/l^2), imposed with FLAT phase at z=0.
Propagate exactly (angular spectrum, k_z = sqrt(k^2-kt^2)). Local k_z = d/dz arg(u).
Compare averages: uniform (atoms sample space uniformly), intensity-weighted, and
weighted by survival P ~ I^beta (Morel 2020 eq. 13 style), with the intensity-only
model dk/k = Lap_perp(A)/A / (2k^2) (A = sqrt(I), phase assumed flat).
Periodic box, no Gaussian envelope (envelope/Gouy part is separate and additive at this order).
"""
import numpy as np, sys
lam = 780.24e-9; k = 2*np.pi/lam
L = 4e-3; N = 800; dx = L/N
x = (np.arange(N)-N/2)*dx
kx = 2*np.pi*np.fft.fftfreq(N, dx)
KX, KY = np.meshgrid(kx, kx, indexing='ij'); kt2 = KX**2+KY**2
dkz = -kt2/(k+np.sqrt(k**2-kt2))   # k_z - k, numerically stable

def noise(sigma, ell, rng):
    w = rng.standard_normal((N, N))
    # filter so that correlation is exp(-r^2/ell^2): spectrum ~ exp(-kt^2 ell^2/8)
    F = np.fft.fft2(w)*np.exp(-kt2*ell**2/8)
    n = np.real(np.fft.ifft2(F)); n *= sigma/n.std()
    return n

def analyse(v0, z):
    V = np.fft.fft2(v0)*np.exp(1j*dkz*z)
    v = np.fft.ifft2(V); dv = np.fft.ifft2(1j*dkz*V)
    dk = np.imag(dv/v)/k                     # true local (k_z-k)/k
    I = np.abs(v)**2; A = np.sqrt(I)
    lapA = np.real(np.fft.ifft2(-kt2*np.fft.fft2(A)))
    dk_model = lapA/A/(2*k**2)               # intensity-only model, flat phase
    out = {}
    for name, wgt in [('unif', np.ones_like(I)), ('b0.05', I**0.05), ('b0.3', I**0.3), ('I', I)]:
        out[name] = (np.sum(wgt*dk)/np.sum(wgt), np.sum(wgt*dk_model)/np.sum(wgt))
    return out

if __name__ == '__main__':
    ell = 50e-6
    zs = [0, 0.5e-3, 1e-3, 2e-3, 5e-3, 2e-2, 0.1, 1.0, 2.7]
    for sigma in [0.02, 0.04]:          # rms INTENSITY noise
        print(f"\n== sigma_I={sigma}, ell={ell*1e6:.0f} um; entries: true / intensity-only model, units 1e-11 (relative dk/k) ==")
        res = {z: {key: [] for key in ['unif','b0.05','b0.3','I']} for z in zs}
        for seed in range(6):
            rng = np.random.default_rng(seed)
            n = noise(sigma, ell, rng)
            v0 = np.sqrt(1+n).astype(complex)
            for z in zs:
                o = analyse(v0, z)
                for key in o: res[z][key].append(o[key])
        print(f"{'z[m]':>8} " + " ".join(f"{key:>22}" for key in ['unif','b0.05','b0.3','I']))
        for z in zs:
            row = []
            for key in ['unif','b0.05','b0.3','I']:
                a = np.array(res[z][key])*1e11
                row.append(f"{a[:,0].mean():8.1f}/{a[:,1].mean():8.1f}±{a[:,0].std():4.1f}")
            print(f"{z:8.4f} " + " ".join(f"{r:>22}" for r in row))
    # analytic scale for Gaussian-correlated amplitude noise: <|grad A|^2>/A^2 = 4 sA^2/ell^2 (2D), sA = sigma_I/2
    for sigma in [0.02, 0.04]:
        sA = sigma/2
        print(f"analytic unif intensity-only scale sigma_I={sigma}: <|gradA|^2/A^2>/(2k^2) = {4*sA**2/ell**2/(2*k**2)*1e11:.1f} e-11")
