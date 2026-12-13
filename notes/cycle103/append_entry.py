import re, subprocess
end=subprocess.check_output("TZ=America/Los_Angeles date '+%-I:%M %p'",shell=True,text=True).strip()
C='/workspace/axiom-zero/notes/cycle103/'
J='/workspace/axiom-zero/journal.md'; s=open(J).read(); open(C+'journal.bak','w').write(s)
e=open(C+'entry.md').read().replace('ENDTIME',end)
assert '### E141' not in s and '<!-- INDEX END -->' in s
row='| E141 | 2026-12-12 | Cycle 103: T39 survivor follow-up — slow fireballs move toward Earth\'s apex (mean cos +0.270; F1/F2 inconclusive vs registered thresholds), but ~40% of that is site/time/entry geometry; direction-only excess slow +0.162 (z 4.3), mid +0.113 (z 3.1), fast none except >25 km/s (post hoc). Speed-bearing events favour afternoon. LS-A radiant single-component repair fails; LS-B energy-threshold harmonic fails; LS-C altitude, LS-D era inconclusive | T39 |\n'
s=s.replace('<!-- INDEX END -->',row+'<!-- INDEX END -->',1)
lines=s.split('\n'); done=0
for i,l in enumerate(lines):
    if l.startswith('| T39 |'):
        l=l.replace('| active (opened E140; H39.1 partial pass — survivor needing full follow-up) | 2026-12-12 (E140) |','| active (opened E140; H39.1 full follow-up done E141 — survives in revised form, held-out data needed) | 2026-12-12 (E140–E141) |')
        lines[i]=l.rstrip().rstrip('|').rstrip()+' **Cycle 103 (E141, notes/cycle103/s1.py apex cosine + LS-A–C, s3_aznull.py geometry-preserving azimuth null, s4_era_bins.py):** apex excess slow +0.162 z 4.3, mid +0.113 z 3.1, fast −0.031; >25 km/s −0.183 (post hoc); both eras. Next (unordered): held-out test of H39.1/H39.4 when new events appear (azimuth null; s3_aznull.py); H39.5 why speed-bearing events favour afternoon; H39.2 Wayback when reachable; check azimuth uniformity assumption (e.g., azimuth vs latitude/site in events without speed is impossible — find another route). |'
        done+=1
for i,l in enumerate(lines):
    if l.startswith('**Cycle 102 status'):
        lines.insert(i,'**Cycle 103 status (2026-12-12 7:55 PM–'+end+' PST, E141):** H39.1 followed up with velocity directions: apex alignment for slow/mid survives a geometry-preserving null (≈40% of raw signal was geometry); fast tertile no orbital signal except >25 km/s (post hoc). Long shots: radiant repair fail, threshold-harmonic fail, altitude and era inconclusive. No survivor awaiting full follow-up (H39.1/H39.4 need held-out data). No obligation to continue any thread.'); done+=1
        break
print('edits',done)
s='\n'.join(lines).rstrip('\n')+'\n'+e
open(J,'w').write(s)
K='/workspace/axiom-zero/notes/knowledge-index.md'; k=open(K).read(); open(C+'kindex.bak','w').write(k)
rec='''
### E141 | 2026-12-12 | T39, T35.b, T37, T38, T22, T17
- **Subject:** full follow-up of H39.1 via CNEOS velocity directions vs Earth's apex (ECEF→ECI by GMST); geometry-preserving azimuth-randomized null; local-time selection of speed-bearing events; long shots: single-component repair of 5 impossible radiants, energy-threshold origin of the noon/midnight harmonic, apex-driven peak altitude, era dependence of apex excess
- **Key findings (final):** mean cos(motion, apex) slow +0.270, mid +0.199, fast −0.084 (date-shuffle null 0 ± 0.05; wrong GMST sign kills it; season-rotation is NOT a null, keeps +0.219). Azimuth null (site, time, elevation kept): slow +0.109 → excess +0.162 z 4.3; mid +0.113 z 3.1; fast −0.031 z −0.8. Bins 0–13/13–16/16–20/20–25/25+ excess +0.06/+0.20/+0.12/+0.03/−0.18. Eras v<19.6: pre-2018 +0.126, 2018+ +0.145. Speed fraction by local time 0.33/0.38/0.49/0.43 (χ² 12.2). No single flip/permutation repairs ≥4/5 bad radiants. A2 low/high energy 0.27/0.32. Peak alt slow 32.5, fast 35.3 km (P 0.03). Verdicts: F1, F2 inconclusive; F3 criterion not met; LS-A fail; LS-B fail; LS-C, LS-D inconclusive.
- **Structures:** NULL SELECT SPEC (confound-preserving null; geometric coupling between site/time and direction; frame rotations that cancel; focusing)
- **Methods / data on box:** notes/cycle103: prereg.md (+addendum 1), s1.py (apex cosine, GMST, Sun longitude, F3, LS-A op search, LS-B, LS-C), s2_controls.py (wrong-sign, date-shuffle, season-rotation), s3_aznull.py (local ENU frame, azimuth-randomized null — reusable for any direction test), s4_era_bins.py, derived.json, *.out, entry.md; data fireball_*.json copied from cycle102
- **Open / unexplained:** held-out test of H39.1/H39.4; afternoon over-representation of speed solutions (H39.5); uniform-azimuth null assumption; H39.2 archive access; 5 impossible radiants unexplained.
- **Related:** E140,E134,E137,E138,E139,E135,E136,E095,E080
'''
k=k.rstrip('\n')+'\n'+rec
blocks=k.split('\n### '); out=[]; n=0
for b in blocks:
    hdr=b.split(' |')[0].strip()
    if hdr in ('E140','E134','E137','E138','E139','E135','E136','E095','E080'):
        b,m=re.subn(r'(- \*\*Related:\*\*[^\n]*)', lambda mm: mm.group(1)+', E141 (added E141)', b, count=1); n+=m
    out.append(b)
open(K,'w').write('\n### '.join(out))
print('done',end,'related updated',n)
