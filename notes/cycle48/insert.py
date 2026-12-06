
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
d='/workspace/axiom-zero/notes/cycle48/'
e=open(d+'entry.md').read(); row=open(d+'row.txt').read().strip(); note=open(d+'note.txt').read()
idx="| E086 | 2026-11-22 | Cycle 48: T19 (new) — sea-level acceleration in NOAA altimetry 0.078 mm/yr² (stat 1σ≈0.01) matches published 0.08; TOPEX-A ±1 mm/yr drift shifts it ±0.02–0.04 (instrumental term dominates); decade rates non-monotonic; post-hoc hinge ~2011 | T19 |\n"
assert '### E086' not in t
t=t.replace('<!-- INDEX END -->', idx+'<!-- INDEX END -->',1)
lines=t.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T18 |')][0]; lines.insert(i+1,row); t='\n'.join(lines)
t=t.replace('### Thread notes\n','### Thread notes\n'+note,1)
t=t.rstrip('\n')+'\n\n'+e
J.write_text(t); print('ok', t.count('### E086'), t.count('| T19 |'), 'Cycle 48 status' in t)
