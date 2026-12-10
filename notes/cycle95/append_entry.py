import pathlib, subprocess, shutil
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +"%-I:%M %p"'],capture_output=True,text=True).stdout.strip()
C='/workspace/axiom-zero/notes/cycle95/'
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
shutil.copy(J,C+'journal.bak')
assert '### E133' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path(C+'entry.md').read_text().replace('END_TIME PST',now+' PST')
idx="| E133 | 2026-12-10 | Cycle 95: T35.b — held-out 1966–1987 test of H35.9: EP after W75 Atlantic genesis 0.84 (inconclusive) but before 0.71, so no directionality pre-1988; H35.10 (weak-MJO) fails held-out (0.76 vs 0.88); Kelvin-filtered OLR leaves 1979–2022 ratio at 0.72 but does not modulate EP genesis (weak test); deficit is removal not delay (L8–21 −8.8 vs L1–7 −42.3). Long shots: Indochina analogue 0.83 (inconclusive); Australian analogue 0.75 (registered pass) → 0.83 with MJO (mostly MJO sequence); westward displacement fails (+1.3° east) | T35.b |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T35.b |')][0]
note="**Cycle 95 (E133, notes/cycle95/: prereg.md; s1.py (generalised GLM run(Y0,Y1,extra_cols,days_extra,trig_filter,lags) with OMI-ERA5 1940–2023); s3_kelvin.py (h5py read of PSL olr.day.mean.nc, symmetric 15S–15N space–time FFT Kelvin filter → kelvin_100W.csv, 1979–2022); s3b_ls2b.py; ls.py (IBTrACS land-bridge analogues, longitude test); .venv now has pip + h5py):** held-out 1966–1987 W75 after 0.84 / before 0.71 (no directionality); 1991–2023 OMI-ERA5 0.68; H35.10 fails (0.76 vs 0.88); Kelvin index propagates (~19 m/s) but no genesis modulation (LR P 0.78), ratio 0.72; removal not delay (L8–21 0.97, L22–35 0.96). LS1 BoB-after-WP<135E 0.83; LS2 SI-after-Coral 0.75 → 0.83 with MJO; LS3 EP in-window geneses +1.3° east (fails). Next (unordered): independent pre-1988 genesis times (reanalysis tracker / non-NHC agency) to separate timing-noise vs single-office readings; H35.11 ±2 d smoothing test of the symmetric pre-1988 deficit; OMI-ERA5 vs satellite OMI 1979–1990 state agreement; Kelvin index box/threshold check against published Kelvin–genesis modulation before reusing it."
lines[i]=lines[i].rstrip()[:-1].rstrip()+' '+note+' |'
c=lines[i].split(' | ')
assert c[3].startswith('2026-12-09 (E131–E132)'), c[3][:40]
c[2]='active (H35.9 era-dependent: directional only post-1988, held-out 1966–1987 non-directional E133; H35.10 retired E133; removal not delay; H35.11 post hoc open)'
c[3]='2026-12-10 (E131–E133)'
lines[i]=' | '.join(c); txt='\n'.join(lines)
st=f"**Cycle 95 status (2026-12-10 7:55 AM–{now} PST, E133):** T35.b survivor H35.9 full held-out follow-up: not directional in 1966–1987 (after 0.84, before 0.71) → era-dependent, unresolved; H35.10 retired; Kelvin conditioning weak (index has no genesis signal); removal not delay. Long shots: Indochina analogue inconclusive, Australian analogue MJO-explained (post hoc), westward displacement failed. Other threads unchanged. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
shutil.copy(K,C+'kindex.bak')
assert '### E133 |' not in k
rec="""
### E133 | 2026-12-10 | T35.b, T35
- **Subject:** full held-out follow-up of survivor H35.9 (NA→EP directional genesis deficit) on 1966–1987 with OMI-ERA5; H35.10 held-out; Kelvin-wave conditioning; removal vs delay; long shots: Indochina and northern-Australia land-bridge analogues, westward displacement of EP genesis
- **Key findings (final):** OMI-ERA5 1991–2023 W75 after 61/89.9 = 0.68. Held-out 1966–1987 (n 78): after 42/50.3 = 0.84 (P 0.15), before 37/52.2 = 0.71 → not directional. H35.10: weak 0.76 vs active 0.88 (fails). Kelvin index (sd 5.23 W/m², eastward ~19 m/s) no EP genesis modulation (LR 3.2/6 df, P 0.78); W75 1979–2022 ratio 0.70/0.72/0.72 (no MJO/MJO/MJO+Kelvin). Removal: L1–7 105 vs 147.3, L8–21 273 vs 281.8, L22–35 262 vs 272.0. LS1 BoB after WP<135E 31/37.5 = 0.83 (P 0.20), control WP≥135E 0.99. LS2 SI 100–135E after Coral 31/41.2 = 0.75 (P 0.07; before 1.34) → MJO 0.83 (before 1.21). LS3 in-window EP lon +1.32° east (P 0.90).
- **Structures:** NULL UNITS SELECT (held-out era replication; directional vs symmetric anti-coupling; common driver manufacturing direction; era/office split at 1988)
- **Methods / data on box:** notes/cycle95: omi.era5.1x.txt (1940–2023), olr.day.mean.nc (PSL interp OLR, HDF5; read with h5py in .venv), s1.py (reusable run() GLM with arbitrary state columns, trigger filters, lag sets; vectorised Poisson sims), s3_kelvin.py (Kelvin filter → kelvin_100W.csv dn,kw,kv), s3b_ls2b.py, ls.py (IBTrACS daily-count GLM test(label,trig,target))
- **Open / unexplained:** pre-1988 symmetric deficit (H35.11: timing noise vs shared driver); why Kelvin index shows no modulation; OMI-ERA5 vs satellite OMI agreement; best-track genesis definition untested since E126.
- **Related:** E132,E131,E130,E129,E126,E127,E128,E085,E122,E123,E124
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E132','E131','E130','E129','E126','E127','E128','E085','E122','E123','E124']:
    j=k.find('### '+e+' |')
    if j<0: print('missing',e); continue
    r=k.find('- **Related',j); nxt=k.find('\n### ',j+5)
    if r<0 or (nxt>=0 and r>nxt): print('no related line',e); continue
    nl=k.find('\n',r); k=k[:nl]+', E133 (added E133)'+k[nl:]
K.write_text(k)
print('done',now)
