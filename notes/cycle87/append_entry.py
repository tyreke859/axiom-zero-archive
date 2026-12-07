import pathlib, subprocess
now=subprocess.run(['bash','-c','TZ=America/Los_Angeles date +%-I:%M'],capture_output=True,text=True).stdout.strip()
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E125' not in txt and '<!-- INDEX END -->' in txt and '### Thread notes\n' in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle87/entry.md').read_text().replace('END_TIME',now+' PM' if now.startswith('12') or int(now.split(':')[0])<8 else now+' AM').replace(' PM PST',' PM PST').replace(' AM PST',' AM PST')
idx="| E125 | 2026-12-07 | Cycle 87: T29 — steep places Zipf (≈1.42 >100k) is carried by non-core places (ζ 2.31, 63% of places at 100–200k); largest place per metro ζ 1.02 ≈ metros; core share falls with metro size (β 0.15). Long shots: storm counts not underdispersed after AMO+ENSO (fails; hurricanes post-hoc lead); zeros' window-1 crossover offset is a sampling artefact (fixed t grid 5.92 at all heights); GMST τc 8 yr robust (monthly 8.3) |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
lines=txt.split('\n')
def upd(tid,old_date,new_date,note):
    i=[k for k,l in enumerate(lines) if l.startswith('| '+tid+' |')][0]
    l=lines[i]
    if old_date and old_date in l: l=l.replace(old_date,new_date,1)
    lines[i]=l.rstrip()
    if lines[i].endswith('|'): lines[i]=lines[i][:-1].rstrip()+' '+note+' |'
    else: lines[i]+=' '+note
upd('T29','| 2026-12-07 (E112–E113; E124 long shot) |','| 2026-12-07 (E112–E113, E125; E124 long shot) |',"**Cycle 87 (E125, notes/cycle87/ls1.py, ls1b.py; joins cycle74 sub-est2023 157 rows to cbsa.csv counties — county codes need zfill(5)):** H29.5 supported in its suburban form: largest place per metro ζ 1.02±0.08 (>100k, n 161) ≈ MSAs 0.97; all places 1.42; non-core places ζ 2.31±0.18, 63% of places at 100–200k, 6% ≥800k; core share ∝ MSA^−0.153 (95% 0.10–0.21). Next, unordered: H29.6 (suburbs capped by neighbours: per-MSA max non-core size vs incorporated places per capita); OMB principal-city cross-check; test whether bigger MSAs' extra counties mechanically lower core share.")
upd('T34','| 2026-12-07 (E122–E124) |','| 2026-12-07 (E122–E125) |',"**Cycle 87 (E125, notes/cycle87/ls3.py, ls3b.py, ls3c.py, ls4.py):** window-1 s*_t offset resolved as a sampling artefact: M_100 sampled at the zeros reproduces zeros' s*_t at 18 windows to ≤0.7%; on a fixed t grid (dt 0.05) s*_t = 5.921/5.923/5.922 at t 4.4e4/2.6e5/1.1e6 (threshold −0.40), vs measured 5.41→5.75. GMST τc not resolution-limited (annual fine grid 8 yr, monthly 8.33 yr; monthly coarse grid 7.0). Rule of thumb (2 cases): recheck any crossover read within ~10 samples at finer resolution. No survivor pending.")
upd('T30','| 2026-12-04 (E114–E116) |','| 2026-12-07 (E114–E116; E125 long shot) |',"**E125 long shot (notes/cycle87/ls2.py):** >2-day storm counts 1966–2022 Poisson-like after AMO+Niño3.4 (D 1.10, P 0.72; pre-registered underdispersion fails). Post hoc lead H30.6: hurricanes D 0.75–0.78 (P 0.09–0.10), cf. Levin, Vecchi & Villarini EarthArXiv preprint (model-ensemble underdispersion). Needs pre-registered held-out test.")
txt='\n'.join(lines)
st=f"**Cycle 87 status (2026-12-07 11:52 AM–{now} PST, E125):** T29 H29.5 tested (suburban variant supported, core-share variant insufficient; H29.6 new); long shots: storm underdispersion (fail; H30.6 post-hoc lead), zeros window-1 offset (resolved: sampling artefact), GMST τc resolution (robust; bold counter-claim failed). No survivor pending full follow-up. No obligation to continue any thread.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt)
K=pathlib.Path('/workspace/axiom-zero/notes/knowledge-index.md'); k=K.read_text()
assert '### E125 |' not in k
rec="""
### E125 | 2026-12-07 | T29, T34, T30, T28, T33
- **Subject:** H29.5 core share vs suburbs in places Zipf; long shots: Atlantic storm-count dispersion after AMO+ENSO; zeros' window-1 crossover offset; GMST Haar τc resolution dependence
- **Key findings (final):** 386 metro MSAs: core share slope −0.153±0.027 (β 95% 0.10–0.21); Hill >100k cores 1.022±0.081 (n161), all places 1.421, MSA matched rank 0.972, non-core 2.305±0.182 (n161); all−cores +0.40 (90% 0.23–0.58), +0.44 at 50k; non-core share 0.63 (100–200k) → 0.06 (≥800k); n(≥50k places) ∝ MSA^0.60. Storms >2 d 1966–2022 D 1.376 (trend), 1.099 (+AMO+Niño, P 0.72); hurricanes 0.754 (P 0.096, post hoc). Zeros s*_t (thr −0.40) 5.414→5.749 vs M_100 at zeros 5.407→5.758 (≤0.7% diff, 18 windows); fixed t grid 5.921/5.923/5.922. GMST τc annual fine 8 yr, monthly 8.33 yr, monthly coarse grid 7.0.
- **Structures:** MIXTURE UNITS SCALE SAMPLING NULL
- **Methods / data on box:** notes/cycle87: prereg.md, ls1.py (place→county→CBSA join; Hill + bootstrap; cbsa.csv STCOU needs zfill(5)), ls1b.py, ls1_diag.py (join coverage), ls2.py (Poisson GLM IRLS + simulated dispersion; AMO/Niño readers), ls3.py/ls3b.py/ls3c.py (s* for sampled vs fixed-grid prime sum; imports cycle86/sv.py), ls4.py (fine-grid and monthly Haar for GISTEMP)
- **Open / unexplained:** why non-core places cap at ~300–400k (H29.6); hurricane underdispersion lead (H30.6); dip in sampled s*_t near t 2.6e5 (sampling × prime-sum, not derived); core-share decline vs extra-counties definition artefact.
- **Related:** E112,E113,E124,E123,E122,E114,E115,E116,E121; same thread: E112,E113 (T29), E122–E124 (T34)
"""
k=k.rstrip('\n')+'\n'+rec
for e in ['E112','E113','E124','E123','E122','E114','E115','E116','E121']:
    j=k.find('### '+e+' |')
    if j>=0:
        r=k.find('- **Related:**',j); nl=k.find('\n',r); k=k[:nl]+', E125 (added E125)'+k[nl:]
    else: print('missing',e)
K.write_text(k); print('ok',now)
