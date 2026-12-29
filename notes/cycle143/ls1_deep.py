import numpy as np, json, datetime
from zoneinfo import ZoneInfo

FAREY = [(p, q) for q in range(2, 6) for p in range(1, q) if np.gcd(p, q) == 1]
EPS = 0.012

def inspect_rationals(name, seq, seed=42):
    rng = np.random.default_rng(seed)
    seq = np.asarray(seq, dtype=np.float64)
    seq = seq[np.isfinite(seq) & (seq > 0)]
    if len(seq) > 25000: seq = seq[:25000]
    r_obs = np.minimum(seq[:-1], seq[1:]) / np.maximum(seq[:-1], seq[1:])
    # big permutation null
    idx1 = rng.integers(0, len(seq), size=100000)
    idx2 = rng.integers(0, len(seq), size=100000)
    r_null = np.minimum(seq[idx1], seq[idx2]) / np.maximum(seq[idx1], seq[idx2])
    print(f"\n=== {name} (N_pairs={len(r_obs)}, frac<0.85={(r_obs<0.85).mean():.3f}) ===")
    for p, q in FAREY:
        val = p / q
        on_o = np.mean(np.abs(r_obs - val) < EPS)
        sb_o = np.mean((np.abs(r_obs - val) >= EPS) & (np.abs(r_obs - val) < 2*EPS))
        on_n = np.mean(np.abs(r_null - val) < EPS)
        sb_n = np.mean((np.abs(r_null - val) >= EPS) & (np.abs(r_null - val) < 2*EPS))
        dd = (on_o - sb_o) - (on_n - sb_n)
        if abs(dd) > 0.005 or (p, q) in [(1,2), (2,3), (3,4), (4,5)]:
            print(f"  {p}/{q} ({val:.3f}): obs(on={on_o:.4f}, sb={sb_o:.4f}, d={on_o-sb_o:+.4f}) | null(on={on_n:.4f}, sb={sb_n:.4f}, d={on_n-sb_n:+.4f}) | double_diff={dd:+.4f}")

# 1. Daisy full vs strict within-run (0.4..1.6*med, NO missed eruptions!) vs Daytime-only!
ts = np.load("/workspace/axiom-zero/notes/cycle142/geyser_Daisy.npy")
ts = np.sort(ts)
dt = np.diff(ts)
med = np.median(dt)
print(f"Daisy median dt = {med/60:.1f} min")
inspect_rationals("Daisy (0.3..2.5*med)", dt[(dt > 0.3*med) & (dt < 2.5*med)])
inspect_rationals("Daisy STRICT (0.4..1.6*med, no 2x missed)", dt[(dt > 0.4*med) & (dt < 1.6*med)])

# Check Daisy Day-only vs Night-only consecutive pairs!
tz = ZoneInfo("America/Denver")
hrs = np.array([datetime.datetime.fromtimestamp(float(t), tz=tz).hour for t in ts[:-1]])
day_mask = (hrs >= 8) & (hrs < 16) & (dt > 0.3*med) & (dt < 2.5*med)
night_mask = ((hrs >= 22) | (hrs < 4)) & (dt > 0.3*med) & (dt < 2.5*med)
inspect_rationals("Daisy DAY (0.3..2.5*med)", dt[day_mask])
inspect_rationals("Daisy NIGHT (0.3..2.5*med)", dt[night_mask])

# 2. Prime gaps
N_sieve = 350000
is_p = np.ones(N_sieve, dtype=bool); is_p[:2] = False
for i in range(2, int(N_sieve**0.5) + 1):
    if is_p[i]: is_p[i*i::i] = False
pgaps = np.diff(np.nonzero(is_p)[0])
inspect_rationals("Prime gaps (p<350k)", pgaps)

# 3. Collatz stopping times
collatz = [int(l.split()[1]) for l in open("/workspace/axiom-zero/notes/cycle8/a006577_b.txt") if len(l.split())==2 and l.split()[0].isdigit()]
inspect_rationals("Collatz stopping times", collatz)
