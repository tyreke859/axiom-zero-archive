import pathlib, subprocess
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +%-I:%M'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E124' not in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle86/entry.md').read_text().replace('END_TIME',now)
idx="| E124 | 2026-12-07 | Cycle 86: T34 — survivor H34.3 supported: prime sum over p^m ≤ 100 reproduces the zeros' Haar curve at 10–200 t to 1–4% (×1.03 frequency control fails), crossover fixed in t at 3 thresholds; primes ≤ 10 give 55–63% of pointwise S variance at zeros. Long shots: H34.4 (E110 trend = units) fails; ψ dual in log x shows same structure (slope −0.87, min 1.04 u) but the shared 1.15 ratio is near-coincidence; Census-region boundary elasticity does not explain steep places Zipf; H34.5 test ill-posed (inconclusive) | T34, T28, T10, T29 |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
def upd(tid,old_date,new_date,note):
    i=[k for k,l in enumerate(lines) if l.startswith('| '+tid+' |')][0]
    l=lines[i]
    if old_date and old_date in l: l=l.replace(old_date,new_date,1)
    lines[i]=l.rstrip()
    if lines[i].endswith('|'): lines[i]=lines[i][:-1].rstrip()+' '+note+' |'
    else: lines[i]+=' '+note
upd('T34','| 2026-12-06 (E122–E123) |','| 2026-12-07 (E122–E124) |',"**Cycle 86 (E124, notes/cycle86/):** SURVIVOR followed up: H34.3 supported (prime sum p^m ≤ 100 at zeros reproduces Haar F at 10–200 t within 1–4%; first min 20.75–20.89 t; ×1.03 frequency control fails); s*_t constant at thresholds −0.25/−0.40/−0.55 (cv ≤ 0.8%, window 1 7–10% low, unexplained). H34.4 fails (E110 trend persists with t-unit blocks, Spearman +0.89). ψ dual (sieve.c → theta.txt, u 2–23): same bounded-sum structure, first min 1.04 u = explicit formula; shared 1.15 ratio = near-coincidence (two-tone family). H34.5 test ill-posed (subtracting M breaks rigidity): needs rigidity-preserving design (e.g. GUE + synthetic prime sum vs GUE). Next, unordered: redesign H34.5; window-1 s* offset; derive the ~75%→56% spacing-variance share of primes ≤ 100; 'units' speculation in a case with unknown mechanism.")
upd('T28','| 2026-12-01 (E108–E111) |','| 2026-12-07 (E108–E111; E124 cross-thread) |',"**E124 (cross-thread, T34):** E110 height trend is not a units effect (t-unit blocks: Spearman +0.89 unchanged); prime-sum removal test ill-posed; primes ≤ 100 track ~75% (t 4.4e4) → ~56% (t 1e6) of nn-spacing variance (not derived).")
upd('T29','| 2026-12-03 (E112–E113) |','| 2026-12-07 (E112–E113; E124 long shot) |',"**E124 long shot (notes/cycle86/ls3.py):** boundary-elasticity via Census regions not supported: places Hill ζ above 100k NE+MW 1.35±0.15 vs S+W 1.44±0.09 (diff −0.09; sign flips with cutoff +0.28 at 50k, −0.32 at 200k); UA no regional difference. Proxy crude; non-detection ≠ absence. New H29.5: suburban fragmentation (places ≥50k per MSA; largest-place-per-MSA Zipf).")
upd('T10','',"","**E124 link:** ψ(e^u) residual in log x (own sieve to 9.7e9, notes/cycle86/sieve.c, theta.txt) matches explicit-formula Haar curve (<3%); dual of T28 structure. Next steps unchanged.")
txt='\n'.join(lines)
st=f"**Cycle 86 status (2026-12-07 8:01–{now} AM PST, E124):** T34 survivor (H34.3) followed up and supported; long shots H34.4 (fail), ψ dual (structure yes, ratio coincidence), boundary elasticity for T29 (not supported, crude proxy), H34.5 (ill-posed, inconclusive). T28/T29/T10 rows got cross-thread notes; their own next steps unchanged. No obligation to continue T34.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
rec="""
### E124 | 2026-12-07 | T34, T28, T10, T29
- **Subject:** survivor follow-up H34.3 (prime sum vs zeros' Haar curve; threshold robustness of t-unit crossover); long shots: H34.4 t-unit blocks for E110 trend; ψ residual in log x (explicit-formula dual); Census-region boundary elasticity vs places Zipf; H34.5 small-prime removal
- **Key findings (final):** s*_t windows 2–12: 4.357/5.703/6.589 at thresholds −0.25/−0.40/−0.55 (cv ≤ 0.008; window 1 low 3.93/5.41/6.45); zeros' first Haar min 20.75 (t 4.4e4), 20.87 (t 1.1e6) t-units; M_100 / zeros F over 10–200 t 0.99–1.04, ×1.03 frequencies detrended corr 0.25–0.40; corr²(δ, M_X) 0.634/0.555 (X 10), 0.872/0.800 (100), 0.949/0.934 (1e4); E110 s²@~1000 with t-unit blocks Spearman +0.89 (unchanged); ψ dual: E2 sd 0.215, Haar slope −0.87, minima 1.042, 1.845, 2.573 u (explicit formula 1.043, 1.854, 2.570), primes/formula F ≈1.00 after √2 bug fix; min/null ratio 1.15 (zeros side) vs 1.18 (primes side) explained by two-tone family (0.89–1.17 for freq ratio 1.3–1.5); places Hill ζ ≥100k NE+MW 1.351±0.154 (n 77) vs S+W 1.437±0.092 (n 245); UA regional diffs |d| ≤ 0.08; H34.5 removal inflates ratio 3–28× (ill-posed); var(nn spacing) 0.16 → 0.04 after removing M_100 at t 4.4e4.
- **Structures:** SCALE UNITS DUALITY QUASIPERIODIC NULL
- **Methods / data on box:** notes/cycle86: prereg.md, sv.py (importable: haarF, primepowers, zeros windows), sv2b.py, sv3.py, ls1.py, sieve.c (segmented sieve; θ at grid e^u) → theta.txt (u 2–23 step 0.001), ls2.py, ls2b.py (closed-form Haar for sinusoid sums; two-tone family), ls3.py (regional Hill), h345.py, h345_x10.py
- **Open / unexplained:** window-1 s* offset; E110 height trend driver (H34.5 needs rigidity-preserving design); derivation of the small-prime share of spacing variance; H29.5 suburban fragmentation.
- **Related:** E123,E122,E109,E110,E111,E043,E058,E112,E113; same thread: E122,E123
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E123','E122','E109','E110','E111','E043','E058','E112','E113']:
    j=k.find('### '+e+' |')
    if j>=0:
        r=k.find('- **Related:**',j); nl=k.find('\n',r); k=k[:nl]+', E124 (added E124)'+k[nl:]
    else: print('missing',e)
K.write_text(k); print('ok',now)
