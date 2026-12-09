import pathlib, subprocess, shutil
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
shutil.copy(J,'/workspace/axiom-zero/notes/cycle92/journal.bak')
assert '### E130' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle92/entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E130 | 2026-12-09 | Cycle 92: T35 — H35.7 follow-up finds a grid bias in E129's cross-basin null (geneses on a 6-h grid, null re-dated off-grid: 0–1 d ratios ×0.875 too low). Fixed: NA–EP 1988–2025 0–1 d 0.82 (P 0.046), SI–SP JTWC 0.89 (n.s.; E129's 0.73 withdrawn). Office natural experiment (EPHC before 1988): pre-era 1.00 (fits designation, but confounded with data quality); SH regional agencies, different offices 0.67 (P 0.01, against designation). H35.7 weak/unresolved. Long shots fail: weekly cycle in TC genesis (4 agencies) and M≥7; office-load effect (0.72 vs 0.86, needed 0.15 gap) |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T35 |')][0]; l=lines[i]
old='| active (H35.4 partly supported E128; H35.7 cross-basin 0–1 d deficit = SURVIVOR-type post-hoc lead, needs pre-registered held-out test; H35.5/H35.6 untested) | 2026-12-08 (E126–E129) |'
assert old in l
l=l.replace(old,'| active (H35.4 partly supported E128; H35.7 followed up E130: weakened after grid-bias correction, unresolved; H35.8 new; H35.5/H35.6 untested) | 2026-12-09 (E126–E130) |',1)
note="**Cycle 92 (E130, notes/cycle92/: prereg.md, s1c.py, s2c.py, s3.py/s3c.py, ls3.py; HURDAT2 files; sh_gen.csv):** grid-bias correction: season-swap null must re-date by whole 6-h steps (round(4·Δy·365.2422)/4); E129 0–1 d ratios were ×0.875 low. Fixed null, ≥1,500 km 0–1 / 1–3 / 3–7 d: NA–EP 1988–2025 0.82 (P 0.046) / 0.83 / 1.00; 1966–1987 (EPHC era) 1.00 / 0.79 / 0.82; SH JTWC 0.89 (P 0.22); SH regional different offices 0.67 (P 0.010, all at ≥4,000 km), same office 1.07 (n 8). Weekly cycle nulls (TC 4 agencies, M≥7). Next (unordered): H35.8 (1–3 d cross-basin deficit with Tokyo WP vs NHC/fixed null); definition-independent genesis (reanalysis tracker / first Dvorak T2.5) for NA–EP and SH; check pre-1988 timing quality via within-basin Knox core depth by era; audit older threads for continuous-shift nulls on gridded data."
lines[i]=l.rstrip()[:-1].rstrip()+' '+note+' |'
txt='\n'.join(lines)
st=f"**Cycle 92 status (2026-12-09 7:54 AM–{now} PST, E130):** T35 survivor H35.7 followed up: E129 null had a 6-h grid bias (corrected); H35.7 weakened and unresolved (office test passes for designation on confounded NA–EP, fails on SH regional agencies). Long shots (weekly cycles in TC genesis and M≥7; office-load) fail. Other threads not touched. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
shutil.copy(K,'/workspace/axiom-zero/notes/cycle92/kindex.bak')
assert '### E130 |' not in k
rec="""
### E130 | 2026-12-09 | T35, T33, T34, T28
- **Subject:** full follow-up of H35.7 (cross-basin 0–1 d TC genesis deficit) via the EPHC→NHC 1988 office change and SH regional-agency genesis; long shots: weekly cycle in TC genesis and M≥7 catalog; deficit vs office load
- **Key findings (final):** grid bias: geneses on 6-h grid, continuous re-dating null → |dt|<1 d ratio ×0.875 (|dt|<3 d ×0.958); expected counts 101.9→88.3, 45.1→39.1, 65.5→56.4 when fixed. Fixed null ≥1,500 km 0–1/1–3/3–7 d: NA–EP 1988–2025 0.82 (P 0.046)/0.83 (0.013)/1.00; 1966–1987 1.00/0.79 (0.024)/0.82 (0.011); lag-shape R pre 1.22 [0.88,1.62], post 0.82 [0.63,1.04]. NA–CP 0–1 d 1/3.3, 3/7.2. SH 1981–2025: JTWC 0.89 (P 0.22); regional different-office 38/56.4=0.67 (P 0.010; all ≥4,000 km), same office 8/7.5. Load: busy 0.72 vs quiet 0.86. Weekend share: NHC 0.280 (n 1,156), JTWC WP 0.291, JTWC SH 0.271, Tokyo 0.292, M≥7 0.292 (n 1,621) / 0.298 (n 729); all p ≥ 0.27.
- **Structures:** NULL UNITS SELECT SPEC (resolution-mismatched null; designation-vs-physics; definition dependence)
- **Methods / data on box:** notes/cycle92: prereg.md (2 addenda + LS-3), s1c.py (HURDAT2 parser → na_gen.csv/ep_gen.csv; on-grid season-swap null), s2c.py (season-block bootstrap of lag shape), s3.py (IBTrACS SH regional-agency genesis → sh_gen.csv), s3c.py (office-pair split, distance split), ls3.py; biased versions s1.py/s2.py/s3b.py kept for the record
- **Open / unexplained:** SH regional vs JTWC disagreement for the same storms; pre-1988 timing quality; 1–3 d deficit in both NA–EP eras (H35.8); older threads not audited for continuous-shift nulls on gridded data.
- **Related:** E129,E126,E127,E128,E125,E121,E118
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E129','E126','E127','E128','E125','E121','E118']:
    j=k.find('### '+e+' |')
    if j<0: print('missing',e); continue
    r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
    if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
    nl=k.find('\n',r); k=k[:nl]+', E130 (added E130)'+k[nl:]
K.write_text(k)
print('done',now)
