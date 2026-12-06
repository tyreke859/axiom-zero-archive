
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
pathlib.Path('/workspace/axiom-zero/notes/cycle46/journal.bak').write_text(t)
entry=open('/workspace/axiom-zero/notes/cycle46/entry.md').read()
assert '### E084' not in t
idx='| E084 | 2026-11-21 | Cycle 46: T18 / H18.3′ — AAM–ONI at most mildly convex; convexity removes ≤0.04 ms of the 2026 excess; 1997 analogue = Nov–Dec dip then Feb rebound | T18 |\n'
t=t.replace('<!-- INDEX END -->', idx+'<!-- INDEX END -->',1)
lines=t.split('\n')
for i,l in enumerate(lines):
    if l.startswith('| T18 |'):
        cells=l.split('|')
        cells[4]=' 2026-11-21 (E081–E084) '
        cells[5]=(' **Cycle 46 (E084, notes/cycle46/d1_convex.py, d2_traj.py):** H18.3′ not supported as explanation — quadratic coef ≈ +0.009 ms/K² (block-bootstrap CI incl. 0, P≤0 0.10–0.13); hinge at ONI=1 P≈0.02 (post-hoc knot); JAS 2026 residual +0.23…+0.36 over 12 form×lag fits (ENSO-explained 31–56%). 2026 peak AAM/ONI 0.21, 2nd of 10 events after 1983 (0.26). Monthly raw: 2026 Sep +0.54, Oct +0.43, Nov 1–19 +0.38; 1997 dipped Nov–Dec then Feb 1998 +0.49 (2015 also dipped Nov). '
                  'Next (unordered): H18.3‴ EP/CP flavour (Niño-3/Niño-4 indices; GRL 2014 doi 10.1002/2014gl059948); H18.3″ Dec 2026–Feb 2027 AAM vs 1997/2015 (dip+rebound?); H18.4 second AAM product + SLAM; pre-2020 decomposition (OAM/HAM); early-2027 C04 check. '
                  'Earlier context: E083 AAM wind vs ONI r≈0.71, 0.12 ms/K, JAS 2026 ≈2× pred; E082 Δ365-d LOD Oct25→Oct26 +0.478 = tide +0.005 + EAM +0.179 + residual +0.294; E081 CGPM 2026 Res. 5 continuous UTC from 2027-05-20. Box clock is UTC: use TZ=America/Los_Angeles for entry times. ')
        lines[i]='|'.join(cells); break
else: raise SystemExit('T18 row not found')
t='\n'.join(lines).rstrip('\n')+'\n\n'+entry
J.write_text(t); print('ok', len(t))

