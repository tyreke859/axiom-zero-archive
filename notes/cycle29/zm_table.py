# Cycle 29: simulate Zanette-Montemurro (2005) model with their Table I parameters for David Copperfield
# (alpha0=0.03, nu=0.85, delta=3; new-word prob alpha0*t^(nu-1); reuse weight max(n_i, delta_i), delta_i ~ Exp(mean delta))
# and compare with the real text (Gutenberg #766, same tokenizer as cycles 27-29).
import sys, numpy as np
sys.argv=[sys.argv[0],'0']; exec(open('split.py').read().split("lists = ")[0])
w = load('pg766.txt'); N = len(w); real = stats(w, "real David Copperfield")
seen=set(); V=[]; pts=[N//64,N//16,N//4,N]
for i,x in enumerate(w,1):
    seen.add(x)
    if i in pts: V.append(len(seen))
print("real Heaps V at N/64,N/16,N/4,N:", V, " exponent:", round(np.polyfit(np.log(pts),np.log(V),1)[0],3))
def zm(N, a0, nu, delta, rng, use_thr=True):
    size = 1
    while size < N: size *= 2
    tree = np.zeros(size+1)  # Fenwick
    def add(i, v):
        i += 1
        while i <= size: tree[i] += v; i += i & -i
    def find(u):  # smallest idx with prefix > u
        pos = 0; bit = size
        while bit:
            nxt = pos + bit
            if nxt <= size and tree[nxt] <= u: pos = nxt; u -= tree[nxt]
            bit >>= 1
        return pos
    cnt = []; thr = []; total = 0.0; out = np.empty(N, np.int64)
    us = rng.random(N); ps = a0*np.arange(1, N+1)**(nu-1.0)
    for t in range(N):
        if t == 0 or us[t] < ps[t]:
            k = len(cnt); cnt.append(1); d = rng.exponential(delta) if use_thr else 0.0; thr.append(d)
            wgt = max(1.0, d); add(k, wgt); total += wgt
        else:
            k = find(rng.random()*total); old = max(cnt[k], thr[k]); cnt[k] += 1; new = max(cnt[k], thr[k])
            add(k, new-old); total += new-old
        out[t] = k
    return out
for s in [1,2]:
    rng = np.random.default_rng(s)
    m = zm(N, 0.03, 0.85, 3.0, rng); o = stats(m.tolist(), f"ZM TableI seed{s}")
    seen=set(); Vm=[]
    for i,x in enumerate(m.tolist(),1):
        seen.add(x)
        if i in pts: Vm.append(len(seen))
    print("   model Heaps:", Vm)
# what alpha0 (at nu=0.85) would match real V?
a_match = V[-1]*0.85/N**0.85
print(f"alpha0 needed at nu=0.85 to match real V(N): {a_match:.3f}")
rng=np.random.default_rng(3); m=zm(N, a_match, 0.85, 3.0, rng); stats(m.tolist(), f"ZM nu=0.85 alpha0={a_match:.3f} (V-matched)")
