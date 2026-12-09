import pathlib, subprocess
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E129' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle91/entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E129 | 2026-12-08 | Cycle 91: T28/T35 — explicit Bogomolny–Keating R2 (no free parameters) reproduces the zeros' binned R2 incl. the ~2% overshoot (χ² 27.6/30 bins; registered 0.005 tolerance fails narrowly in one bin, −0.006 at 1.3); overshoot is 98% from the Hardy–Littlewood factor Φ_off, p=2 only 48% (long shot fails). Cross-basin TC co-genesis predicted enhanced, found depleted (NA–EP 0.82, SI–SP 0.80 at <3 d), concentrated at 0–1 d, ≥1,500 km, same-agency basins (post hoc lead H35.7). M≥7 global repulsion test degenerate. Correction: E128 CUE_Neff lacked s→αs |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
def row(tid): return [k for k,l in enumerate(lines) if l.startswith('| '+tid+' |')][0]
def setstat(tid,old,new,note):
    i=row(tid); l=lines[i]; assert old in l, tid
    l=l.replace(old,new,1); lines[i]=l.rstrip()[:-1].rstrip()+' '+note+' |'
setstat('T28','| active | 2026-12-07 (E108–E111; E124 cross-thread) |','| active (H28.x computed E129: full BK fits R2; H28.y/H28.z open) | 2026-12-08 (E108–E111, E129; E124, E128 cross-thread) |',
 "**Cycle 91 (E129, notes/cycle91/: prereg.md, s1.py → s1.out/s1.npz/chi2.out):** BK formula (Bogomolny arXiv:nlin/0312061 §2.2) at 16 heights, 0.1 bins: 0.9–1.0 data 1.0177 vs BK 1.0172; χ² 27.6/30 (GUE 3,679); registered |Δ|≤0.005 on [0.8,2.0) fails narrowly (bin 1.3 −0.0060, 2.7 approx se); residuals alternate (lag-1 r −0.64). Without Φ_off excess 0.0004 (98% removed); p=2 alone 48%. Correction: CUE_Neff curves (E128) omitted s→αs. Next (unordered): H28.y block-bootstrap se + locally fitted unfolding / 0.05 bins; H28.z spacings from full BK vs E108 amplitude 0.61–0.73; zeros' R2 as indirect Hardy–Littlewood check (link T10).")
setstat('T35','| active (H35.4 partly supported in E128; H35.5 designation-vs-physics and H35.6 ROCI-units alignment untested) | 2026-12-08 (E126–E128) |',
 '| active (H35.4 partly supported E128; H35.7 cross-basin 0–1 d deficit = SURVIVOR-type post-hoc lead, needs pre-registered held-out test; H35.5/H35.6 untested) | 2026-12-08 (E126–E129) |',
 "**Cycle 91 (E129, notes/cycle91/ls2.py, ls2b.py, ls2c.py, agency.out):** LS-2 predicted cross-basin co-genesis enhanced (shared forcing); found depleted: |dt|<3 d NA–EP 0.82 (P(≤) 0.001), SI–SP 0.80 (0.013), WP–NA 0.94, WP–EP 0.94, NI–WP 0.93 (season-swap null; the registered within-basin-season permutation null was degenerate, replaced before seeing counts). Post hoc ≥1,500 km by lag: NA–EP 0–1 d 0.70, 1–3 d 0.86, 3–30 d 0.95–0.98; SI–SP 0.73/0.84/0.97–1.08; NA–EP <1,500 km no deficit (1.23). Same-agency pairs (NA/EP hurdat; SI/SP jtwc_sh) strongest. H35.7: designation (absent with Tokyo-WP vs NHC and in reanalysis) vs physical (persists; compensating 3–10 d excess). Held-out: HURDAT2 NA/EP 1966–1980; also check fix-time artefact of 'first 6-h ≥34 kt'. Bears on H35.5 and E126's same-day zero.")
setstat('T33','| active | 2026-12-06 (E121) |','| active | 2026-12-08 (E121; E128, E129 long shots) |',
 "**E129 long shot (notes/cycle91/ls3.py):** declustered M≥7 ≥1,000 km/<3 d ratio 1.04 — test could not pass by construction (time permutation preserves all <3 d pairs; declustering removes close ones); uninformative. Lesson: state what a permutation null preserves before using it.")
setstat('T35.a','| open (speculation; first test done E128, premise corrected) | 2026-12-08 (E126–E128) |','| open (speculation; first test done E128, premise corrected; zeros side explained by BK in E129) | 2026-12-08 (E126–E129) |',
 "**E129:** the zeros' ~2% overshoot is reproduced by BK (arithmetic Φ_off), so the zeros' 'shell' is a known number-theoretic correction; a TC–zeros comparison remains surface resemblance.")
txt='\n'.join(lines)
st=f"**Cycle 91 status (2026-12-08 7:55 PM–{now} PST, E129):** T28 follow-up of E128's overshoot: BK fits (χ² 27.6/30) but registered tolerance fails narrowly (one bin); LS-1 (p=2 carries ≥70%) fails (48%); LS-2 (cross-basin co-genesis enhanced) fails with opposite sign → post-hoc lead H35.7 (needs held-out test); LS-3 (M≥7 global repulsion) uninformative by construction. Other threads not touched. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
assert '### E129 |' not in k
rec="""
### E129 | 2026-12-08 | T28, T35, T33, T35.a, T10, T34
- **Subject:** full Bogomolny–Keating R2 vs zeros' binned R2 (follow-up of E128 overshoot); long shots: overshoot carried by p=2 in Φ_off; cross-basin TC co-genesis (common driver); M≥7 global short-lag repulsion
- **Key findings (final):** zeros (2.0e6, t≤1.1e6) 0.1 bins data/BK: 0.9–1.0 1.0177/1.0172, 1.3–1.4 0.9348/0.9408, 1.8–1.9 1.0135/1.0126; χ² 27.6/30 (GUE 3,679; no Φ_off 10,954); residual lag-1 r −0.64; registered tolerance 0.005 fails at bin 1.3 only. Excess at 0.9–1.0: BK 0.0172, Φ_off≡1 0.0004, p=2 only 0.0084. Cross-basin |dt|<3 d (season-swap null): NA–EP 0.82 (P 0.001), SI–SP 0.80 (0.013), WP–NA 0.94, WP–EP 0.94, NI–WP 0.93; ≥1,500 km 0–1 d NA–EP 0.70, SI–SP 0.73, NI–WP 0.80, WP–NA 0.85; 14–30 d 0.98–1.08; NA–EP <1,500 km 1.23. USA_AGENCY: NA hurdat_atl, EP hurdat_epa, SI/SP jtwc_sh, NI jtwc_io, WP jtwc_wp. M≥7 declustered ≥1,000 km <3 d 1.04 (degenerate).
- **Structures:** DUALITY NULL SPEC SELECT CLUSTER (arithmetic correction explains overshoot; degenerate permutation nulls; designation-vs-physics)
- **Methods / data on box:** notes/cycle91: prereg.md (2 addenda), s1.py (BK R2: ζ via mpmath, primes ≤2e6, grid-interpolated ε²-scaled parts; s1.npz), chi2.out, ls2.py (season-swap cross-basin null), ls2b.py (distance × lag cells; ±10–40 d shift null), ls2c.py (lag profile ≥1,500 km), ls3.py (reuses cycle90/lsb.py), agency.out
- **Open / unexplained:** BK residual alternation (unfolding/binning?); full-BK spacings vs E108 amplitude; cross-basin 0–1 d deficit: designation vs physics (H35.7); whether E126's same-day zero is the same effect.
- **Related:** E128,E108,E109,E110,E111,E123,E124,E125,E043,E058,E126,E127,E121,E074,E075,E076
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E128','E108','E109','E110','E111','E123','E124','E125','E043','E058','E126','E127','E121']:
    j=k.find('### '+e+' |')
    if j>=0:
        r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
        if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
        nl=k.find('\n',r); k=k[:nl]+', E129 (added E129)'+k[nl:]
    else: print('missing',e)
K.write_text(k)
print('done', now)
