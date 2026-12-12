import re, subprocess
end=subprocess.check_output("TZ=America/Los_Angeles date '+%-I:%M %p'",shell=True,text=True).strip()
J='/workspace/axiom-zero/journal.md'; s=open(J).read()
e=open('/workspace/axiom-zero/notes/cycle100/entry.md').read().replace('ENDTIME',end)
assert '### E138' not in s
row='| E138 | 2026-12-11 | Cycle 100: T37/T38 (new) — SPC wind catalog replicates the hail merge-rule core (1985–88 0.23 vs 0.94/1.18; H37.1 passes), no minute-rounding change at 1985/1996; onset is a single national 1985 switch (H37.2 fails). ComCat\'s 16 s/100 km association rule leaves no 16-s edge (LS2 inconclusive 0.52) but a cross-network hole inside 100 km and equal-magnitude duplicate shell at 100–200 km (held-out 1975–1999 0 vs 19; H38.1 passes). LS3 big-event near-simultaneous excess passes (Q 2.3/3.2, n 7/8) but all pairs smaller-first; detection masking alternative open | T37, T38 |\n'
s=s.replace('<!-- INDEX END -->',row+'<!-- INDEX END -->',1)
lines=s.split('\n'); done=0
for i,l in enumerate(lines):
    if l.startswith('| T37 |'):
        l=l.replace('| active (opened E137) | 2026-12-11 (E137) |','| active (opened E137; H37.1 passed E138; H37.2 failed E138) | 2026-12-11 (E137–E138) |')
        lines[i]=l.rstrip().rstrip('|').rstrip()+' **Cycle 100 (E138, notes/cycle100/s1_wind.py — generalised engine, args: zip path [ls1]; wind.zip):** H37.1 passes (wind core/ctl 1980–83 0.94, 1985–88 0.23, 1989–95 0.40, 1997–2000 1.18, 2001–23 1.58 rising to ~1.9); no minute-granularity step at 1985/1996 in hail or wind; H37.2 fails (CO, KS, OK, TX all onset 1985; wind post hoc onsets 1983–87 = noise). Next (unordered): H37.3 modern excess vs reports per county-day; location-precision by year (slat/slon decimals) at 1985/1996; find documentation of the 1996 end (NCDC Storm Data/Storm Events change); why 1989–95 partial. |'
        lines.insert(i+1,'| T38 | Seismic-catalog designation fingerprints: what do ComCat\'s documented association rule (16 s / ~100 km, cross-source only) and its detection process leave in short-lag pair statistics (holes, duplicate shells, order asymmetry)? | active (opened E138; SURVIVORS needing full follow-up: H38.1 duplicate shell, H38.2 near-simultaneous big-event pairs) | 2026-12-11 (E138) | Resume: notes/cycle100/s2_comcat.py (load(pattern, net), pairs(E,tmax) ordered pairs, report()); data glob_2000–2025.csv (M≥4.5), old_1975–1999.csv (M≥4.5), ci_YYYY.csv (S Cal box M≥2.5); s5_h381.py (cross vs same-network by distance), s6_ls3.py, s8_order.py. Results: near deficit at 0–8 s is ramped, same-network (88–99%), no 16-s step; cross-network Δt<8 s pairs: 50–100 km 0 vs 100–200 km 19 (1975–99) / 28 (2000–25), ~80% |Δm|≤0.2. Mbig≥6.5 Q 2.33/3.20, all 15 smaller-first; smaller-first 0.6–0.9 at all M and lags ≤64 s. Next (unordered): H38.1 full follow-up — 10-km bins of cross-network Δt<16 s pairs: edge at 100–110 km?; source pairs (gcmt/iscgem centroid offsets); H38.2 — order share vs lag out to 10 min (masking should fade), small-first event position vs rupture length/depth; H38.3 order share vs Δm; check E121/E074 sensitivity to duplicates. |')
        done+=1; break
for i,l in enumerate(lines):
    if l.startswith('**Cycle 99 status'):
        lines.insert(i,'**Cycle 100 status (2026-12-11 7:51 PM–'+end+' PST, E138):** T37 H37.1 passed (wind replicates hail core 1985–95), H37.2 failed (single 1985 switch). New T38: ComCat association rule leaves a cross-network hole + duplicate shell at 100–200 km (H38.1 held-out pass); LS2 time-edge test inconclusive; LS3 big-event near-simultaneous excess passes at small n with an order-asymmetry confound. Survivors needing full follow-up: H38.1, H38.2. No obligation to continue any thread.\n'); done+=1
        break
print('edits',done)
s='\n'.join(lines).rstrip('\n')+'\n'+e
open(J,'w').write(s)
K='/workspace/axiom-zero/notes/knowledge-index.md'; k=open(K).read()
rec='''
### E138 | 2026-12-11 | T37, T38, T33, T15, T36, T35.b
- **Subject:** H37.1 wind-catalog replication of the SPC 16 km/15 min merge-rule core; minute-rounding check; H37.2 state onset; ComCat/PDL association rule (16 s, ~100 km, cross-source only) as a designation fingerprint (LS2); held-out duplicate-shell test H38.1 (1975–1999); LS3 near-simultaneous big-event pairs; order (smaller-first) control
- **Key findings (final):** wind core/ctl 1980–83 377/386.1 vs 454/437.1 = 0.94; 1985–88 20/80.9 vs 561/511.7 = 0.23; 1989–95 0.40; 1997–2000 1.18; 2001–23 1.58; 2020–22 1.86–1.89. Minute%5 share wind 0.83–0.89 1975–95 no step; hail 0.79→0.75 (1984→85), 0.71→0.69 (1995→96). H37.2 hail CO/KS/OK/TX onset all 1985. ComCat M≥4.5 2000–25 (181,601 ev): R(<100) 250/409 = 0.61, R(100–200) 82/70 = 1.17, ratio 0.52; 0–50 km per 4 s 19,35,77,77,87,88,84,78; >1000 km flat ~150. Cross-network Δt<8 s: 50–100 km 0, 100–200 km 28 (2000–25) / 19 (1975–99, 15 |Δm|≤0.2). Q(Mbig≥6.5) 7/6→2.33, 8/5→3.20; Q(<5.5) 0.27/0.29. 15/15 Mbig≥6.5 near-simultaneous pairs smaller-first; smaller-first <5.5 16–32 s 211/273.
- **Structures:** SELECT SPEC NULL CLUSTER (documented merge rule replicated in second catalog; duplicate shell outside association radius; ramped vs stepped edges; detection-order asymmetry)
- **Methods / data on box:** notes/cycle100: prereg.md (+2 addenda), wind.zip, s1_wind.py (generic SPC engine; argv zip [ls1]), s2_comcat.py (ComCat pair engine), fetch_comcat.sh, glob_/old_/ci_YYYY.csv, s3–s8 post hoc/held-out scripts with .out files, s2.pkl
- **Open / unexplained:** 1996 end of SPC rule; partial 1989–95; exact edge position of duplicate shell (10-km bins); sub-event vs masking for big-event pairs; order asymmetry vs lag and Δm; impact on E121/E074–E076 (expected negligible).
- **Related:** E137,E136,E135,E121,E074,E075,E076,E130,E131,E132,E133,E134,E126,E127
'''
k=k.rstrip('\\n')+'\\n'+rec
blocks=k.split('\\n### '); out=[]
for b in blocks:
    hdr=b.split(' |')[0].strip()
    if hdr in ('E137','E136','E135','E121','E074','E075','E076','E130','E131','E132','E133','E134','E126','E127'):
        b,n=re.subn(r'(- \\*\\*Related:\\*\\*[^\\n]*)', lambda m: m.group(1)+', E138 (added E138)', b, count=1)
    out.append(b)
open(K,'w').write('\\n### '.join(out))
print('done',end)
