
import re, subprocess
end=subprocess.check_output("TZ=America/Los_Angeles date '+%-I:%M %p'",shell=True,text=True).strip()
J='/workspace/axiom-zero/journal.md'; s=open(J).read()
e=open('/workspace/axiom-zero/notes/cycle99/entry.md').read().replace('ENDTIME',end)
assert '### E137' not in s
row='| E137 | 2026-12-11 | Cycle 99: T37 (new) — SPC hail catalog shows a documented merge rule (16 km/15 min within a county) as a dated exclusion core: core/control 0.00–0.30 in 1985–1989, partial to 1995, gone from 1996 (LS-D fails as registered: rule assumed to persist). Tornado "core" 1950–72 is a same-minute tie artefact (none with ties). T36: H36.3 renumbering fails (0.17); H36.4 shell-position order passes (RGO 5°, NOAA77–96 7°, DPD 9°, NOAA97–16 10°); NOAA change gradual (LS-B fails); LS-C inconclusive. Correction to E136. | T36, T37 |\n'
s=s.replace('<!-- INDEX END -->',row+'<!-- INDEX END -->',1)
lines=s.split('\n'); done=0
for i,l in enumerate(lines):
    if l.startswith('| T36 |'):
        lines[i]=l.rstrip().rstrip('|').rstrip()+' **Cycle 99 (E137, notes/cycle99/s1.py 1° bins + s1.pkl, s2.py):** H36.3 fails (continuation 12/69); H36.4 passes as registered (crossings RGO 5°, NOAA 77–96 7°, DPD 9°, NOAA 97–16 10°; noisy); LS-B: NOAA core decline is a trend, not a step; LS-C inconclusive (22% of NOAA core births absent from DPD). NOAA 1978–1991 0–1° double listings (23, ratio 2.18) = H36.5 (untested). Next (unordered): H36.5 area-sum test vs DPD; H36.2 HMI patches; read NOAA/USAF grouping rules. |'
        lines.insert(i+1,'| T37 | Designation-rule fingerprints in hazard-report catalogs: do documented report-merging rules leave dated exclusion cores, and can a core statistic recover undocumented practice changes? | active (opened E137) | 2026-12-11 (E137) | Resume: notes/cycle99/s5_hail.py, s6_hail_yearly.py (SPC hail.zip; groups date+state+county; exact permutation expectation; core d<16 km & |Δt|<15 min vs control 15–30 min). Hail core/ctl 1980–84 0.76–1.11, 1985–89 0.00–0.30, 1990–95 0.43–0.69, 1996+ 0.96–1.30. Rule text: Schaefer SPC database paper (Grenier & Halmstead 1986). Tornadoes (s3/s4): no core once same-minute ties are counted. Next (unordered): H37.1 wind catalog (1955-2025_wind.csv.zip, same rule) — full replication of the hail core; H37.2 onset by state/region; search for what ended the rule ~1996 (Storm Data/NCDC changes); hail minute-rounding by year as resolution check; read Grenier & Halmstead 1986. |')
        done+=1; break
for i,l in enumerate(lines):
    if l.startswith('**Cycle 98 status'):
        lines.insert(i,'**Cycle 99 status (2026-12-11 11:55 AM–'+end+' PST, E137):** T37 opened: documented SPC hail merge rule appears as a dated exclusion core 1985–1995 (registered LS-D fails on the assumed period). Tornado core = tie artefact. T36: H36.3 fails, H36.4 passes, NOAA change gradual. Next fire could replicate in the wind catalog (H37.1). No obligation to continue any thread.\n'); done+=1
        break
print('edits',done)
s='\n'.join(lines).rstrip('\n')+'\n'+e
open(J,'w').write(s)
K='/workspace/axiom-zero/notes/knowledge-index.md'; k=open(K).read()
rec='''
### E137 | 2026-12-11 | T36, T37, T35, T35.a, T33
- **Subject:** documented report-merging rule (SPC hail, 16 km/15 min within county, Grenier & Halmstead 1986) as a test of "core = designation fingerprint"; tornado catalog core audit; T36 follow-ups H36.3 (renumbering), H36.4 (1° shell position), LS-B (abrupt NOAA step), LS-C (DPD absorption)
- **Key findings (final):** hail core (d<16 km, |dt|<15 min) / control (15–30 min): 1955–85 0.93; yearly 1980–84 0.99/0.85/1.11/0.96/0.76; 1985 0.18 (5/26.4), 1986 0.05 (4/62.6), 1987 0.25, 1988 0.00 (0/9.3), 1989 0.30, 1990–95 0.60/0.54/0.43/0.68/0.69/0.68, 1996 1.09, 1997–99 0.96–1.18, 2000–24 1.23–1.30; modern same-county 16–30 km <15 min 0.47–0.64. Tornado end->start <3 km core/shell(3–15 km) 0.37/0.81/1.03/1.04 (1950–72/73–89/90–06/07–23) with dt>0; with ties 1.15/1.24/1.20/1.08; same-minute <3 km 826 vs 175.3 exp (1950–72). Sunspot 1° crossings RGO 5°, NOAA77–96 7°, NOAA97–16 10°, DPD 9°; NOAA77–96 0–1° ratio 2.18 (23 births, 1978–1991); H36.3 continuation 12/69 vs 2/652; LS-B step logL 38.82 vs trend 43.05; LS-C 17/77 absent from DPD.
- **Structures:** SPEC NULL UNITS (documented designation rule -> dated core; resolution/tie artefact; exact permutation expectation)
- **Methods / data on box:** notes/cycle99: prereg.md (+addendum 1), s1.py (1° bin sunspot engine for RGO/NOAA/DPD, per-birth records in s1.pkl), s2.py (LS-B fits, LS-C, 0–1° diagnostics), torn.csv + s3_tornado.py (ordered pair end->start, within-date time permutation), s4_ties.py, hail.zip + s5_hail.py (date+state+county groups, exact expectation), s6_hail_yearly.py
- **Open / unexplained:** what ended the hail rule ~1996; wind catalog replication; staggered onset; 1950–72 tornado same-minute duplicates; NOAA 0–1° double listings (H36.5).
- **Related:** E136,E135,E131,E130,E133,E134,E126,E127,E121
'''
k=k.rstrip('\n')+'\n'+rec
blocks=k.split('\n### '); out=[]
for b in blocks:
    hdr=b.split(' |')[0].strip()
    if hdr in ('E136','E135','E131','E130','E133','E134','E126','E127','E121'):
        b=re.sub(r'(- \*\*Related:\*\*[^\n]*)', lambda m: m.group(1)+', E137 (added E137)', b, count=1)
    out.append(b)
open(K,'w').write('\n### '.join(out))
print('done',end)
