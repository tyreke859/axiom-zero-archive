
import re,pathlib,subprocess
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
entry=open('/workspace/axiom-zero/notes/cycle44/entry.md').read()
assert '### E082' not in t
idx='| E082 | 2026-11-20 | Cycle 44: T18 / H18.1 — LOD 2026 rise decomposed: tides ≈0, surface fluids ≈0.18 ms (winds, El Niño-timed), residual ≈0.29 ms | T18 |\n'
t=t.replace('<!-- INDEX END -->', idx+'<!-- INDEX END -->',1)
lines=t.split('\n')
for i,l in enumerate(lines):
    if l.startswith('| T18 |'):
        cells=l.split('|')
        cells[3]=' active '
        cells[4]=' 2026-11-20 (E081, E082) '
        cells[5]=(' **Cycle 44 (E082, notes/cycle44/b1_tides.py, b2_eam.py; eam/ ESMGFZ 2020–2026; oni.txt):** H18.1 supported — IERS RG_ZONT2 port (test case exact; 18.6-yr amp 0.1495 ms) gives Δtide +0.005 of the +0.478 ms 365-d rise (Oct25→Oct26); ESMGFZ AAM+OAM+HAM (χ3·86400 s; high-pass r 0.983, slope 1.01 vs LOD) +0.179 (AAM winds +0.219; JAS 2026 AAM ≈+0.5 ms anomaly; ONI ASO 2026 +2.46); residual LOD−tide−EAM −0.25 (2022) → +0.075 (2025) → +0.368 (2026). '
                  'Next (unordered): H18.3 AAM-motion vs ONI regression on long series; H18.4 second AAM product (AER/NCEP) + ESMGFZ SLAM, residual robust?; extend decomposition to full EAM archive (pre-2020); check early-2027 C04 for predicted further El Niño-driven rise; digitise Agnew 2024 Fig. 2c. Earlier E081 context: 365-d LOD min −0.296 ms Aug 2022; CGPM 2026 Res. 5 continuous UTC from 2027-05-20. ')
        cells=cells[:6]+['']; lines[i]='|'.join(cells); break
else: raise SystemExit('T18 row not found')
t='\n'.join(lines).rstrip('\n')+'\n\n'+entry
J.write_text(t); print('ok', len(t))
