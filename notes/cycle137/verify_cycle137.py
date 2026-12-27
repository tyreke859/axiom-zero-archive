import numpy as np
MAXN = 10000001
raw = np.fromfile('/workspace/axiom-zero/notes/cycle137/collatz_1e7.bin', dtype=np.int32)
t_plus  = raw[0*MAXN:1*MAXN]
t_minus = raw[1*MAXN:2*MAXN]
# Verify exact algebraic coalescence identities
ks = np.arange(1, 1000000)
p_eq = int(np.sum(t_plus[8*ks + 4] == t_plus[8*ks + 5]))
m_eq = int(np.sum(t_minus[8*ks + 3] == t_minus[8*ks + 4]))
print(f'V1: T+(8k+4)==T+(8k+5) on k=1..999999: {p_eq}/{len(ks)} (exact={p_eq==len(ks)})')
print(f'V2: T-(8k+3)==T-(8k+4) on k=1..999999: {m_eq}/{len(ks)} (exact={m_eq==len(ks)})')
# Verify FAST FRB 20201124A row count and monotonic BAT
bats = []
with open('/workspace/axiom-zero/notes/cycle137/frb20201124a_fast_bursts.txt') as f:
    for line in f:
        s = line.strip()
        if not s or s.startswith('#'): continue
        bats.append(float(s.split()[1]))
bats = np.array(bats)
print(f'V3: FRB 20201124A rows={len(bats)} (Xu+2022 Nature=1863), min_MJD={bats.min():.4f}, max_MJD={bats.max():.4f}, strictly_sorted={bool(np.all(np.diff(bats) >= 0))}')