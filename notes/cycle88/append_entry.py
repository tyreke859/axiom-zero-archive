import pathlib, subprocess
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E126' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle88/entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E126 | 2026-12-07 | Cycle 88: T30 — H30.6 (hurricane-count underdispersion) fails held-out tests (NE Pacific D 1.10, Atlantic 1900–65 D 0.99); new T35: TC geneses avoid forming within ~750 km and 3 d of each other (Knox, within-season permutation: Atlantic 5 vs 13.5, NE Pacific 26 vs 58.6), gone by 7 d; T29 H29.6: largest suburb ∝ MSA^0.68, no cap |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
def upd(tid,old,new,note):
    i=[k for k,l in enumerate(lines) if l.startswith('| '+tid+' |')][0]; l=lines[i]
    if old and old in l: l=l.replace(old,new,1)
    else: print('date field not found for',tid)
    l=l.rstrip()
    lines[i]=(l[:-1].rstrip()+' '+note+' |') if l.endswith('|') else l+' '+note
upd('T30','| 2026-12-07 (E114–E116; E125 long shot) |','| 2026-12-07 (E114–E116, E126; E125 long shot) |',"**Cycle 88 (E126, notes/cycle88/ls1.py; nepac.txt = HURDAT2 NE Pacific 1949–2025):** H30.6 not supported out of sample: NE Pacific hurricanes 1971–2025 trend+Niño D 1.10 (P 0.71); Atlantic 1900–1965 trend+AMO D 0.99 (P 0.50). Closed. Spin-off T35 (genesis exclusion). Next (unordered) unchanged: H30.5, H30.4, post-2008 detection-adjusted series.")
upd('T29','| 2026-12-07 (E112–E113, E125; E124 long shot) |','| 2026-12-07 (E112–E113, E125–E126; E124 long shot) |',"**Cycle 88 (E126, notes/cycle88/ls2.py):** H29.6 saturation fails: largest non-core place vs MSA slope 0.68±0.13 (≥1M, 95% 0.43–0.94), 0.69±0.08 (≥500k), cores 0.80–0.92; no cap, just few metros big enough. Next: multi-core metros (Dallas–FW, Mpls–St Paul) check; OMB principal cities; extra-counties artefact.")
i=[k for k,l in enumerate(lines) if l.startswith('| T34 |')][0]
lines.insert(i+1,"| T35 | Tropical-cyclone genesis as a space–time point process: do TCs avoid forming close to each other in space and time, over what radius and duration, and is it physical or a best-track artefact? | active (SURVIVOR — needs full follow-up) | 2026-12-07 (E126) | **Cycle 88 (E126, notes/cycle88/knox.py, ls3.py, ls3b.py, ls4.py; data cycle77/hurdat2.txt, cycle88/nepac.txt):** Knox (times permuted within season), TS genesis within 750 km & 3 d: Atlantic 1966–2025 5 vs 13.5 (P 0.0065), NE Pacific 1971–2025 26 vs 58.6 (P<0.0003); hurricane formation 1 vs 3.8 (0.09), 7 vs 17.2 (0.0003); 1,500 km/3 d also deficit (P 0.003–0.035); 750 km/7 d none (P 0.23–0.69); 14 d slight excess (n.s.). Not cold-wake depletion (no weeks-long deficit). Untested alternatives: vortex absorption/merger, one disturbance → one TC, best-track convention. Next (unordered): H35.1 WNP replication in IBTrACS with two agencies (JTWC vs RSMC Tokyo) — the full follow-up of the strongest prediction (ratio 0.3–0.6 at <750 km/3 d, none >3,000 km); H35.2 direction dependence (bearing of second genesis relative to first); H35.3 finer lag bins (delay vs removal); far-pair 6–20 d NE Pacific deficit under pooled null (unexplained). |")
txt='\n'.join(lines)
st=f"**Cycle 88 status (2026-12-07 7:48 PM–{now} PST, E126):** T30 H30.6 held-out tests (fail; closed); T35 opened (TC genesis short-range exclusion; survivor needing full follow-up); T29 H29.6 saturation (fail). Other threads not touched. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
assert '### E126 |' not in k
rec="""
### E126 | 2026-12-07 | T30, T35, T29, T33, T15, T28
- **Subject:** held-out tests of H30.6 (hurricane-count underdispersion, "basin capacity"); within-season spacing and Knox space–time test of TC genesis (Atlantic, NE Pacific); H29.6 suburban size cap
- **Key findings (final):** NE Pacific hurricanes 1971–2025 (9.31/yr) trend+Niño D 1.102 (P 0.71); TS-only 0.872 (0.26); Atlantic hurricanes 1900–1965 trend+AMO D 0.991 (0.50); E125 Atlantic 1966–2022 D 0.754 reproduced. Successive hurricane-formation gaps <3 d: AT 0.143 vs null 0.193 (P 0.003), EP 0.131 vs 0.190 (P<0.001). Knox within-season permutation, TS genesis <750 km/<3 d: AT 5 vs 13.5 (P 0.0065), EP 26 vs 58.6 (P<0.0003); hurricanes 1 vs 3.8, 7 vs 17.2; <1,500 km/3 d 28 vs 40.3, 99 vs 117.6; <750 km/7 d no deficit (P 0.23–0.69). Largest non-core place ∝ MSA^0.682±0.131 (≥1M, n 55), 0.687±0.075 (≥500k).
- **Structures:** CLUSTER NULL SELECT SCALE (anti-clustering / short-range exclusion)
- **Methods / data on box:** notes/cycle88: prereg.md, nepac.txt (HURDAT2 NE Pacific 1949–2025), ls1.py (HURDAT2 parser with first-HU time; Poisson GLM dispersion; within-season spacing null), ls3.py (near/far pairs, pooled and year-shifted nulls, haversine), ls3b.py (lag ranges via argv), ls4.py (distance bins; argv hu|ts), knox.py (Knox test with within-season permutation), ls2.py (largest non-core vs MSA; reuses cycle87 join)
- **Open / unexplained:** physical vs best-track origin of the genesis exclusion; direction dependence; NE Pacific far-pair deficit at 6–20 d under pooled null; multi-core metros in LS2.
- **Related:** E114,E115,E116,E125,E121,E074,E095,E123,E124,E112,E113,E069
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E114','E115','E116','E125','E121','E074','E095','E123','E124','E112','E113','E069']:
    j=k.find('### '+e+' |')
    if j>=0:
        r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
        if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
        nl=k.find('\n',r); k=k[:nl]+', E126 (added E126)'+k[nl:]
    else: print('missing',e)
K.write_text(k)
print('done', now)
