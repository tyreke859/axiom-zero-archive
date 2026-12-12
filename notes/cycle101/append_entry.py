import re, subprocess
end=subprocess.check_output("TZ=America/Los_Angeles date '+%-I:%M %p'",shell=True,text=True).strip()
J='/workspace/axiom-zero/journal.md'; s=open(J).read()
open('/workspace/axiom-zero/notes/cycle101/journal.bak','w').write(s)
e=open('/workspace/axiom-zero/notes/cycle101/entry.md').read().replace('ENDTIME',end)
assert '### E139' not in s
row='| E139 | 2026-12-12 | Cycle 101: T38 survivor follow-ups — ComCat cross-network hole complete at 50–100 km (0 pairs, 1975–2025) but duplicate peak at 120–130 km (21), not 100–120: H38.1 edge test inconclusive (hole = rule, peak = offsets, inferred); 11 leaks <50 km. H38.2(b) sub-event position 12/15 vs 17/32 (pooled at threshold; 2000–25 pass, 1975–99 fail). H38.3 fails (T* 64 s for M≥6 vs 128 s for 4.5–5; triggering confound). LS-B hail smaller-first 0.5505 (passes by 0.0005; control 0.536), LS-C wind 0.501 (null) | T38, T37 |\n'
assert '<!-- INDEX END -->' in s
s=s.replace('<!-- INDEX END -->',row+'<!-- INDEX END -->',1)
lines=s.split('\n'); done=0
for i,l in enumerate(lines):
    if l.startswith('| T38 |'):
        l=l.replace('| active (opened E138; SURVIVORS needing full follow-up: H38.1 duplicate shell, H38.2 near-simultaneous big-event pairs) | 2026-12-11 (E138) |','| active (opened E138; H38.1 follow-up done E139: hole confirmed, edge claim corrected; H38.2 open, weak era-split support; H38.3 failed E139) | 2026-12-12 (E138–E139) |')
        lines[i]=l.rstrip().rstrip('|').rstrip()+' **Cycle 101 (E139, notes/cycle101/s1.py [P1|P2|P3|LSB] vectorised ComCat engine load()/pairs(E,tmax); s2_posthoc.py leaks):** cross-net Δt<16 s per 10 km pooled 1975–2025: 0–100 km 7,0,2,1,1,0,0,0,0,0; 100–200 km 8,8,21,7,7,5,4,1,3,1 (peak 120–130, present without ak). Leaks <50 km: 1 (1975–99), 10 (2000–25, 5 in 2020–25). P2 d≤L(W&C SRL) 0–8 s 12/15 vs 16–64 s 17/32 (2000–25 0.86/0.45; 1975–99 0.75/0.67). P3 smaller-first T*: global 4.5–5 128 s, ≥6 64 s (≥6 share 0.93–0.95 at 0–32 s, 0.17–0.21 at ≥256 s); ci 16 s. Next (unordered): H38.1′ fetch detail products of associated events (fdsnws eventid geojson, origin products from us/ak/iscgem/gcmt) and measure origin offsets 0–200 km; H38.3′ ETAS/Δm-matched order expectation to isolate masking; H38.2 check the 15 small-first events in ISC Bulletin/ISC-GEM and magnitude types; H38.5 re-query leak events for review status. |'
        done+=1
    elif l.startswith('| T37 |'):
        lines[i]=l.rstrip().rstrip('|').rstrip()+' **Cycle 101 (E139, notes/cycle101/s1.py LSB, s3_wind.py):** order asymmetry 1996–2023 (d<16 km, unequal size): hail smaller-first 0–15 min 0.5505 (n 82,946), 15–60 min 0.536; wind 0.501 / 0.482. New H37.4 (hail-specific; test 1955–84 and by reporter type). |'
        done+=1
for i,l in enumerate(lines):
    if l.startswith('**Cycle 100 status'):
        lines.insert(i,'**Cycle 101 status (2026-12-12 7:46 AM–'+end+' PST, E139):** T38 survivors followed up: H38.1 hole confirmed at 50–100 km but peak at 120–130 km (edge test inconclusive; claim corrected); H38.2 weak era-split support; H38.3 failed (triggering confound). Long shots: hail order asymmetry passes by a hair with a non-short-lag control; wind null. No survivor awaiting full follow-up. No obligation to continue any thread.\n'); done+=1
        break
print('edits',done)
s='\n'.join(lines).rstrip('\n')+'\n'+e
open(J,'w').write(s)
K='/workspace/axiom-zero/notes/knowledge-index.md'; k=open(K).read()
open('/workspace/axiom-zero/notes/cycle101/kindex.bak','w').write(k)
rec='''
### E139 | 2026-12-12 | T38, T37, T33, T15, T35.b
- **Subject:** full follow-up of E138 survivors: H38.1 edge position of ComCat cross-network duplicate shell (10-km bins, 1975–2025), H38.2(b) position of small first events relative to Wells–Coppersmith rupture length, H38.3 magnitude scaling of the smaller-first (masking) timescale out to 1 h incl. S California; long shots LS-B/LS-C 'catalog arrow' (smaller-first) in SPC hail and wind 1996–2023
- **Key findings (final):** pooled cross-net Δt<16 s per 10 km 0–200: 7,0,2,1,1,0,0,0,0,0 | 8,8,21,7,7,5,4,1,3,1 (60–100 km 0; peak 120–130); shell 65 pairs, 40 involve gcmt/iscgem, 23 ak/us; leaks <50 km 1 + 10 (5 in 2020–25). P2 d≤L 0–8 s 12/15 (0.86 2000–25, 0.75 1975–99) vs 16–64 s 17/32 (0.45/0.67). P3 smaller-first T*: global 2000–25 4.5–5.0 128 s, 5–6 128 s, ≥6 64 s (share 0.93/0.94/0.95 at 0–32 s, 0.17–0.21 at 256–3600 s); 1975–99 all 128 s; ci 2.5–3.5 16 s, ≥4.5 8 s. Hail smaller-first 0.5505 (45,661/82,946) 0–15 min, 0.536 15–60; wind 0.501, 0.482. Registered verdicts: P1 inconclusive, P2 mixed, P3 fail, LS-B pass by 0.0005, LS-C inconclusive (null).
- **Structures:** SELECT NULL CLUSTER SPEC (association radius hole vs offset-set peak; opposing order processes masking vs triggering; underspecified registration)
- **Methods / data on box:** notes/cycle101: prereg.md (+addendum 1), s1.py (vectorised ComCat loader with depth/net and pairs(E,tmax) via k-offset loop; modes P1 P2 P3 LSB), s2_posthoc.py (leaks, ak split), s3_wind.py (LSB on wind), *.out, entry.md; data reused from notes/cycle100 (ComCat CSVs, wind.zip) and notes/cycle99/hail.zip
- **Open / unexplained:** offsets of associated origins (H38.1′); masking timescale separated from triggering (H38.3′); nature of small first events (H38.2); leak review status (H38.5); hail-specific order asymmetry (H37.4).
- **Related:** E138,E137,E121,E074,E075,E076,E130,E136,E131,E132,E133,E134
'''
k=k.rstrip('\n')+'\n'+rec
blocks=k.split('\n### '); out=[]; n_rel=0
for b in blocks:
    hdr=b.split(' |')[0].strip()
    if hdr in ('E138','E137','E121','E074','E075','E076','E130','E136','E131','E132','E133','E134'):
        b,n=re.subn(r'(- \*\*Related:\*\*[^\n]*)', lambda m: m.group(1)+', E139 (added E139)', b, count=1); n_rel+=n
    out.append(b)
open(K,'w').write('\n### '.join(out))
print('done',end,'related updated',n_rel)
