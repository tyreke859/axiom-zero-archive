import pathlib, subprocess
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E127' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle89/entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E127 | 2026-12-08 | Cycle 89: T35 — survivor H35.1 passes: genesis exclusion replicates in WNP under JTWC and RSMC Tokyo (Knox ratio 0.43, 0.32 at <750 km/<3 d) and SH (0.34), with a 1,500–3,000 km excess (1.2–1.3); from the live storm's concurrent position the core ratio is 0.06–0.09 (post hoc). Long shots: deformation-radius scaling fails; 'acts on intensification' fails; W/E asymmetry passes globally but reverses in SP (motion effect). Same-day minimum already known (Schenkel 2017) |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T35 |')][0]; l=lines[i]
l=l.replace('| active (SURVIVOR — needs full follow-up) | 2026-12-07 (E126) |','| active (H35.1 survivor followed up and passed in E127; new post-hoc lead H35.4/H35.5 needs a pre-registered test) | 2026-12-08 (E126–E127) |',1)
note=("**Cycle 89 (E127, notes/cycle89/: gen.py → genesis.csv from IBTrACS since1980 ib80.csv; knox2.py engine (read CSV with keep_default_na=False — 'NA' basin bug); p1–p2, ls, ls2, ls3b, ls3c, ls4):** "
"H35.1 passes: WNP <750 km/<3 d ratio 0.43 (JTWC) / 0.32 (Tokyo), SH 0.34, NA+EP 0.40; >3,000 km no deficit; 1,500–3,000 km excess 1.2–1.3. Same-day minimum is already in the literature (Schenkel 2017, Frank 1982). "
"LS1 deformation-radius scaling fails; LS2 (acts on intensification) fails — track-start fixes show it too (0.49). LS3 direction: NH later-west/poleward suppressed, SP reversed. "
"LS4 (post hoc): distance from the earlier storm's concurrent position <750 km ratio 0.06–0.09 (WP, NA+EP, SH); 750–1,500 km 0.54/0.88/0.65. "
"Next (unordered): H35.4 core radius vs earlier storm's USA_ROCI (pre-register: large-storm 750–1,500 km ratio lower by ≥0.2); H35.5 reanalysis vortex tracks (designation vs physics: ratio ≥0.4 near live storm would mean designation); direction relative to the live storm (Ito et al.'s SE shear quadrant); MJO/BSISO-conditioned null for the 1,500–3,000 km shell; reconcile SP direction with Schenkel 2017's 66%.")
l=l.rstrip(); lines[i]=l[:-1].rstrip()+' '+note+' |'
# new connection thread row
lines.insert(i+1,"| T35.a | Cross-catalog pair-correlation shape (branch of T35, speculative): do event catalogs in the archive separate by the *shape* of their short-range pair correlation (core depth + first-shell height) rather than one ratio — TC genesis (core + shell), Riemann zeros (GUE repulsion, no overshoot), aftershocks (short-range excess)? | open (speculation; connection thread) | 2026-12-08 (E126–E127) | Resume: TC curve exists (notes/cycle89/ls4.out, p1.out); zeros pair correlation computable from cycle85/86 zeros windows; aftershock Knox from T33 (E121). First test: compute the same distance-binned ratio curve (core, shell, far) for zeros (in mean-spacing units) and aftershocks (km, days) and check whether a 2-number shape summary separates all three. Shared statistics are real; mechanism links are not claimed. |")
txt='\n'.join(lines)
st=f"**Cycle 89 status (2026-12-08 7:47 AM–{now} PST, E127):** T35 full follow-up of survivor H35.1 (passes, WNP two agencies + SH); three long shots (LS1 fail, LS2 fail, LS3 pass-as-registered but region-reversed); post-hoc LS4 (live-storm core). T35.a branch opened as a connection thread. Other threads not touched. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
assert '### E127 |' not in k
rec="""
### E127 | 2026-12-08 | T35, T35.a, T33, T15, T28, T24, T30
- **Subject:** full follow-up of survivor H35.1 (TC genesis short-range exclusion) in IBTrACS: WNP with JTWC vs RSMC Tokyo, SH, NA+EP; long shots: deformation-radius scaling, intensification-vs-seeding, direction asymmetry; post hoc distance from the live storm
- **Key findings (final):** Knox within-season permutation, <750 km/<3 d ratio: WP USA 0.43 (16 vs 37.1), Tokyo 0.32 (12 vs 37.1), SH 0.34 (10 vs 29.6), NA+EP 0.40 (24 vs 60.7); 1,500–3,000 km WP 1.25/1.27, SH 1.24; >3,000 km 1.09–1.30; same day WP Tokyo 0 vs 11.9, NA+EP 0 vs 18.0. Near-pair sets USA/Tokyo overlap 8 of 16/12. LS1 lat <13° vs ≥17° at 750–1,500: 0.82 vs 0.94 (fail). LS2 TS/TD/track-start: 0.41/0.43/0.49 (fail). LS3 <1,500 km later W/E: global 0.49/0.92; WP 0.47/0.83; NA+EP 0.30/1.23; SH 0.88/0.49; SP 1.57/0.34. LS4 concurrent-position core <750 km: WP 0.09, NA+EP 0.06, SH 0.07; 750–1,500: 0.54/0.88/0.65; 1,500–3,000: 1.43/1.32/1.46. Prior art: same-day minimum in Schenkel 2017 (corrects E126's 'not found').
- **Structures:** CLUSTER NULL SELECT SCALE SPEC (anti-clustering core + first shell; definition/agency check)
- **Methods / data on box:** notes/cycle89: ib80.csv (IBTrACS v04r01 since1980, 145 MB), gen.py → genesis.csv (defs usa/tok/td/any), knox2.py (Knox engine; groups by basin-season; cell/multi helpers), p1.py, p2.py (agency pair sets), ls.py (latitude, direction), ls2.py, ls3b.py, ls3c.py (poleward split), ls4.py (rigid track shift, concurrent-position distances); bugged_NA_missing/ (outputs before the 'NA' pandas fix)
- **Open / unexplained:** designation vs physics (H35.5); core vs storm size (H35.4); WP/SH depletion to 1,500 km vs NA+EP not; shell = interaction or common forcing (MJO); SP direction vs Schenkel's 66%.
- **Related:** E126,E114,E115,E116,E125,E121,E074,E075,E076,E123,E124,E098,E099,E069,E095
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E126','E114','E115','E116','E125','E121','E074','E075','E076','E123','E124','E098','E099','E069','E095']:
    j=k.find('### '+e+' |')
    if j>=0:
        r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
        if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
        nl=k.find('\n',r); k=k[:nl]+', E127 (added E127)'+k[nl:]
    else: print('missing',e)
K.write_text(k)
print('done', now)
