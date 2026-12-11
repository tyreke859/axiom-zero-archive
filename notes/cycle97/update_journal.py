
import re
p='journal.md'; L=open(p).read().split('\n')
idx_line='| E135 | 2026-12-10 | Cycle 97: T36 (new) — sunspot-group catalogs (RGO/USAF-NOAA 1874–2016) show a short-range exclusion core for new groups near live groups (0–3° 0.21) despite published >10× enhanced flux emergence in existing active regions; core shape depends on cataloguing office (RGO 0.12 core + 1.21 shell at 6–10°, stable 1874–1925 vs 1926–1976; NOAA 0.43/0.49, no shell), not a rounding artefact — second catalog (with T35/E131) where core depth changes at an office change. Long shots failed: nest shell 1.00, cross-hemisphere sympathetic emergence 0.98, same-day clustering 0.99–1.00, size-scaled core (0.30 vs 0.62). DPD test (H36.1) blocked by data access |'
i=L.index('<!-- INDEX END -->'); L.insert(i, idx_line)
# T35.a note
for k,l in enumerate(L):
    if l.startswith('| T35.a |'):
        L[k]=l.rstrip().rstrip('|').rstrip()+' **Cycle 97 (E135):** a second, independent catalog (sunspot groups) shows an office-dependent short-range core (RGO deep narrow core + shell, NOAA shallower/wider, no shell); core+shell shapes may partly fingerprint cataloguing rules — see T36. |'
        break
k=[j for j,l in enumerate(L) if l.startswith('| T35.b |')][0]
L.insert(k+1,'| T36 | Sunspot-group catalogs as designated point processes: is the short-range exclusion of new groups near live groups a catalog (merge-rule/office) property, and what does it say about how far T35-type cores can be read as physics? | active (opened E135; H36.1 needs DPD data, H36.2 HMI patches untested) | 2026-12-10 (E135) | Resume: notes/cycle97/ (parse.py → groups.npz from MSFC gYYYY.txt 1874–2016; lsabc.py run()/show() shell ratios with same-date/latitude CMD-redraw null; follow.py era split, rounding, size-scaled core). Results: all 0–3° 0.21, 3–6° 0.72, 6–10° 1.13; RGO 0.12/0.82/1.21 (stable across halves), NOAA 0.43/0.49/0.96; large live groups deplete more (0.04/0.51) but not proportionally to spot radius. Next, unordered: H36.1 DPD 1977–2016 group positions (yearly files > 512 KB; httpFetch truncates, Range ignored, box curl got empty reply — needs another route, e.g. a computerUse download or a mirror); H36.2 SDO/HMI HARP/SHARP objective patches 2010– (core should match segmentation rule); read RGO and NOAA grouping rules; check whether the RGO 6–10° shell is nests (emergence near recently decayed groups) or displaced merges. |')
k=[j for j,l in enumerate(L) if l.startswith('**Cycle 96 status')][0]
L.insert(k,'**Cycle 97 status (2026-12-10 7:48 PM–7:58 PM PST, E135):** new thread T36 (sunspot-group catalog exclusion core; office-dependent shape, a cross-catalog structure shared with T35/E131). Four registered long shots failed (nest shell, sympathetic cross-hemisphere emergence, same-day birth clustering, size-scaled core); designation tests passed. H36.1 (DPD) blocked by data access. No survivor awaiting full follow-up. No obligation to continue any thread.\n')
open(p,'w').write('\n'.join(L))
# knowledge index
q='notes/knowledge-index.md'; s=open(q).read()
rec='''
### E135 | 2026-12-10 | T36, T35.a, T35
- **Subject:** short-range exclusion of new sunspot groups near live groups in the RGO (1874–1976) and USAF/NOAA (1977–2016) catalogs; office change 1977 as natural experiment; long shots: nest shell, sympathetic cross-hemisphere emergence, same-day birth clustering, size-scaled core; DPD test attempted
- **Key findings (final):** 24,033 visible-disk emergences (|CMD|<=60). Shell ratios 0–3/3–6/6–10/10–20/20–40°: all 0.21 (127/615)/0.72/1.13/1.07/0.99; RGO 0.12/0.82/1.21/1.08/1.00 (1874–1925 0.12/0.87/1.27; 1926–1976 0.11/0.79/1.18); NOAA 0.43/0.49/0.96/1.04/0.97; RGO rounded to integer deg 0.16/0.80/1.20. Live >=300 MSH 0.04/0.51; <50 MSH 0.36/0.82. Within 4 spot radii: 50–300 MSH 0.30, >=300 0.62. Cross-hemisphere after/before 0.98 (0.93–1.03). Same-day birth fraction ratio N 1.00, S 0.99. Literature (E3): flux emergence >10x more likely inside existing ARs.
- **Structures:** NULL SPEC SELECT DUALITY (designation/merge-rule core; office natural experiment; core+shell shape; sublinear size scaling of exclusion)
- **Methods / data on box:** notes/cycle97: g1874–g2016.txt (MSFC Hathaway reformat; fixed columns: group id cols 13–20, last 9 numeric fields), parse.py → groups.npz (R: day since 1874-01-01, area, Carrington lon, lat, CMD; ep episode ids, 30 d gap), lsabc.py (run(sel, live_filter) shell ratios with same-date/latitude CMD-redraw null; LS-B; LS-C), follow.py (era split, rounding, size-scaled), prereg.md (+3 addenda)
- **Open / unexplained:** DPD (H36.1) data access; HMI objective patches (H36.2); actual grouping rules; RGO shell nests vs displaced merges; whether 1977 change is office rules vs SOON instrument resolution vs solar era.
- **Related:** E131,E130,E133,E127,E128,E129,E134,E125,E112,E113,E079,E106,E107
'''
s=s.rstrip('\n')+'\n'+rec
for e in ['E131','E134','E128','E127','E079']:
    m=re.search(r'(### '+e+r' \|.*?\n- \*\*Related:\*\*[^\n]*)', s, re.S)
    if m:
        blk=m.group(1); s=s.replace(blk, blk+', E135 (added E135)',1)
    else: print('no record',e)
open(q,'w').write(s)
print('ok')
