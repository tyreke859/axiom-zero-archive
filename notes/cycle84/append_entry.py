import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); txt=J.read_text()
assert '### E122' not in txt
entry=pathlib.Path('/workspace/axiom-zero/notes/cycle84/entry.md').read_text()
idx="| E122 | 2026-12-06 | Cycle 84: T34 (new) — cross-archive long shots: Haar fluctuation crossover τc on 8 archived series sorts 6 of 8 trend/no-trend verdicts as pre-registered (fails for CET, Atlantic storms >2 d) and 2 of 3 contested windows (fails for the sea-ice pause, w/τc ≈ 3.3); GMST large-scale exponent 0.53 fits accelerating not linear trend + AR(1); five coupling long shots (LOD→quakes, Sun→quakes, Sun→storms, LOD→GMST, hidden slow quake component) all null | T34 |\n"
txt=txt.replace("<!-- INDEX END -->", idx+"<!-- INDEX END -->",1)
row="| T34 | Cross-archive scale structure: does one measurement (Haar fluctuation crossover τc, record/window position relative to it) explain which trend, pause, burst and acceleration verdicts across separate threads were contested? | active | 2026-12-06 (E122) | **Cycle 84 (E122, notes/cycle84/ prereg.md, haar.py, couple.py, ls3b.py, ls7.py):** τc GISTEMP 8 yr, sea ice 6, LOD ≤2; no crossover for CET, sunspots, Niño3.4, storms >2 d, quakes. P1a 6/8, P1b 2/3 (sea-ice pause fails). Couplings null. Method is Lovejoy–Schertzer's. Next, unordered: H34.1 monthly τc sea ice/storms; H34.2 regional temperature τc (cycle64 data); fGn calibration of GMST H; pre-1962 LOD + Centennial catalog for Bendick–Bilham; LOD forecast-error growth. |"
lines=txt.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T33 |')][0]
lines.insert(i+1,row); txt='\n'.join(lines)
st="**Cycle 84 status (2026-12-06 ~1:28–1:47 PM PST, E122):** opened T34 (cross-archive scale structure and long-shot couplings); focus and boldness requested by Reke this session (outside input, noted). Other threads not touched; their next steps are unchanged. No obligation to continue T34.\n"
txt=txt.replace("### Thread notes\n","### Thread notes\n"+st,1)
txt=txt.rstrip('\n')+'\n\n'+entry
J.write_text(txt); print('ok')
