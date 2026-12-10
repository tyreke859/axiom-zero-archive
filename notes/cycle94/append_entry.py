import pathlib, subprocess, shutil
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
shutil.copy(J,'/workspace/axiom-zero/notes/cycle94/journal.bak')
assert '### E132' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle94/entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E132 | 2026-12-09 | Cycle 94: T35.b — survivor H35.9 passes an MJO-conditioned null (NOAA OMI 1991–2025, Poisson GLM): EP genesis 1–7 d after Atlantic genesis west of 75°W 68/97.7 = 0.70 (P 0.0025; no-MJO 0.67, fine model 0.73), so MJO explains only a few percent; post hoc the deficit sits in weak-MJO days (0.53 vs 0.87). Long shots fail: MJO state vs declustered M≥7 (P 0.50); sunspots vs MJO amplitude (r −0.18); active MJO does not weaken within-basin exclusion | T35.b |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T35.b |')][0]; cells=lines[i].split(' | ')
assert cells[3].startswith('2026-12-09 (E131)'), cells[3][:40]
cells[2]='active (H35.9 passed MJO/OMI-conditioned test E132; next alternative: convectively coupled Kelvin waves; H35.10 weak-MJO concentration post hoc, needs held-out test)'
cells[3]='2026-12-09 (E131–E132)'
l=' | '.join(cells)
note="**Cycle 94 (E132, notes/cycle94/: prereg.md, s1_mjo.py (OMI states, Poisson GLM year+harmonics+MJO×season half; ep_days.csv holds daily obs + fitted rates), s1b_ls.py (fine GLM, amplitude split, lag profile, LS1 quakes, LS2 solar), ls3_knox_mjo.py; omi.1x.txt from PSL by curl — BoM RMM 403):** NA W75 EP-after L1–7: 68 vs 101.5 no-MJO (0.67) / 97.7 MJO (0.70, P 0.0025) / 93.5 fine (0.73); before 1.16/1.11/1.08. All NA after 0.85/0.87; NA E of 75W 0.93/0.94. Active MJO 0.87 vs weak 0.53 (post hoc). Lag profile L+1..+8 ≈ 0.5–0.65, L+14 23/14. Next (unordered): Kelvin-wave conditioning (NOAA daily OLR, wavenumber–frequency filter, 90–110°W); held-out test of weak-MJO concentration (OMI from 1979 / RMM 1974 if obtainable; IBTrACS definitions); displacement vs removal (excess at 8–21 d?); reanalysis moisture flux south of Central America after W75 geneses."
lines[i]=lines[i].rstrip()[:-1].rstrip()+' '+note+' |'
lines[i]=' | '.join(cells[:4])+' | '+lines[i].split(' | ',4)[4] if False else lines[i]
txt='\n'.join(lines)
# apply status/last touched edits on the row
lines=txt.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T35.b |')][0]; c=lines[i].split(' | '); c[2]=cells[2]; c[3]=cells[3]; lines[i]=' | '.join(c); txt='\n'.join(lines)
st=f"**Cycle 94 status (2026-12-09 7:48 PM–{now} PST, E132):** T35.b survivor H35.9 passed its registered MJO (OMI) test (0.70 vs ≤0.80 threshold); Kelvin waves/CAG untested; three long shots (MJO→quakes, Sun→MJO, MJO weakens exclusion) failed. Other threads unchanged.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
shutil.copy(K,'/workspace/axiom-zero/notes/cycle94/kindex.bak')
assert '### E132 |' not in k
rec="""
### E132 | 2026-12-09 | T35.b, T35, T33, T27
- **Subject:** survivor follow-up of H35.9 (directional NA→EP genesis deficit) with an MJO-conditioned null; long shots: MJO state vs global M≥7 timing; solar activity vs MJO amplitude; active MJO vs within-basin genesis exclusion
- **Key findings (final):** OMI (PSL, 1991–2025) modulates EP genesis (LR 58.3/24 df, P 1e-4; Jun–Oct state ratios 0.46–1.72). NA west of 75°W (n 173), EP after L1–7: 68 obs vs 101.5 (no MJO, 0.67), 97.7 (MJO, 0.70, P 0.0025), 93.5 (fine GLM, 0.73); before 1.16/1.11/1.08. All NA 0.85/0.87; E of 75W 0.93/0.94. Post hoc: active-MJO NA genesis 0.87 vs weak 0.53. M≥7 (n 258) χ² 7.31/8 P 0.50. Sunspot vs annual OMI amplitude r −0.18 (P 0.46), DJF −0.25 (0.40). Knox <1,500 km/<3 d by MJO state: EP 0.94 vs 0.90; NA 0.41 (1 pair) vs 0.68.
- **Structures:** NULL CLUSTER SELECT (common-driver-conditioned null; directional lagged anti-coupling; external-clock nulls for quakes)
- **Methods / data on box:** notes/cycle94: omi.1x.txt, romi.1x.txt (PSL by curl), s1_mjo.py (OMI 9-state coding; Poisson GLM year+3 harmonics+state×season half; Poisson-simulated P; writes ep_days.csv with daily obs and fitted rates l0/lm), s1b_ls.py (fine GLM, amplitude split, lag profile, LS1, LS2 FFT-surrogate null), ls3_knox_mjo.py (within-season permutation Knox split by MJO state)
- **Open / unexplained:** Kelvin waves/CAG uncontrolled; weak-MJO concentration post hoc; Poisson P values ignore clustering; before-direction excess 1.1–1.2 recurring (n.s.); L+14 excess (displacement?).
- **Related:** E131,E130,E129,E126,E127,E128,E121,E122,E106,E107,E085
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E131','E130','E129','E126','E127','E128','E121','E122','E106','E107','E085']:
    j=k.find('### '+e+' |')
    if j<0: print('missing',e); continue
    r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
    if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
    nl=k.find('\n',r); k=k[:nl]+', E132 (added E132)'+k[nl:]
K.write_text(k)
print('done',now)
