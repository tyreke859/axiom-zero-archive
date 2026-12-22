import numpy as np
from math import log, gcd

def sieve(n):
    s = np.ones(n + 1, dtype=bool)
    s[:2] = False
    for i in range(2, int(n**0.5) + 1):
        if s[i]:
            s[i*i::i] = False
    return np.flatnonzero(s)

print("Sieving primes up to 9e7...")
primes = sieve(90_000_000)
print(f"N_primes = {len(primes):,}, max = {primes[-1]:,}")
gaps = np.diff(primes)

def analyze_modq(p_arr, q):
    # filter p > q so all p are coprime to q
    mask = p_arr > q
    p = p_arr[mask]
    r = p % q
    cop = [a for a in range(1, q) if gcd(a, q) == 1]
    idx = {a: i for i, a in enumerate(cop)}
    m = len(cop)
    r_idx = np.array([idx[int(x)] for x in r], dtype=np.int32)
    # vectorized bincount
    pairs = r_idx[:-1] * m + r_idx[1:]
    M = np.bincount(pairs, minlength=m*m).reshape(m, m).astype(np.float64)
    N = M.sum()
    # KL_EP and chi2
    kl = 0.0
    chi2 = 0.0
    df = m * (m - 1) // 2
    for i in range(m):
        for j in range(i + 1, m):
            a, b = M[i, j], M[j, i]
            if a + b > 0:
                chi2 += (a - b)**2 / (a + b)
            if a > 0 and b > 0:
                kl += (a / N) * log(a / b) + (b / N) * log(b / a)
    return cop, M, N, kl, chi2, df

print("\n=== 1. Mod-q Entropy Production Spectrum (p <= 9e7) ===")
print(f"{'q':>3} {'phi':>3} {'KL_EP':>12} {'chi2':>14} {'df':>4} {'chi2/df':>12}")
results_q = {}
for q in [5, 7, 8, 9, 10, 12, 14, 15, 18, 24, 30]:
    cop, M, N, kl, chi2, df = analyze_modq(primes, q)
    results_q[q] = (cop, M, N, kl, chi2, df)
    print(f"{q:>3} {len(cop):>3} {kl:12.6e} {chi2:14.1f} {df:>4} {chi2/df:12.1f}")

print(f"\nRatio KL_EP(12) / KL_EP(8) = {results_q[12][3] / results_q[8][3]:.2f}x")

# 2. Detailed q=8 height windows (test P-LS1a reversal!)
print("\n=== 2. q=8 Height-Window Winding Current J(a -> a+2 mod 8) ===")
windows = [
    (10, 300),
    (10, 1000),
    (1000, 10_000),
    (10_000, 100_000),
    (100_000, 1_000_000),
    (1_000_000, 10_000_000),
    (10_000_000, 90_000_000),
]
print(f"{'Window':>22} {'N_trans':>10} {'J_tot':>10} {'z_tot':>9} {'J(1->3)':>9} {'J(3->5)':>9} {'J(5->7)':>9} {'J(7->1)':>9} {'g=2':>8} {'g=6':>8}")
for lo, hi in windows:
    sub = primes[(primes >= lo) & (primes <= hi)]
    cop, M, N, kl, chi2, df = analyze_modq(sub, 8)
    # cop = [1, 3, 5, 7] -> indices 0,1,2,3
    edges = [(0,1), (1,2), (2,3), (3,0)]
    Js = [M[i,j] - M[j,i] for i,j in edges]
    S = sum(M[i,j] + M[j,i] for i,j in edges)
    J_tot = sum(Js)
    z_tot = J_tot / np.sqrt(S) if S > 0 else 0.0
    gs = np.diff(sub)
    n_g2 = int(np.sum(gs == 2))
    n_g6 = int(np.sum(gs == 6))
    print(f"[{lo:>9,},{hi:>10,}] {int(N):>10,} {int(J_tot):>+10,} {z_tot:>+9.2f} {int(Js[0]):>+9,} {int(Js[1]):>+9,} {int(Js[2]):>+9,} {int(Js[3]):>+9,} {n_g2:>8,} {n_g6:>8,}")

# Fine scan of q=8 cumulative crossover
print("\n=== 2b. q=8 Fine Window Scan (crossover p*) ===")
edges_log = np.logspace(1.5, 7.95, 16)
for a, b in zip(edges_log[:-1], edges_log[1:]):
    sub = primes[(primes >= a) & (primes <= b)]
    if len(sub) < 10: continue
    gs = np.diff(sub)
    n2 = np.sum(gs % 8 == 2)
    n6 = np.sum(gs % 8 == 6)
    z = (n2 - n6) / np.sqrt(n2 + n6) if (n2 + n6) > 0 else 0.0
    print(f"[{a:>10.0f}, {b:>10.0f}] n={len(gs):>8,}  g=2(8):{n2:>8,}  g=6(8):{n6:>8,}  diff={n2-n6:>+8,}  z={z:>+7.2f}")

# 3. q=12 height windows (test P-LS1b no-reversal)
print("\n=== 3. q=12 Height-Window Winding Current ===")
for lo, hi in windows[1:]:
    sub = primes[(primes >= lo) & (primes <= hi)]
    cop, M, N, kl, chi2, df = analyze_modq(sub, 12)
    # cop = [1, 5, 7, 11] -> forward cycle 0->1->2->3->0
    edges = [(0,1), (1,2), (2,3), (3,0)]
    Js = [M[i,j] - M[j,i] for i,j in edges]
    S = sum(M[i,j] + M[j,i] for i,j in edges)
    J_tot = sum(Js)
    z_tot = J_tot / np.sqrt(S) if S > 0 else 0.0
    print(f"[{lo:>9,},{hi:>10,}] N={int(N):>9,} J_tot={int(J_tot):>+10,} z={z_tot:>+8.2f} KL={kl:.3e} edges={[int(x) for x in Js]}")

# 4. Renewal Gap-Projection Null vs Observed for q=8, 10, 12 (P-LS1c)
print("\n=== 4. Renewal (Independent Empirical Gaps) vs Observed KL_EP (p in [10^6, 9e7]) ===")
sub = primes[primes >= 1_000_000]
gs = np.diff(sub)
# For q=8: check if edge currents are equal (symmetry) and if KL_EP matches pure P(g mod 8)
cop8, M8, N8, kl8, chi2_8, _ = analyze_modq(sub, 8)
p_gmod8 = np.array([np.mean(gs % 8 == r) for r in [0, 2, 4, 6]])
# Renewal transition matrix on {1,3,5,7}: M_ren[i, (i+k)%4] = (N8/4) * p_gmod8[k]
M8_ren = np.zeros((4, 4))
for i in range(4):
    for k in range(4):
        M8_ren[i, (i+k)%4] = (N8 / 4.0) * p_gmod8[k]
kl8_ren = sum((M8_ren[i,j]/N8)*log(M8_ren[i,j]/M8_ren[j,i]) for i in range(4) for j in range(4) if i!=j and M8_ren[i,j]>0 and M8_ren[j,i]>0)
# Check diagonal (same residue, g=0 mod 8) and anti-diagonal (g=4 mod 8)
print(f"q=8:  obs KL_EP = {kl8:.6e},  renewal KL_EP = {kl8_ren:.6e},  ratio = {kl8/kl8_ren:.4f}")
print(f"      obs diag frac (r->r) = {np.trace(M8)/N8:.6f} vs renewal P(g=0 mod 8) = {p_gmod8[0]:.6f}")
print(f"      obs edge currents (1->3,3->5,5->7,7->1) = {[int(M8[i,(i+1)%4]-M8[(i+1)%4,i]) for i in range(4)]}")
print(f"      renewal edge current each = {(N8/4)*(p_gmod8[1]-p_gmod8[3]):+.1f}")

# Now test q=10 and q=12 against a conditional-coprime renewal model:
# From state a in Z/qZ*, draw g from empirical P(g) RESTRICTED to gcd(a+g, q) == 1!
for q in [5, 7, 10, 12]:
    cop, M, N, kl, chi2, _ = analyze_modq(sub, q)
    m = len(cop)
    # empirical P(g mod q)
    pg = np.bincount(gs % q, minlength=q).astype(np.float64) / len(gs)
    # build conditional-coprime Markov transition matrix T[i,j] proportional to pg[(cop[j]-cop[i])%q]
    T = np.zeros((m, m))
    for i, a in enumerate(cop):
        for j, b in enumerate(cop):
            T[i, j] = pg[(b - a) % q]
        T[i] /= T[i].sum()
    # stationary dist pi of T
    vals, vecs = np.linalg.eig(T.T)
    idx_1 = np.argmin(np.abs(vals - 1.0))
    pi = np.real(vecs[:, idx_1])
    pi /= pi.sum()
    P_ren = pi[:, None] * T
    kl_ren = sum(P_ren[i,j] * log(P_ren[i,j] / P_ren[j,i]) for i in range(m) for j in range(m) if i!=j and P_ren[i,j]>0 and P_ren[j,i]>0)
    # Also compute exact 1-step-per-edge current correlation between M_obs and N*P_ren
    j_obs = np.array([M[i,j] - M[j,i] for i in range(m) for j in range(i+1, m)])
    j_ren = np.array([N*(P_ren[i,j] - P_ren[j,i]) for i in range(m) for j in range(i+1, m)])
    corr = np.corrcoef(j_obs, j_ren)[0,1] if len(j_obs) > 1 else 1.0
    print(f"q={q:>2}: obs KL_EP = {kl:.6e},  cond-renewal KL_EP = {kl_ren:.6e},  ratio = {kl/kl_ren:.4f},  edge-J corr = {corr:.5f}")
    if q == 10:
        for i in range(m):
            for j in range(i+1, m):
                print(f"      {cop[i]}->{cop[j]}: obs J = {M[i,j]-M[j,i]:+10.0f}  vs  cond-ren J = {N*(P_ren[i,j]-P_ren[j,i]):+10.0f}")
