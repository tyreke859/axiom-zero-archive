import re
J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'; D='/workspace/axiom-zero/notes/cycle107/'
j=open(J).read(); k=open(K).read()
open(D+'journal.bak','w').write(j); open(D+'kindex.bak','w').write(k)
assert '### E145' not in j
L=j.split('\n')
i=[x for x,l in enumerate(L[:200]) if l.startswith('| E144 |')][0]
L.insert(i+1,"| E145 | 2026-12-14 | Cycle 107: T40 survivor follow-up — ComCat local-time dependence of Mw assignment passes its registered GK-declustered test (LT|UT P 0.0084) but is fragile: at M≥5.0 (not detection), era-localised (2007–13, 2021–23), shrinks under fine strata (power-checked); GCMT not independent (≈60% of Mw are GCMT/HRV Mwc); long shots fail: detection artefact, land/ocean station noise, Denver office clock, solar-time mechanism mix (GCMT thrust share P 0.64); T41 opened (cross-catalog composition/clustering diagnostic) | T40, T41 |")
n=0
for x,l in enumerate(L):
    if l.startswith('| T40 |'):
        c=l.split(' | ')
        c[2]='active (opened E144; registered declustered test passed E145, post hoc fragile/possibly compositional; very low prior)'
        c[3]='2026-12-14 (E144–E145)'
        L[x]=' | '.join(c).rstrip(' |')+" **Cycle 107 (E145, notes/cycle107/load.py (GK on cycle100 files → arrays.npz), s2_models.py, s3_gcmt.py, s5_era.py, s7_strata.py, s9b_power_scaled.py, s8_ls5_mech.py; GCMT jan76_dec20.ndk on box):** F1 passes: GK-declustered, 0.1-mag + 10° cell + block controls, LT|UT LR 13.7 P 0.0084, PM−AM +0.008; 06–09 h LT lowest (0.169 vs ~0.18). LS-A detection artefact fails (effect at M≥5.0 P 0.035, where counts are flat); LS-B land/ocean fails (ocean larger); LS-C GCMT inclusion P 0.081 (and NOT independent: ≈60% of us Mw at M5–5.5 are mwc gcmt/hrv); LS-D Denver clock fails. Post hoc: era-localised (decl M5–5.5 morning z 2007–13 −2.53, 2021–25 −1.87, others ≈0); permuting within cell×block×mag strata z −0.21 (injected same-size effect would give ≈−1.3; ratio shrinks 0.69→0.16 with finer strata). Next (unordered): H40.5 stricter declustering (GK windows ×2 or Reasenberg) and hold out 2010/2011/2021–23 — prediction P>0.05 if residual aftershocks; H40.4 GCMT inclusion vs LT within cell×year; a third catalog outside the moment-tensor chain; per-event mb–Mw pairs to test LT bias of mb. No survivor pending. |"
        n+=1; t40=x
assert n==1
L.insert(t40+1,"| T41 | Cross-investigation (E095 × E130 × E144-LS4 × E145): marginal time-of-day / periodic effects in event catalogs that come from between-stratum composition or residual clustering rather than within-stratum dependence — can one diagnostic (observed z ÷ injected-effect z as strata get finer, with clustering-aware nulls) sort the archive's periodic signals into 'within-stratum' vs 'compositional'? | open (opened E145; real shared statistical structure, not yet a finding) | 2026-12-14 (E145) | **Opened E145 (notes/cycle107/s7_strata.py, s9_power.py, s9b_power_scaled.py — reusable: permutation within strata + injected-pattern power check).** ComCat Mw LT effect: ratio 0.69 (block) → 0.16 (cell×block×mag). Next (unordered): apply the same diagnostic to (1) the CNEOS PM excess of velocity solutions (T39; prediction if real selection: ratio stays ≈1 across cell/era/energy strata), (2) E095 lunar-phase earthquake signal, (3) E080 lunar births (expect null throughout). Drop if the diagnostic cannot distinguish a known within-stratum injected effect from a known compositional one in simulation. |")
L.append(open(D+'entry.md').read().rstrip('\n'))
open(J,'w').write('\n'.join(L)+'\n')
# knowledge index
rec='''

### E145 | 2026-12-14 | T40, T41 (new), T39, T38, T33, T22, T37
- **Subject:** T40 survivor follow-up: ComCat local-time dependence of Mw assignment with GK declustering and fine controls; mechanism long shots (detection artefact, land/ocean station noise, GCMT inclusion, Denver office clock); bold long shot on solar-time modulation of focal-mechanism mix (GCMT 1976–2020)
- **Key findings (final):** ComCat 181,601 events → GK mainshocks 75,510; analysis us 4.5–5.5 n 167,056 (decl 66,487). F1 decl LT|UT LR 13.7 P 0.0084, UT|LT P 0.038, PM−AM +0.0083; 3-h bins 0.179/0.182/0.169/0.182/0.191/0.184/0.186/0.185. Count chi2/df by M band 4.24/2.28/1.05/0.39. M≥5.0 decl P 0.035 (PM−AM +0.022); M<5.0 P 0.12. Land LR 8.9 P 0.063, ocean LR 5.2 P 0.27 (ocean PM−AM +0.016 > land +0.003). GCMT match 0.717, LT|UT P 0.081 (PM 0.724/AM 0.710); us Mw at M5–5.5 sources mwc/gcmt 5,926, mww/us 5,883, mwc/hrv 4,688. Denver|UT P 0.43. Era morning z (decl M5–5.5) +0.15/−2.53/+0.15/−1.87. Strata permutation z (03–09 h): −0.21 (cell×block×mag), −0.81, −1.54 (cell), −0.59, −1.79 (block); scaled-injection expectation −1.28/−2.14/−2.55/−1.72/−2.59. GCMT shallow Mw≥5.3 decl n 13,369, thrust 0.392; LT P 0.64, UT P 0.80. Verdicts: F1 pass; LS-A fail; LS-B fail; LS-C fail (and not independent); LS-D fail; LS-E fail.
- **Structures:** SELECT NULL CLUSTER (composition/Simpson; clustering inflation of periodic signals; provenance overlap between catalogs)
- **Methods / data on box:** notes/cycle107: prereg.md (+addendum 1), load.py (GK on cycle100 ComCat files), arrays.npz, s2_models.py (cell-FE logistic LR tests), s3_gcmt.py (ComCat–GCMT matching), gcmt_hit.npy, jan76_dec20.ndk (GCMT 1976–2020), s4_posthoc.py (magSource), s5_era.py, s6_concentration.py, s7_strata.py (within-strata permutation), s9_power.py / s9b_power_scaled.py (injected-pattern power check), s8_ls5_mech.py (GCMT ndk parser incl. T/N/P plunges, Mw, GK on GCMT), *.out
- **Open / unexplained:** why the 2007–13 and 2021–23 morning deficits; residual aftershocks vs processing (H40.4/H40.5); possible LT bias of mb; third catalog outside moment-tensor chain.
- **Related:** E144,E095,E130,E142,E143,E137,E138,E121,E080
'''
open(K,'w').write(k.rstrip('\n')+rec)
