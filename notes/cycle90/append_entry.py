import pathlib, subprocess
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E128' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle90/entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E128 | 2026-12-08 | Cycle 90: T35/T35.a — H35.4 with size at the time passes 2 of 3 regions (NA+EP, SH; not WP); within 2 ROCI of a live storm almost no genesis (0.05) but depletion reaches 2–4 ROCI (0.63), so 'outer circulation only' fails. Long shots fail: liquid packing (busy-season shell lower, 1.11 vs 1.27), M≥7 remote trigger shell (1.12, P 0.25). Shape quadrant passes but exposes that real Riemann zeros overshoot R2=1 by ~2% near x≈0.95, 1.85 (GUE/CUE_Neff cannot); no height decrease detected (underpowered) |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
def row(tid): return [k for k,l in enumerate(lines) if l.startswith('| '+tid+' |')][0]
i=row('T35'); l=lines[i]
old='| active (H35.1 survivor followed up and passed in E127; new post-hoc lead H35.4/H35.5 needs a pre-registered test) | 2026-12-08 (E126–E127) |'
assert old in l
l=l.replace(old,'| active (H35.4 partly supported in E128; H35.5 designation-vs-physics and H35.6 ROCI-units alignment untested) | 2026-12-08 (E126–E128) |',1)
note=("**Cycle 90 (E128, notes/cycle90/: prereg.md, s1.py → s1.out (concurrent-ROCI split + ROCI-unit distances), lsa_prereg.py (busy/quiet seasons), lsb.py (M≥7)):** "
"H35.4 at-the-time size, region medians ~306–333 km: 750–1,500 km LARGE/SMALL WP 0.53/0.44, NA+EP 0.72/1.18, SH 0.52/1.16 → registered pass 2/3, WP reversed. ROCI units pooled: <2 ROCI 0.05, 2–4 0.63, 4–8 1.32 (S1b 'outer circulation only' fails). LS-A busy-season shell 1.11 vs quiet 1.27 (fails, opposite). "
"Next (unordered): H35.5 reanalysis vortex tracks; H35.6 pre-registered km-vs-ROCI alignment on identical pairs; WP size proxy via R34 radii; direction relative to live storm (SE shear quadrant); MJO-conditioned null for shell.")
lines[i]=l.rstrip()[:-1].rstrip()+' '+note+' |'
i=row('T35.a'); l=lines[i]
old='| open (speculation; connection thread) | 2026-12-08 (E126–E127) |'; assert old in l
l=l.replace(old,'| open (speculation; first test done E128, premise corrected) | 2026-12-08 (E126–E128) |',1)
lines[i]=l.rstrip()[:-1].rstrip()+' **Cycle 90 (E128, notes/cycle90/lsc.py, lsc2.py, lsd.py):** quadrant test passes as registered (zeros core 0.20/shell[1,2) 0.98; TC 0.43/1.25; M≥7 undeclustered core 3.10) but binned zeros R2 overshoots 1: 1.018 at x 0.9–1.0, 1.014 at 1.8–1.9 (GUE 0.996/0.994), all four height quartiles; so "zeros no overshoot" was wrong. Difference TC vs zeros is degree (25–45% vs 2%), not kind. Next: Bogomolny–Keating R2 vs binned data (H28.x under T28); shape comparison only meaningful with full binned curves. |'
i=row('T28'); lines[i]=lines[i].rstrip()[:-1].rstrip()+' **E128 cross-thread (T35.a):** real zeros R2 overshoot ~2% near x≈0.95/1.85 at t 1.7e5–1.0e6 (notes/cycle90/lsc2.out, lsd.out); CUE_Neff cannot produce R2>1; core [0,0.5) 0.1996→0.2075 with height. H28.x: Bogomolny–Keating explicit R2 should match within 0.005 on 0.8–2.0 (untested; Forrester & Mays arXiv:1506.06531 report good agreement on Odlyzko data). |'
txt='\n'.join(lines)
st=f"**Cycle 90 status (2026-12-08 11:55 AM–{now} PST, E128):** T35 survivor follow-up (H35.4 at-the-time size: registered pass 2/3, WP reversed; ROCI-unit 'outer circulation only' fails); long shots LS-A (liquid packing) fail, LS-B (M≥7 trigger shell) fail, LS-C (shape quadrant) pass-as-registered but premise corrected; post-hoc LS-D (zeros overshoot vs height) fail/underpowered. T28 got a cross-thread note. Other threads not touched. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
assert '### E128 |' not in k
rec="""
### E128 | 2026-12-08 | T35, T35.a, T28, T34, T33, T15
- **Subject:** H35.4 follow-up with earlier storm's ROCI at the concurrent fix, per-region; ROCI-unit distances; long shots: liquid packing (shell vs seasonal density), M≥7 remote trigger shell, two-number shape quadrant (zeros/TC/M≥7); post hoc zeros R2 overshoot vs height
- **Key findings (final):** region median concurrent ROCI WP 333, NA+EP 306, SH 324 km; 750–1,500 km LARGE/SMALL WP 0.53/0.44, NA+EP 0.72/1.18, SH 0.52/1.16; <750 LARGE 0.00/0.00/0.20; ROCI units pooled <2 0.05 (2 vs 44.3), 2–4 0.63 (49 vs 78.2), 4–8 1.32. Busy/quiet seasons (registered basins) shell 1.11/1.27, core 0.42/0.36, >3,000 km 1.23/1.11. M≥7 1973–2025 n 729, declustered 494: 1,000–3,000 km/<30 d 1.12 (P 0.25); undeclustered <1,000 km/<30 d 3.10. Zeros (2.0e6, t≤1.1e6) R2 [0,0.5) 0.204 (GUE 0.226), [1,2) 0.980; bins 0.9–1.0 1.0177, 1.3–1.4 0.935, 1.8–1.9 1.0135; quartiles R2[0.9,1.0) 1.0207/1.0169/1.0128/1.0206 (se≈0.0045 approx); core 0.1996→0.2075; CUE_Neff [0.9,1.0) 0.993–0.994.
- **Structures:** CLUSTER NULL SCALE UNITS SPEC (size-scaled exclusion; beyond-RMT overshoot)
- **Methods / data on box:** notes/cycle90: prereg.md, s1.py (concurrent ROCI arrays per track; ROCI-unit distance bins; reuses cycle89 ib80.csv/genesis.csv/knox2.py), lsa.py/lsa_prereg.py (season density split), lsb.py (M≥7 declustering + time-permutation Knox), lsc.py/lsc2.py (zeros R2 binned, multi-lag separations k≤7), lsd.py (height quartiles + CUE_Neff curve)
- **Open / unexplained:** WP size reversal; 2–4 ROCI depletion origin; busy-season shift of excess to >3,000 km; zeros overshoot vs Bogomolny–Keating; overshoot oscillation period ~0.9 (shorter than GUE's 1).
- **Related:** E127,E126,E108,E109,E110,E111,E123,E124,E121,E074,E075,E076,E098,E099
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E127','E126','E108','E109','E110','E111','E123','E124','E121','E074','E075','E076','E098','E099']:
    j=k.find('### '+e+' |')
    if j>=0:
        r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
        if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
        nl=k.find('\n',r); k=k[:nl]+', E128 (added E128)'+k[nl:]
    else: print('missing',e)
K.write_text(k)
print('done', now)
