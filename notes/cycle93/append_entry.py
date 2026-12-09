import pathlib, subprocess, shutil, re
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
shutil.copy(J,'/workspace/axiom-zero/notes/cycle93/journal.bak')
assert '### E131' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle93/entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E131 | 2026-12-09 | Cycle 93: T35 — H35.8 fails (Tokyo WP vs NHC NA/EP 1–3 d pooled 1.01). Long shot 'tropical-wave relay' fails with the opposite sign: EP genesis depleted 1–7 d AFTER an Atlantic genesis (1–3 d 0.73, P 0.002; 3–7 d 0.85) but not before (0.99/1.13); strongest for Atlantic geneses west of 85°W (0.47–0.69); replicates in both halves of 1988–2025; wave-exhaustion test fails; MJO common driver untested (new H35.9 / T35.b). Audit: E126 continuous-jitter nulls ~4% high, no verdicts flip; T25 clean. Pre-1988 EP same-day core still near-empty (1 vs 5.6) |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T35 |')][0]; l=lines[i]
cells=l.split(' | ')
# cells[2]=status, cells[3]=last touched
assert cells[3].startswith('2026-12-09 (E126–E130)'), cells[3][:60]
cells[2]='active (H35.4 partly supported E128; H35.7 weak/unresolved E130; H35.8 retired E131; H35.9 directional NA→EP suppression = SURVIVOR needing MJO-conditioned follow-up, see T35.b; H35.5/H35.6 untested)'
cells[3]='2026-12-09 (E126–E131)'
l=' | '.join(cells)
note="**Cycle 93 (E131, notes/cycle93/: prereg.md, a_audit.py, b_h358.py, c_relay.py, c2_relay.py, d_knoxera.py):** H35.8 fails (Tokyo WP vs NHC NA/EP, ≥1,500 km 1–3 d pooled 1.01). NA–EP signed lag (EP after NA): 1–3 d 0.73 (P 0.002), 3–7 d 0.85; before 0.99/1.13; both halves pass; west-of-85°W NA geneses 0.47/0.58/0.69 (1–3/3–7/7–14 d). Exhaustion (C2) fails. EP within-basin Knox pre-1988 0.66 vs post 0.40; same-day 1/5.6 vs 0/12.5. Audit: E126 jitter nulls 4% high, no flips. Next (unordered): T35.b MJO-conditioned null (need RMM data: BoM file blocked by curl and truncated by httpFetch — try NOAA PSL/IRI mirrors or python urllib with headers); JTWC/IBTrACS-definition replication of direction asymmetry; reverse WP direction tests."
lines[i]=l.rstrip()[:-1].rstrip()+' '+note+' |'
j=[k for k,l in enumerate(lines) if l.startswith('| T35.a')][0]
newrow="| T35.b | Directional cross-basin genesis coupling (branch of T35): is eastern-Pacific TC genesis suppressed for ~1–14 d after an Atlantic genesis (especially west of ~75°W), and is that a storm-driven effect or the MJO/Central-American-gyre phase sequence? | active (SURVIVOR-type post-hoc lead from E131; needs full follow-up) | 2026-12-09 (E131) | Resume: notes/cycle93/c_relay.py (signed-lag counts, on-grid season-swap null; na_gen/ep_gen from cycle92). Strongest test (H35.9): MJO-matched null — replace each EP genesis with a time from another year in the same RMM phase and ±15 d day-of-year; prediction for storm-driven: EP-after 1–7 d ratio (NA west of 75°W) stays ≤ 0.80; MJO explanation: rises to ≥ 0.95. Data: BoM RMM (rmm.74toRealtime.txt) blocked this cycle. Also: replicate with IBTrACS USA definitions; check reverse (EP storm → later NA genesis) is truly ≈1; ≥1,500 km re-tabulation to link E129/E130 1–3 d deficit. |"
lines.insert(j+1,newrow)
txt='\n'.join(lines)
st=f"**Cycle 93 status (2026-12-09 11:48 AM–{now} PST, E131):** H35.8 retired; long shot (wave relay) failed with opposite sign → new directional lead T35.b (EP genesis depleted after Atlantic genesis; MJO alternative untested); audit of resolution-mismatched nulls: E126 ~4%, T25 clean. Other threads not touched. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
shutil.copy(K,'/workspace/axiom-zero/notes/cycle93/kindex.bak')
assert '### E131 |' not in k
rec="""
### E131 | 2026-12-09 | T35, T35.b, T25, T34
- **Subject:** H35.8 replication (Tokyo WP vs NHC NA/EP 1–3 d cross-basin deficit); long shot 'tropical-wave relay' (signed NA→EP lag); wave-exhaustion vs suppression (C2); era halves (C3); pre-1988 EP timing quality via within-basin Knox; audit of continuous nulls on gridded data across archive
- **Key findings (final):** H35.8 fails: ≥1,500 km pooled 0–1/1–3/3–7 d 0.97/1.01/0.97 (WP–NA 0.96/0.99/0.98, WP–EP 0.98/1.02/0.96; sanity 0.96/1.06/0.94). NA–EP 1988–2025 signed lag, all distances: EP after NA 0–1 0.91, 1–3 77/106.1=0.73 (P 0.002), 3–7 177/208.8=0.85 (0.022), 7–14 0.94; before 0.77/0.99/1.13/1.01. NA west of 75°W after 0.86/0.65/0.59/0.74. Halves 1–7 d after 0.74 / 0.85. Bands after 1–3/3–7/7–14: 120–85W 0.47/0.58/0.69 (n 91); 85–75W 0.86/0.60/0.81; 75–60W 0.95/0.91/1.11; E of 60W 0.70/0.98/1.01 (n 269). 1966–1987 after 1.14/0.77/0.80/1.05, before 0.75/0.87/0.85/0.99. EP Knox <750/<3 d pre 15/22.6=0.66, post 15/37.4=0.40; <1 d 1/5.6, 0/12.5. Audit: cycle88 ls3 null expected −3.9 to −4.5% on-grid; no flips; T25 jittered within rounding cell (clean).
- **Structures:** NULL UNITS CLUSTER (directional lagged anti-coupling; common-driver vs coupling; resolution-mismatched nulls)
- **Methods / data on box:** notes/cycle93: prereg.md (+addendum 1), a_audit.py (runs cycle88/ls3.py with cont|grid jitter), b_h358.py (WP Tokyo vs NA/EP, whole-day re-dating), c_relay.py (signed-lag cells after/before), c2_relay.py (longitude filters, halves, bands), d_knoxera.py (EP Knox by era)
- **Open / unexplained:** MJO conditioning (RMM data blocked); E-of-60W 1–3 d 0.69; pre-era weak asymmetry; gap-fraction shift in audit not fully explained; other gridded threads not audited.
- **Related:** E130,E129,E126,E127,E128,E125,E100,E101,E102,E085,E122
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E130','E129','E126','E127','E128','E125','E100','E101','E102','E085','E122']:
    j=k.find('### '+e+' |')
    if j<0: print('missing',e); continue
    r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
    if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
    nl=k.find('\n',r); k=k[:nl]+', E131 (added E131)'+k[nl:]
K.write_text(k)
print('done',now)
