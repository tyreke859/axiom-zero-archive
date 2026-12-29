#!/usr/bin/env python3
"""E180 archive update: append entry, add T47 open-thread row, append index record, add E180 to related entries, tags, numbers rows. Append-only."""
import re
J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'; NUM='/workspace/axiom-zero/notes/numbers-index.csv'
entry=open('/workspace/axiom-zero/notes/cycle142/entry.md').read().strip()
j=open(J).read()
if '## E180 —' not in j:
    j=j.rstrip()+'\n\n'+entry+'\n'
t47=('| T47 | Archive-wide calibration axes (cross-investigation, opened E180): can unrelated archive sequences and the archive\'s own statistical record be placed on shared non-T45 axes — hidden-clock index Λ(m)=Var(S_m)/(m·Var) and nonsense-period placebo false-positive rate — that expose observation selection and predict where naive significance misleads? '
     '| active (opened E180; H47.2 \'temporal Lindemann\' law FALSIFIED [hearts CV 0.03–0.11 but Λ64 7.5–38.4]; H47.4 conserved-slow-drift law FALSIFIED [slope −0.70 vs −2]; primes follow Montgomery–Soundararajan Fano [χ²=20.1/15 cells; Cramér off ≥23.5 SE]; '
     '**H47.3b SURVIVOR**: Daisy/Grand lunar-synodic Rayleigh excess [Z 180.6/22.4, rank 0/300] is moonlight-visibility selection [day Z 0.19/0.40, night 555.6/49.3, night share 0.12→0.34 new→full]; H47.1 journal z-values show no threshold bunching once stated thresholds are removed; post-E161 reporting regime share>5σ 0.05→0.36) '
     '| 2026-12-28 (E180) '
     '| (1) H47.3b full follow-up: Daisy M2 rank 0.003 night/day split (lunar-day alias test); rank other GeyserTimes geysers by webcam/night dependence and predict lunar Z from night-share modulation; replicate on an instrument-detected catalog (e.g. USGS/YVO temperature-logger eruption times if obtainable) where the law predicts no lunar excess. (2) H47.2c Old Faithful Λ estimator conflict (block 0.71 vs lag-sum 0.95): run-length-matched shuffle null. (3) H47.1b extract N with each z to test whether post-E161 |z| inflation is √N. (4) Apply the nonsense-period + day/night audit to every earlier periodic/lunar/time-of-day claim (E080, E095, E142–E149). Scripts: notes/cycle142/. |')
lines=j.split('\n')
if not any(l.startswith('| T47 |') for l in lines):
    for i,l in enumerate(lines):
        if l.startswith('| T45 |'):
            lines.insert(i+1,t47); break
    else: raise SystemExit('T45 row not found')
open(J,'w').write('\n'.join(lines).rstrip('\n')+'\n')

ki=open(K).read()
rec='''### E180 (2026-12-28 PT, Cycle 142) — T47 (new; cross-cutting T05, T10, T17, T22, T28, T33, T39, T41; geysers, cardiology, number theory, the archive itself)
- **Subject:** Archive-wide calibration axes, deliberately non-T45: journal z-value caliper self-audit (H47.1); hidden-clock index Λ(m) across geysers, Fantasia hearts, M≥5.5 quakes, Riemann zeros, primes ('temporal Lindemann' law H47.2; prime-count Fano vs Montgomery–Soundararajan H47.2b); the Moon as a universal placebo with nonsense-period calibration and a decisive moonlight-visibility test (H47.3/H47.3b); conserved-slow-drift law for hearts (H47.4).
- **Key findings (final):**
  - **H47.1:** first-pass caliper 'bunching' above |z|=1.96/3/5 (P 0.0023/0.0027/7e-5) was a parsing artefact of stated thresholds; refined (2-decimal, non-round) and deduplicated values show none (1.96: 14 below vs 7 above; 3.0: 13 vs 15; ±0.2). Reporting regime change: unique decimal z share >5σ 0.05 (E001–E160, n=38) vs 0.36 (E161–E179, n=459).
  - **H47.2 FALSIFIED:** all 11 sequences with CV<0.15 (10 hearts Λ64 7.5–38.4; Old Faithful Λ12 0.712) violate 'CV<0.15 ⇒ Λ<0.5'. Zeros Λ100=0.0124 (hyperuniform), primes Λ100=0.627, quakes Λ100=3.84. Spearman(CV,Λ4)=−0.917 across classes but −0.14 without hearts (composition); within hearts −0.83 (p 0.003).
  - **H47.2b:** prime-count Fano in windows H=h·log x (x 2e6–1.1e8, h 4–1024) matches MS (log(x/H)+B)/log x, B=1−C₀−log2π, χ²=20.1 on 15 cells; Cramér misses by ≥23.5 SE (calibration of known theory; my P2c Cramér prediction was wrong).
  - **H47.3/H47.3b SURVIVOR:** naive Rayleigh FPR at 300 nonsense periods 20–40 d: quakes 0.43 (0.00 declustered), Old Faithful 0.26, Daisy 0.34. Daisy synodic Z=180.6 and Grand 22.4 (rank 0/300) are moonlight-visibility selection: day 10–16 h Z 0.19/0.40, night 21–05 h Z 555.6/49.3 peaking at full moon; Daisy night share 0.120 (new) → 0.337 (full). Old Faithful night share flat 0.198–0.217; tidal null replicates Hurwitz et al. 2014 out of sample.
  - **H47.4 FALSIFIED:** log Λ64 vs log CV slope −0.70 (law −2); slow and fast RR variability covary (r=0.85), both lower in elderly, fast more so.
- **Structures:** SELECT NULL SCALE LONGMEM PERIOD SPEC
- **Methods / data on box:** notes/cycle142/: prereg.md, ls1_archive_specimen.py, ls2_hidden_clock.py, ls3_placebo_and_primes.py, ls3b_moonlight_test.py, ls4_slow_drift.py, *.out, ls2_results.json, ls3_results.json, ls2b_primes.json, quake_times.npy, geyser_*.npy, entry.md, update_archive.py; .venv recreated (scipy 1.18.1).
- **Open / unexplained:** Daisy M2 rank 0.003 (lunar-day visibility alias?); Old Faithful Λ estimator conflict (0.71 block vs 0.95 lag-sum); cause of post-E161 |z| inflation (√N vs effect size); prime Fano residual sign flip between x≈2e7 and 1.1e8.
- **Related:** E142, E143, E144, E080, E095, E043, E058, E108, E123, E124, E122, E119, E120, E125, E126, E178, E179, E029
'''
if '### E180 (' not in ki:
    for tgt in ['E142','E143','E144','E080','E095','E043','E058','E108','E123','E124','E122','E119','E120','E125','E126','E178','E179','E029']:
        m=re.search(r'^### '+tgt+r'\b',ki,re.M)
        if not m: print('no record',tgt); continue
        idx=m.start(); nxt=ki.find('\n### E',idx+5); blk=ki[idx:nxt] if nxt!=-1 else ki[idx:]
        if 'E180' in blk: continue
        nb,n=re.subn(r'(- \*\*Related(?: entries)?:\*\* [^\n]*)',r'\1, E180',blk,count=1)
        if n==0: nb=blk.rstrip('\n')+'\n- **Related:** E180 (added by E180)\n'
        ki=ki[:idx]+nb+(ki[nxt:] if nxt!=-1 else '')
    # recurring structures: append E180 to tag rows
    for tag in ['SELECT','NULL','SCALE','LONGMEM','PERIOD','SPEC']:
        def f(m):
            cells=m.group(0).split('|')
            if 'E180' in cells[5]: return m.group(0)
            cells[3]=' %d '%(int(cells[3].strip())+1)
            cells[5]=cells[5].rstrip()+', E180 '
            return '|'.join(cells)
        ki=re.sub(r'^\| '+tag+r' \|[^\n]*$',f,ki,count=1,flags=re.M)
    # thread glossary row
    ki=re.sub(r'(\| T34 \|[^\n]*\n)',r'\1| T47 | archive-wide calibration axes: hidden-clock index Λ(m), nonsense-period placebo, moonlight-visibility selection, journal self-audit (opened E180) | E180 |\n',ki,count=1)
    ki=ki.rstrip()+'\n'+rec
    open(K,'w').write(ki)
rows=['E180,T47,2026-12-28,Daisy lunar-synodic Rayleigh Z (all hours; GeyserTimes 2016-2025),180.65,day 0.19 / night 555.56,Z,other,yes,final,,,180.65,180.65',
'E180,T47,2026-12-28,Daisy night share of logged eruptions new vs full moon octant,0.120,0.337,fraction,other,yes,final,,,0.120,0.337',
'E180,T47,2026-12-28,naive Rayleigh FPR at nonsense 20-40 d periods M5.5 quakes,0.43,declustered 0.00,fraction,other,yes,final,,,0.0,0.43',
'E180,T47,2026-12-28,prime-count Fano vs MS chi2 over 15 cells,20.1,15 cells,chi2,other,yes,final,,,20.1,20.1',
'E180,T47,2026-12-28,Riemann zeros hidden-clock index Lambda(100),0.0124,,ratio,other,yes,final,,,0.0124,0.0124',
'E180,T47,2026-12-28,Old Faithful within-run Lambda(12),0.712,lag-sum 0.95,ratio,other,yes,final,,,0.712,0.949',
'E180,T47,2026-12-28,heart slope log Lambda64 vs log CV,-0.70,law -2,slope,other,yes,final,,,-0.70,-0.70',
'E180,T47,2026-12-28,journal share of unique decimal z>5 E161-E179 vs E001-E160,0.36,0.05,fraction,other,yes,final,,,0.05,0.36']
num=open(NUM).read()
if 'E180,' not in num:
    open(NUM,'a').write(('' if num.endswith('\n') else '\n')+'\n'.join(rows)+'\n')
print('ok')
