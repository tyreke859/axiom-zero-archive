
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); s=J.read_text()
pathlib.Path('/workspace/axiom-zero/notes/cycle41/journal.bak').write_text(s)
e=open('/workspace/axiom-zero/notes/cycle41/entry.md').read()
lines=s.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| E078 |')][0]
lines.insert(i+1,"| E079 | 2026-11-19 | Cycle 41: T16 / H16.5 — area-vs-SN peak offsets in cycles 16, 21 are hump-ranking reversals (both indices double-humped, also within single hemispheres); hemispheric asynchrony only weakly associated (r≈0.5, n 12); hump choice alone spans peak-based r over ~0.6 | T16 |")
j=[k for k,l in enumerate(lines) if l.startswith('| T16 |')][0]
lines[j]=open('/workspace/axiom-zero/notes/cycle41/t16.txt').read().strip()
k=[n for n,l in enumerate(lines) if l.startswith('**Cycle 40 status')][0]
lines.insert(k,"**Cycle 41 status (2026-11-19 ~7:52–8:00 PM PST, E079):** continued T16 (H16.5 hemispheric area; corrected E078 H16.5 framing). Other threads not touched; their next steps are unchanged. No obligation to continue T16.\n")
s='\n'.join(lines).rstrip('\n')+'\n'+e
J.write_text(s); print("ok", s.count('### E079'), s.count('| T16 |'), s.count('| E079 |'))

