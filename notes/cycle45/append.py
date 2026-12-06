
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
entry=open('/workspace/axiom-zero/notes/cycle45/entry.md').read()
assert '### E083' not in t
idx='| E083 | 2026-11-21 | Cycle 45: T18 / H18.3 — 2026 AAM wind anomaly ≈2× the ONI-linear prediction (0.12 ms/K, r≈0.7); 2nd-largest since 1979 after 1983; 1997 had a similar onset excess | T18 |\n'
t=t.replace('<!-- INDEX END -->', idx+'<!-- INDEX END -->',1)
lines=t.split('\n')
for i,l in enumerate(lines):
    if l.startswith('| T18 |'):
        cells=l.split('|')
        cells[4]=' 2026-11-21 (E081–E083) '
        cells[5]=(' **Cycle 45 (E083, notes/cycle45/c1_load.py…c5_rank.py; eam/ ESMGFZ AAM 1976–2026; qbo.u30.index):** H18.3 not supported — AAM wind term vs ONI 1979–2025: r≈0.71, 0.12 ms/K, ONI leads ~1 mo; JAS 2026 obs +0.47 (detr +0.52) vs pred +0.23 (resid +0.24, ≥ in 0.9% of months; resid autocorr 0.85 at 1 mo); +QBO u30 pred +0.29 (lag-dependent); 12-mo mean rise obs +0.23 vs ONI-linear +0.10; 1997 Jun–Sep resid +0.13…+0.22 (analogue). Reproduces Corvec (scorvec.com/torque-enso.html) 0.73e25/K and "2× / 2nd after 1983". '
                  'Next (unordered): H18.3′ convexity (quadratic / ONI>1.5 split, block bootstrap); H18.3″ Nov 2026–Feb 2027 AAM vs 1997 trajectory (early peak?); H18.4 second AAM product + SLAM; pre-2020 full decomposition (OAM/HAM archives); early-2027 C04 check. Note: .venv missing, system python3+numpy works. '
                  'E082 context: Δ365-d LOD Oct25→Oct26 +0.478 = tide +0.005 + EAM +0.179 (winds +0.219) + residual +0.294; residual −0.25 (2022) → +0.37 (2026). E081: CGPM 2026 Res. 5 continuous UTC from 2027-05-20. ')
        lines[i]='|'.join(cells); break
else: raise SystemExit('T18 row not found')
t='\n'.join(lines).rstrip('\n')+'\n\n'+entry
J.write_text(t); print('ok', len(t))
