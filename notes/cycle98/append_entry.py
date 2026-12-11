
import re, subprocess
end=subprocess.check_output("TZ=America/Los_Angeles date '+%-I:%M %p'",shell=True,text=True).strip()
J='/workspace/axiom-zero/journal.md'; s=open(J).read()
e=open('/workspace/axiom-zero/notes/cycle98/entry.md').read().replace('7:54 AM–8:05 AM PST','7:54 AM–'+end+' PST')
assert '### E136' not in s
row='| E136 | 2026-12-11 | Cycle 98: T36 — on the same 12,968 days, Debrecen DPD core 0–3° 0.04 vs USAF/NOAA 0.43: core depth is catalog-set, not solar (H36.1 inconclusive as registered: core passes, 6–10° shell 0.94 fails); NOAA itself shifts 0.56 (1977–96) → 0.14 (1997–2016), 35% of its early core births look like renumbering. Long shots: Atlantic TC core unchanged pre-satellite (0.34 vs 0.36, n 4–5, inconclusive); RGO shell-as-nests passes raw (1.47) but explained by crowding under same-date null. Correction to E135 (NOAA shape per era). |\n'
s=s.replace('<!-- INDEX END -->',row+'<!-- INDEX END -->',1)
lines=s.split('\n')
for i,l in enumerate(lines):
    if l.startswith('| T36 |'):
        parts=l.rstrip().rstrip('|').split(' | ')
        lines[i]=l.rstrip().rstrip('|').rstrip()+' **Cycle 98 (E136, notes/cycle98/: gDPD1977–2016.txt from http://fenyi.solarobs.epss.hun-ren.hu/pub/DPD/data/ via HTTP Range chunks (box curl fails); dpd.py (matched-day engine, suffix strip, halves), diag.py, ls3.py):** H36.1 closed inconclusive as registered (DPD core 0.04 passes, 6–10° shell 0.94 fails) but same-day DPD vs NOAA (0.04 vs 0.43) answers office-vs-solar for the core: catalog-set. NOAA 1977–96 0.56 vs 1997–2016 0.14 (correction to E135). Next (unordered): H36.3 renumbering test (area/position continuity of NOAA core births vs 6–10° births); H36.4 pre-registered fine-bin shell position vs catalog; search for documentation of NOAA/USAF practice change ~1997; re-read DPD format doc; H36.2 HMI patches. |'
        break
for i,l in enumerate(lines):
    if l.startswith('**Cycle 97 status'):
        lines.insert(i,'**Cycle 98 status (2026-12-11 7:54 AM–'+end+' PST, E136):** T36 H36.1 run via new DPD host: inconclusive as registered, but same-day comparison shows the core is catalog-set (DPD 0.04 vs NOAA 0.43); NOAA era split (0.56 → 0.14). Long shots: Atlantic pre-satellite core (inconclusive, unchanged), RGO nest shell (registered pass explained by crowding). No survivor awaiting full follow-up. No obligation to continue any thread.\n')
        break
s='\n'.join(lines)
s=s.rstrip('\n')+'\n'+e
open(J,'w').write(s)
K='/workspace/axiom-zero/notes/knowledge-index.md'; k=open(K).read()
rec='''
### E136 | 2026-12-11 | T36, T35, T35.a
- **Subject:** H36.1 test: Debrecen DPD vs USAF/NOAA new-sunspot-group exclusion core on identical days (1977–2016); suffix-stripped control; era halves; renumbering diagnostic; long shots: Atlantic TC genesis core pre-satellite (1900–1965) vs satellite era; RGO 6–10° shell as nest births
- **Key findings (final):** matched 12,968 days, 0–3/3–6/6–10/10–20/20–40°: NOAA 77/181.2=0.43/0.50/0.96/1.03/0.97; DPD 15/383.3=0.04/0.37/0.94/1.09/1.03; DPD stripped 0.02/0.32/0.84/1.03/0.99. NOAA 1977–96 0.56/0.55/1.01; 1997–2016 0.14/0.37/0.84; DPD halves 0.02/0.33/0.98 and 0.06/0.43/0.89. NOAA 1977–96 core births 69/3,752, live group ends <=1 d after in 35% (RGO 16%). Atlantic Knox <750 km/<3 d: 1900–1965 4/11.8=0.34 (P 0.0035), 1966–2025 5/13.7=0.36; 1900–1965 <1,500 km 0.57. LS-3 recent-decay-within-5° share: RGO shell 0.468 (null 0.355) vs far 0.320 (0.254), raw 1.47, null-adjusted 1.32 vs 1.26.
- **Structures:** SPEC NULL SELECT (catalog-set core on identical days; renumbering; raw-vs-conditional null)
- **Methods / data on box:** notes/cycle98: gDPD1977–2016.txt (group lines: id, Up, Wp, U, W, B, L, LCM), dpd.py (prep/analyse engine for any catalog arrays; matched days; suffix strip), diag.py (core-birth timing/id diagnostics), ls2.py (reuses cycle88 knox()), ls3.py (recent-decay proximity with same-date null), prereg.md. Fetch: httpFetch with Range header in 250,000-byte chunks (new host honours Range).
- **Open / unexplained:** NOAA practice change ~1997; DPD merge rule vs NOAA-number dependence; shell position vs merge radius (H36.4); instrument vs rules.
- **Related:** E135,E131,E130,E126,E127,E133,E134,E128,E129
'''
k=k.rstrip('\n')+'\n'+rec
blocks=k.split('\n### ')
out=[]
for b in blocks:
    hdr=b.split(' |')[0].strip()
    if hdr in ('E135','E131','E130','E126','E127','E133','E134','E128','E129'):
        b=re.sub(r'(- \*\*Related:\*\*[^\n]*)', lambda m: m.group(1)+', E136 (added E136)', b, count=1)
    out.append(b)
open(K,'w').write('\n### '.join(out))
print('done',end)
