
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
entry=open('/workspace/axiom-zero/notes/cycle47/entry.md').read()
assert '### E085' not in t
idx='| E085 | 2026-11-21 | Cycle 47: T18 / H18.3‴ — 2026 is the most eastern-Pacific El Niño since 1982 (N_CT +3.23), but flavour explains only ≈0.02–0.04 ms of the ≈0.3 ms AAM excess; OISST–ONI gap +0.3 K | T18 |\n'
assert '<!-- INDEX END -->' in t
t=t.replace('<!-- INDEX END -->', idx+'<!-- INDEX END -->',1)
lines=t.split('\n')
for i,l in enumerate(lines):
    if l.startswith('| T18 |'):
        cells=l.split('|')
        cells[4]=' 2026-11-21 (E081–E085) '
        cells[5]=(' **Cycle 47 (E085, notes/cycle47/e1_flavour.py, e2_resid.py; sstoi.txt, wk.txt):** H18.3‴ not supported as main explanation — 2026 most cold-tongue El Niño since 1982 (OISST N_CT ASO +3.23 vs 1997 +2.75; Oct N12 +5.25, N3 +4.16, N4 +1.20). Lag-1 fits 1982–2025: JAS26 AAM resid ONI +0.30 → OISST N34 +0.26 → EP models +0.22…+0.24 (≈0.04 of the drop is OISST vs ERSST product gap: N34−ONI +0.30 K in JAS26 vs mean −0.09, sd 0.15; flavour itself ≈0.02–0.04); EP models fit no better (AIC worse by 16–40). Next (unordered): H18.3⁗ atmospheric ENSO index (SOI/OLR/U200) ± QBO; third SST product for 2026; H18.3″ Dec 2026–Feb 2027 AAM trajectory; H18.4 second AAM product + SLAM; pre-2020 decomposition; early-2027 C04. '
                  'Earlier: E084 convexity small (resid +0.23…+0.36 over 12 fits); E083 AAM~ONI r≈0.71, 0.12 ms/K; E082 Δ365-d LOD +0.478 = tide +0.005 + EAM +0.179 + resid +0.294; E081 CGPM 2026 Res. 5 continuous UTC from 2027-05-20. ')
        lines[i]='|'.join(cells); break
else: raise SystemExit('T18 row not found')
t='\n'.join(lines).rstrip('\n')+'\n\n'+entry.strip('\n')+'\n'
J.write_text(t); print('ok', len(t))
