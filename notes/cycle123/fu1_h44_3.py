#!/usr/bin/env python3
"""Follow-up 1 (H44.3): High-N unbinned test of exact discrete renewal transfer-operator eigenvalue."""
import subprocess, concurrent.futures, math, cmath, os, time
import numpy as np
from scipy.optimize import root

BIN = "/workspace/axiom-zero/notes/cycle121/padic_big"

def solve_exact_eigenvalue(p, a, q_up, k):
    """Solve (1 - q_up)*exp(-lam) + q_up*exp((L-1)*lam + 2*pi*i*dk) = 1 for lam = -c + i*omega."""
    L = math.log(a) / math.log(p)
    mu = (1 - q_up) * (-1.0) + q_up * (L - 1.0)
    var_dx = (1 - q_up) * (-1.0 - mu)**2 + q_up * (L - 1.0 - mu)**2
    vb = var_dx / (abs(mu)**3 * L**2)
    dk = k * L - round(k * L)
    # Gaussian initial guess: lam = -c_g + i*omega_g
    # Note: in T(x) = 1 + (1-q)T(x-1) + q*T(x+L-1), h(x) = exp((2*pi*i*k + lam)*x)
    # Let's check sign of omega: exp(i*2*pi*k*x) * exp(lam*x) where x = P + u
    # Since P increases, phase of f_hat(k) = integral T(P+u) exp(-2*pi*i*k*u) du scales as exp(lam * P) = exp((-c + i*omega)*P)
    # Wait: if h(x) = exp((2*pi*i*k + lam)*x), then for x=P+u, h(P+u) = exp(2*pi*i*k*P) * exp(lam*P) * exp((2*pi*i*k + lam)*u)
    # Since k is integer, exp(2*pi*i*k*P) = 1! So Fourier mode k at P scales as exp(lam*P) = exp(-c*P + i*omega*P).
    c_g = 2 * math.pi**2 * dk**2 * vb
    omega_g = -2 * math.pi * dk * (q_up / abs(mu))
    def F(xy):
        lam = complex(xy[0], xy[1])
        val = (1 - q_up) * cmath.exp(-lam) + q_up * cmath.exp((L - 1.0) * lam + 2j * math.pi * dk) - 1.0
        return [val.real, val.imag]
    sol = root(F, [-c_g, omega_g], tol=1e-13)
    assert sol.success, f"Root failed for p={p}, a={a}, k={k}"
    lam = complex(sol.x[0], sol.x[1])
    return -lam.real, lam.imag, c_g, omega_g, dk

JOBS = [
    # (map_id, name, p, a, q_up, stop_thresh, max_steps, Ps, ks, N)
    (1, "5-adic (6n+r)/5",  5, 6, 4/5, 5, 10000, [10, 14, 18, 22, 26, 30, 35, 40], [53, 106, 159], 2000000),
    (3, "2-adic (3n+1)/2",  2, 3, 1/2, 1, 10000, [24, 36, 48, 60, 72, 90, 110],    [53, 106, 159], 2000000),
    (4, "2-adic (3n-1)/2",  2, 3, 1/2, 17, 10000,[24, 36, 48, 60, 72, 90, 110],    [53, 106, 159], 2000000),
    (0, "3-adic (4n+-1)/3", 3, 4, 2/3, 1, 10000, [20, 40, 60, 80, 100, 130, 160],  [42, 84, 126],  2000000),
]

def run_one(args):
    mid, P, N, stop_thresh, max_steps, seed, ks = args
    cmd = [BIN, str(mid), str(P), str(N), str(stop_thresh), str(max_steps), str(seed), "none"] + [str(k) for k in ks]
    out = subprocess.check_output(cmd, text=True)
    return (mid, P, out)

t0 = time.time()
tasks = []
seed_base = 123000
for mid, name, p, a, q_up, st, ms, Ps, ks, N in JOBS:
    for P in Ps:
        seed_base += 1
        tasks.append((mid, P, N, st, ms, seed_base, ks))

print(f"Launching {len(tasks)} padic_big jobs (N=2,000,000 each)...")
results = {}
with concurrent.futures.ProcessPoolExecutor(max_workers=os.cpu_count() or 4) as ex:
    for mid, P, out in ex.map(run_one, tasks):
        results[(mid, P)] = out

with open("/workspace/axiom-zero/notes/cycle123/fu1_raw.out", "w") as f:
    for key in sorted(results):
        f.write(results[key])
print(f"Done in {time.time() - t0:.1f}s. Saved fu1_raw.out.")

# Parse results
parsed = {}
for (mid, P), out in results.items():
    harms = {}
    meta = {}
    for line in out.splitlines():
        if line.startswith("META "):
            for tok in line.split()[1:]:
                k, v = tok.split("=")
                meta[k] = float(v) if '.' in v else int(v)
        elif line.startswith("HARM "):
            kv = dict(x.split("=") for x in line.split()[1:])
            harms[int(kv["k"])] = {x: float(kv[x]) for x in ("A", "C", "S", "phase", "snr")}
    parsed[(mid, P)] = (meta, harms)

print("\n=== H44.3 EXACT EIGENVALUE vs GAUSSIAN ANALYSIS ===")
for mid, name, p, a, q_up, st, ms, Ps, ks, N in JOBS:
    print(f"\n--- {name} (N={N:,}/P) ---")
    c_fits = {}
    w_fits = {}
    c_ex_map = {}
    c_g_map = {}
    for k in ks:
        c_ex, w_ex, c_g, w_g, dk = solve_exact_eigenvalue(p, a, q_up, k)
        c_ex_map[k] = c_ex
        c_g_map[k] = c_g
        # Collect points with SNR >= 5
        pts = []
        for P in Ps:
            h = parsed[(mid, P)][1][k]
            pts.append((P, h["A"], h["C"], h["S"], h["phase"], h["snr"]))
        hi = [x for x in pts if x[5] >= 5.0]
        if len(hi) < 2:
            print(f"  k={k:3d}: <2 points with SNR>=5 (max SNR={max(x[5] for x in pts):.2f})")
            continue
        P_arr = np.array([x[0] for x in hi], dtype=float)
        C_arr = np.array([x[2] for x in hi], dtype=float)
        S_arr = np.array([x[3] for x in hi], dtype=float)
        A_arr = np.array([x[1] for x in hi], dtype=float)
        snr_arr = np.array([x[5] for x in hi], dtype=float)
        z_arr = C_arr + 1j * S_arr
        # Noise sigma on C and S: since A = sqrt(C^2+S^2) and snr = A / sigma_A, wait: check padic_big snr def
        # Weight by snr^2 (inverse variance of log A is ~ 1/snr^2)
        # First fit unwrapped phase slope omega_obs!
        # Check sign convention: padic_big uses C = (2/N) sum T cos(2pi k u), S = (2/N) sum T sin(2pi k u)
        # So C + i S = (2/N) sum T exp(+2pi i k u) -> conjugate of exp(-2pi i k u), so phase drift is -w_ex or +w_ex
        phases = np.unwrap(np.angle(z_arr))
        # Weighted linear regression on phases with weights snr^2
        w_wt = snr_arr**2
        P_bar = np.sum(w_wt * P_arr) / np.sum(w_wt)
        ph_bar = np.sum(w_wt * phases) / np.sum(w_wt)
        w_obs = np.sum(w_wt * (P_arr - P_bar) * (phases - ph_bar)) / np.sum(w_wt * (P_arr - P_bar)**2)
        # SE of w_obs from residual variance or 1/snr^2
        # Phase variance ~ 1 / (2 * snr^2) or 1 / snr^2; let's compute empirical + theoretical SE
        res_ph = phases - (ph_bar + w_obs * (P_arr - P_bar))
        var_w_emp = (np.sum(w_wt * res_ph**2) / max(1, len(hi) - 2)) / np.sum(w_wt * (P_arr - P_bar)**2) if len(hi) > 2 else 0.0
        se_w = math.sqrt(max(var_w_emp, 1.0 / np.sum(w_wt * (P_arr - P_bar)**2)))

        # Phase-locked real projection using exact (or fitted) phase:
        # Rotate z_arr by exp(-i * (ph_bar + w_obs*(P - P_bar)))
        phi_hat = ph_bar + w_obs * (P_arr - P_bar)
        R_arr = np.real(z_arr * np.exp(-1j * phi_hat))
        # Also fit weighted log(R_arr) = a - c * P
        pos = R_arr > 0
        P_p, R_p, snr_p = P_arr[pos], R_arr[pos], snr_arr[pos]
        y_p = np.log(R_p)
        wt = snr_p**2
        Pm = np.sum(wt * P_p) / np.sum(wt)
        ym = np.sum(wt * y_p) / np.sum(wt)
        c_obs = -np.sum(wt * (P_p - Pm) * (y_p - ym)) / np.sum(wt * (P_p - Pm)**2)
        # SE of c_obs: both theoretical (var(log R) ~ 1/snr^2) and empirical
        res_y = y_p - (ym - c_obs * (P_p - Pm))
        se_c_th = 1.0 / math.sqrt(np.sum(wt * (P_p - Pm)**2))
        se_c_emp = math.sqrt((np.sum(wt * res_y**2) / max(1, len(P_p) - 2)) / np.sum(wt * (P_p - Pm)**2)) if len(P_p) > 2 else se_c_th
        se_c = max(se_c_th, se_c_emp)

        c_fits[k] = (c_obs, se_c, len(P_p), snr_p.min(), snr_p.max())
        w_fits[k] = (abs(w_obs), se_w, w_obs)
        z_vs_ex = (c_obs - c_ex) / se_c
        z_vs_g = (c_obs - c_g) / se_c
        print(f"  k={k:3d} (n={len(P_p)}, SNR {snr_p.min():.1f}..{snr_p.max():.1f}):")
        print(f"    c_obs={c_obs:.6f} +/- {se_c:.6f} | c_exact={c_ex:.6f} (ratio={c_obs/c_ex:.4f}, z={z_vs_ex:+.2f}) | c_gauss={c_g:.6f} (ratio={c_obs/c_g:.4f}, z={z_vs_g:+.2f})")
        print(f"    |w_obs|={abs(w_obs):.6f} +/- {se_w:.6f} (sgn={w_obs:+.5f}) | |w_exact|={abs(w_ex):.6f} (ratio={abs(w_obs)/abs(w_ex):.4f}) | |w_gauss|={abs(w_g):.6f} (ratio={abs(w_obs)/abs(w_g):.4f})")
    # Ratios
    k1 = ks[0]
    if k1 in c_fits:
        c1, s1 = c_fits[k1][0], c_fits[k1][1]
        for km in ks[1:]:
            if km in c_fits:
                cm, sm = c_fits[km][0], c_fits[km][1]
                rat = cm / c1
                se_rat = rat * math.sqrt((sm / cm)**2 + (s1 / c1)**2)
                ex_rat = c_ex_map[km] / c_ex_map[k1]
                g_rat = c_g_map[km] / c_g_map[k1]
                z_ex = (rat - ex_rat) / se_rat
                z_g = (rat - g_rat) / se_rat
                print(f"  RATIO c_{km}/c_{k1} = {rat:.4f} +/- {se_rat:.4f} | exact={ex_rat:.4f} (z={z_ex:+.2f}) | gauss={g_rat:.4f} (z={z_g:+.2f})")
