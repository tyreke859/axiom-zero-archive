import pathlib, subprocess, shutil
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
D='/workspace/axiom-zero/notes/cycle96/'
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text(); shutil.copy(J,D+'journal.bak')
assert '### E134' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path(D+'entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E134 | 2026-12-10 | Cycle 96: T35/T35.b — genesis-definition assumption tested: NA(W75)→EP 1–7 d deficit 0.60–0.69 and directional under track-start, first TD/TS and first TS-status definitions (1988–2025); within-basin core 0.27–0.50 in both basins. Long shots: season 'Båth law' fails; basin-wide temporal regularity passes as registered but NA vanishes under a nonparametric null and EP (gaps < 2 d 0.65) is mostly the local exclusion in time (near 0.50, far 0.89–0.94 n.s.); dwell dose-response inconclusive (0.56 vs 0.65); pooled EP×W-Atlantic 2 d exclusion inconclusive (0.81, P 0.046) | T35, T35.b |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
notes={'| T35 |':"**Cycle 96 (E134, notes/cycle96/s1.py: parse() keeps full tracks with status; gen(S,'G0'..'G4') genesis definitions; directional(); knox()):** genesis-definition assumption tested — results robust to the 34 kt threshold (G1 track start, G2 first TD/TS, G3 first TS-status). Remaining artefact path: NHC analyst practice shared by all definitions → next: an objective/independent genesis source (reanalysis vortex tracker). Season 'Båth law' (LS1) retired. Note: within-season permutation Knox is conditional on the time set (blind to time-only regularity).",
'| T35.a |':"**Cycle 96 (E134, s5_posthoc.py, s6_follow.py):** EP genesis gaps on the time axis alone show core + shell (0–4 d 0.64–0.80, 4–14 d 1.16–1.34; nonparametric other-years climatology null), mostly carried by near pairs (F1 near 0.50, far 0.89–0.94); NA shows none (CV 1.40 vs 1.39). Open: H35.12 (4–6 d shell = disturbance pacing?, post hoc).",
'| T35.b |':"**Cycle 96 (E134):** H35.9 directional deficit robust to genesis definition (0.60–0.69, before 1.07–1.13). New lead H35.13: EP × NA-west-of-75W cross pairs |dt| < 2 d 0.81 (P 0.046) 1966–2025, 0.73 pre-1988 (overlaps H35.11) — inconclusive, needs held-out/independent test. LS3 dwell dose-response suspended (0.56 vs 0.65, n 86/99)."}
for key,note in notes.items():
    i=[k for k,l in enumerate(lines) if l.startswith(key)][0]
    l=lines[i].rstrip(); assert l.endswith('|'); lines[i]=l[:-1].rstrip()+' '+note+' |'
txt='\n'.join(lines)
st=f"**Cycle 96 status (2026-12-10 11:49 AM–{now} PST, E134):** T35's genesis-definition assumption tested and cleared at the threshold level; four long shots: one failed (season Båth law), one passed as registered but was explained by the local exclusion (time regularity), two inconclusive (dwell dose-response; pooled two-basin 2 d exclusion H35.13). No survivor awaiting full follow-up except H35.13 as a lead. Other threads not touched. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text(); shutil.copy(K,D+'kindex.bak')
assert '### E134 |' not in k
rec="""
### E134 | 2026-12-10 | T35, T35.a, T35.b, T15
- **Subject:** genesis-definition robustness of T35/T35.b (G0 first >=34 kt; G1 track start; G2 first TD/TS/HU/SD/SS; G3 first TS/HU/SS >=34 kt; G4 first >=64 kt); long shots: season 'Bath law' (top-two max-wind gap), basin-wide temporal regularity (time-rescaled CV), NA->EP dwell dose-response, pooled EP x NA(W75) 2 d exclusion
- **Key findings (final):** 1988–2025 after 1–7 d (W75 triggers): G0 59/96.8=0.61, G1 87/125.5=0.69, G2 84/123.7=0.68, G3 59/98.2=0.60, G4 12/26.7=0.45; before 1.09/1.13/1.10/1.07/0.81. Knox <750/<3 d NA 0.36/0.33/0.31/0.27, EP 0.40/0.45/0.50/0.40. G1 earlier than G0 by ~0.95 d. LS1 gap NA 18.33 vs 19.97 kt (P>= 0.80), EP 11.36 vs 12.24 (0.77). LS2 rescaled CV NA 0.884 vs 0.933 (P 0.045), EP 0.782 vs 0.942 (<3e-4); nonparametric null NA CV 1.402 vs 1.388, EP 0.848 vs 0.994, EP gaps<2 d 101/155.7=0.65 (both eras 0.62–0.67); EP gap histogram 0–4 d 0.64–0.80, 4–14 d 1.16–1.34; E of 105W 0–1 d 1/9.9. F1 EP |dt|<2 d near 0.50, far 0.91 (P 0.29). F2 EP x NA(W75) |dt|<2 d 70/86.3=0.81 (P 0.046), post-1988 0.85, pre 0.73. LS3 dwell high 0.56 (n 86) vs low 0.65 (n 99).
- **Structures:** NULL SPEC CLUSTER DUALITY (definition-robustness; conditional vs unconditional nulls; core+shell on time axis; method transfer from Bath)
- **Methods / data on box:** notes/cycle96: prereg.md (+addendum 1), s1.py (HURDAT2 full-track parser with status codes; gen() definitions; directional(); knox()), s2.py (LS1–LS3), s3_posthoc.py (distance-split pair counts, within-season perm), s4_posthoc.py (other-years climatology null for gaps), s5_posthoc.py (gap histograms), s6_follow.py (F1/F2; s6_follow.out has the masked-year bug for F1 1988–2025, fixed output in s6_follow_F1fixed.out)
- **Open / unexplained:** independent (non-NHC) genesis source; H35.12 EP 4–6 d gap shell (pacing?); H35.13 pooled two-basin 2 d exclusion; why NA lacks time-only regularity; Knox depth under unconditional nulls at matched windows.
- **Related:** E133,E132,E131,E130,E126,E127,E128,E108,E074,E075,E076,E125
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E133','E132','E131','E130','E126','E127','E128','E108','E074','E075','E076','E125']:
    j=k.find('### '+e+' |')
    if j<0: print('missing',e); continue
    r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
    if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
    nl=k.find('\n',r); k=k[:nl]+', E134 (added E134)'+k[nl:]
K.write_text(k)
print('done',now)
