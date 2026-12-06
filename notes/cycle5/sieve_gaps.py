# Segmented odd-only sieve to N; records gap histogram and maximal-gap records.
import numpy as np, sys, json, time
N = int(float(sys.argv[1])) if len(sys.argv) > 1 else 10**9
t0 = time.time()
r = int(N**0.5) + 1
small = np.ones(r + 1, bool); small[:2] = False
for i in range(2, int(r**0.5) + 1):
    if small[i]: small[i*i::i] = False
bp = np.nonzero(small)[0]; bp = bp[bp > 2]
SEG = 10**7
hist = np.zeros(2000, np.int64)
records = []  # (gap, p_start)
maxg = 0; last = 2; count = 1  # prime 2
# checkpoints for counts of gaps at x = 10^k
checkpoints = {10**k: None for k in range(4, 10) if 10**k <= N}
lo = 3
while lo <= N:
    hi = min(lo + SEG, N + 1)  # [lo, hi)
    # odd numbers lo..hi-1 ; ensure lo odd
    n = (hi - lo + 1) // 2
    seg = np.ones(n, bool)  # seg[j] -> lo+2j
    for p in bp:
        if p * p >= hi: break
        s = max(p * p, ((lo + p - 1) // p) * p)
        if s % 2 == 0: s += p
        if s >= hi: continue
        seg[(s - lo) // 2::p] = False
    ps = lo + 2 * np.nonzero(seg)[0]
    ps = ps[ps < hi]
    if len(ps):
        allp = np.concatenate(([last], ps))
        g = np.diff(allp)
        # checkpoint handling: gaps whose upper prime <= cp
        for cp in list(checkpoints):
            if checkpoints[cp] is None and lo <= cp < hi:
                k = np.searchsorted(ps, cp, side='right')
                hh = hist + np.bincount(g[:k], minlength=2000)[:2000]
                checkpoints[cp] = (hh.tolist(), int(count + k))
        hist += np.bincount(g, minlength=2000)[:2000]
        m = g.max()
        if m > maxg:
            # find all record increases in order
            for i in np.nonzero(g > maxg)[0]:
                if g[i] > maxg:
                    maxg = int(g[i]); records.append((maxg, int(allp[i])))
        last = int(ps[-1]); count += len(ps)
    lo = hi if hi % 2 == 1 else hi + 1
    if hi % 2 == 0: lo = hi + 1
    else: lo = hi
checkpoints[N] = (hist.tolist(), count)
json.dump({"N": N, "pi": count, "records": records, "checkpoints": {str(k): v for k, v in checkpoints.items()}}, open(f"gaps_{N:.0e}.json", "w"))
print("pi(N)=", count, "time", round(time.time() - t0, 1))
print("records:", records)
