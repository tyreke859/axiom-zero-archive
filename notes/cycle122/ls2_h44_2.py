#!/usr/bin/env python3
"""LS-2 (H44.2): Phase-locked real projection on E159 data + exact i.i.d. first-passage RW test."""
import math, numpy as np

def parse_out(path):
    records, cur = [], None
    with open(path) as f:
        for line in f:
            line = line.strip()
            if line.startswith("META "):
                kv = dict(x.split("=") for x in line.split()[1:])
                cur = {k: (float(v) if '.' in v else int(v)) for k, v in kv.items()}
                cur["harms"] = {}
                records.append(cur)
            elif line.startswith("HARM ") and cur is not None:
                kv = dict(x.split("=") for x in line.split()[1:])
                cur["harms"][int(kv["k"])] = {x: float(kv[x]) for x in ("A", "C", "S", "phase", "snr")}
    return records

maps = {
    0: ("3-adic (4n+-1)/3", 3, 4, 2/3, 42),
    1: ("5-adic (6n+r)/5",  5, 6, 4/5, 53),
    2: ("7-adic (8n+r)/7",  7, 8, 6/7, 102),
    3: ("2-adic (3n+1)/2",  2, 3, 1/2, 53),
    4: ("2-adic (3n-1)/2",  2, 3, 1/2, 53),
}

recs = parse_out("/workspace/axiom-zero/notes/cycle121/exp1a.out") + parse_out("/workspace/axiom-zero/notes/cycle121/exp1b.out")

print("=== PART A: Phase-locked real projection R_k(P) vs |f_hat| on E159 data ===")
for mid, (name, p, a, q_up, k_main) in maps.items():
    L = math.log(a) / math.log(p)
    mu = (1 - q_up) * (-1.0) + q_up * (L - 1.0)
    var_dx = (1 - q_up) * (-1.0 - mu)**2 + q_up * (L - 1.0 - mu)**2
    vb = var_dx / (abs(mu)**3 * L**2)
    dk_signed = k_main * L - round(k_main * L)
    dk = abs(dk_signed)
    c_th = 2 * math.pi**2 * dk**2 * vb
    # Phase drift rate per unit P: -2*pi*dk_signed*(q_up/|mu|) ? Let's check sign from data!
    sub = sorted([r for r in recs if r["map"] == mid and k_main in r["harms"]], key=lambda r: r["P"])
    if len(sub) < 3:
        continue
    # Deduplicate P (keep highest N or last)
    byP = {}
    for r in sub: byP[int(r["P"])] = r
    sub = [byP[P] for P in sorted(byP)]
    Ps = np.array([r["P"] for r in sub], dtype=float)
    As = np.array([r["harms"][k_main]["A"] for r in sub], dtype=float)
    Cs = np.array([r["harms"][k_main]["C"] for r in sub], dtype=float)
    Ss = np.array([r["harms"][k_main]["S"] for r in sub], dtype=float)
    snrs = np.array([r["harms"][k_main]["snr"] for r in sub], dtype=float)
    # Check complex f = C + i S (or C - i S); phase = atan2(S, C)
    # Fit unwrapped phase linear drift on high-SNR points (snr >= 5)
    mask_hi = snrs >= 5.0
    if mask_hi.sum() < 2:
        mask_hi = snrs >= 2.0
    z_vec = Cs + 1j * Ss
    # Theoretical phase rate: d(arg f)/dP = -2*pi*dk_signed*(q_up/|mu|) or +... check both signs
    omega_th = 2 * math.pi * dk_signed * (q_up / abs(mu))
    # Fit best sign & initial phase phi0 on high-SNR points
    best_sign, best_phi0, best_err = 1, 0.0, 1e9
    for sgn in (+1, -1):
        # rotate z_vec[mask_hi] by exp(-i * sgn * omega_th * Ps[mask_hi])
        rot = z_vec[mask_hi] * np.exp(-1j * sgn * omega_th * Ps[mask_hi])
        phi0 = np.angle(np.sum(rot))
        pred_dir = np.exp(1j * (phi0 + sgn * omega_th * Ps[mask_hi]))
        err = np.mean(np.abs(z_vec[mask_hi]/np.abs(z_vec[mask_hi]) - pred_dir)**2)
        if err < best_err:
            best_err, best_sign, best_phi0 = err, sgn, phi0
    # Phase-locked real projection R_k(P)
    R = np.real(z_vec * np.exp(-1j * (best_phi0 + best_sign * omega_th * Ps)))
    # Fit log(A) vs P and log(R) vs P on points with snr >= 3 (and R > 0)
    m_fit = (snrs >= 3.0) & (R > 0)
    if m_fit.sum() >= 2:
        c_A = -np.polyfit(Ps[m_fit], np.log(As[m_fit]), 1)[0]
        c_R = -np.polyfit(Ps[m_fit], np.log(R[m_fit]), 1)[0]
        print(f"{name:18s} k={k_main:3d} (n={m_fit.sum()}, P={int(Ps[m_fit][0])}..{int(Ps[m_fit][-1])}): c_th={c_th:.5f} | c_|f|/c_th={c_A/c_th:.4f} | c_R/c_th={c_R/c_th:.4f} | sign={best_sign:+d} phase_mse={best_err:.4f}")
        for P, A, r_val, sn in zip(Ps[m_fit], As[m_fit], R[m_fit], snrs[m_fit]):
            print(f"    P={int(P):3d} |f|={A:.4f} R={r_val:.4f} R/|f|={r_val/A:.4f} snr={sn:.1f}")

print("\n=== PART B: Exact discrete i.i.d. first-passage RW vs Gaussian c_th ===")
# For an i.i.d. RW starting at x0 = P + u (u ~ p^{-u} or uniform in [0,1)) taking steps:
# with prob 1-q_up: dx = -1; with prob q_up: dx = L - 1.
# Stop when x <= 0 (first passage). Total steps T.
# Wait: in Collatz, x_t = log_p(n_t). Going down from x0 = P + u to x <= x_stop:
# The residue u_stop = x_T in (-1, 0] is the overshoot!
# Let's compute exact characteristic function of T(u) - E[T|u] via exact discrete DP (or fast vectorized MC with N=400,000 per P)!
rng = np.random.default_rng(122)

def sim_iid_rw(p, a, q_up, k, Ps, N=250000):
    L = math.log(a) / math.log(p)
    mu = (1 - q_up) * (-1.0) + q_up * (L - 1.0)
    var_dx = (1 - q_up) * (-1.0 - mu)**2 + q_up * (L - 1.0 - mu)**2
    vb = var_dx / (abs(mu)**3 * L**2)
    dk = abs(k * L - round(k * L))
    c_th = 2 * math.pi**2 * dk**2 * vb
    # Wait: if we simulate forward RW with initial u ~ Haar on [0,1) (i.e. density proportional to p^{-u}),
    # the stopping time T(P + u) has a deterministic periodic ripple from crossing 0 at discrete step!
    # Let's measure E[ (T - (a0 + b*u)) * exp(-2*pi*i*k*u) ] directly!
    # To get high SNR at large P, use exact DP on fine grid of x? Even better:
    # Let g(x) = E[T(x)] - (x/|mu|). It satisfies the exact renewal equation:
    #   g(x) = 0 for x <= 0 (actually T(x) = 0 for x <= 0, so g(x) = -x/|mu| for x <= 0!)
    #   g(x) = (1 - q_up) * g(x - 1) + q_up * g(x + L - 1)  for x > 0!
    # WAIT A SECOND! That's a 1D LINEAR INTEGRAL/DIFFERENCE EQUATION! We can solve it to 1e-12 precision in 0.1 seconds!
    # Let's solve it on a grid of step dx = 1/M (M = 2000 bins per unit x) by direct iteration!
    M = 2048
    Pmax = int(max(Ps)) + 3
    # x_j = j / M for j = -M .. Pmax*M
    # Step down by 1 -> shift -M; step up by L-1 -> shift +round((L-1)*M)
    # Wait: L-1 < 0 for all our maps!! Because a < p? No:
    # 3-adic: a=4, p=3 -> L = log(4)/log(3) = 1.2619 -> L-1 = +0.2619 > 0!
    # So it's a two-sided RW! We can solve the exact renewal equation by iterating the contraction operator!
    # Better yet: exact Fourier-Laplace / Wiener-Hopf? Or just simulate the exact backward/forward iteration!
    # Wait: for any x > 0, T(x) = 1 + (1-q)T(x-1) + q*T(x+L-1).
    # Iterating T_{t+1}(x) = 1 + (1-q)T_t(x-1) + q*T_t(x+L-1) converges because drift mu < 0!
    # Let's also check the EXACT analytical eigenvalue of the difference operator:
    #   (1 - q) * e^{-lambda} + q * e^{(L-1)*lambda} = 1 !!
    # WHOA!! STOP EVERYTHING!!
    # Look at the homogeneous equation: h(x) = (1-q)*h(x-1) + q*h(x+L-1).
    # Substitute h(x) = e^{lambda * x} where lambda = -c + 2*pi*i*k !!
    # Then: (1-q)*e^{c - 2*pi*i*k} + q*e^{-(L-1)*c + 2*pi*i*k*(L-1)} = 1
    # Since k is an integer, e^{-2*pi*i*k} = 1, and e^{2*pi*i*k*(L-1)} = e^{2*pi*i*k*L} = e^{2*pi*i*dk_signed} !!
    # SO THE EXACT COMPLEX EIGENVALUE lambda = -c_exact + i*omega_exact SOLVES:
    #   (1 - q)*e^{c - i*omega} + q*e^{(L-1)*(-c + i*omega) + 2*pi*i*dk_signed} = 1 !!
    # Let's solve this exact transcendental equation with Newton's method!!
    dk_s = k * L - round(k * L)
    # Initial guess: lambda = -c_th - i * 2*pi*dk_s*(q_up/|mu|)
    lam = complex(-c_th, -2 * math.pi * dk_s * (q_up / abs(mu)))
    # Wait: let's solve F(z) = (1-q)*e^{-z} + q*e^{(L-1)*z + 2*pi*i*dk_s} - 1 = 0
    # where h(x) = e^{2*pi*i*k*x} * e^{z*x}, so z = -c_exact + i*omega_exact!
    for _ in range(30):
        e1 = np.exp(-lam)
        e2 = np.exp((L - 1.0) * lam + 2j * math.pi * dk_s)
        F = (1 - q_up) * e1 + q_up * e2 - 1.0
        dF = -(1 - q_up) * e1 + q_up * (L - 1.0) * e2
        lam = lam - F / dF
    c_exact = -lam.real
    omega_exact = lam.imag
    omega_gauss = -2 * math.pi * dk_s * (q_up / abs(mu))
    return c_th, c_exact, c_exact / c_th, omega_gauss, omega_exact, omega_exact / omega_gauss

for mid, (name, p, a, q_up, k_main) in maps.items():
    c_th, c_ex, ratio, og, oe, orat = sim_iid_rw(p, a, q_up, k_main, [20, 40])
    print(f"{name:18s} k={k_main:3d}: c_th={c_th:.6f} c_exact_eig={c_ex:.6f} ratio={ratio:.4f} | omega_ratio={orat:.4f}")
