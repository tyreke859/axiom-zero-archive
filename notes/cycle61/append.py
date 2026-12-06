
import pathlib,json
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
assert '### E099' not in t
e=pathlib.Path('/workspace/axiom-zero/notes/cycle61/entry.md').read_text()
row=json.load(open('/workspace/axiom-zero/notes/cycle61/row.json'))
lines=t.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T24 |')][0]
lines[i]=row['row']
j=[k for k,l in enumerate(lines) if l.startswith('**Cycle 60 status')][0]
lines.insert(j,row['status'])
t='\n'.join(lines)
t=t.replace('<!-- INDEX END -->','| E099 | 2026-11-27 | '+row['title']+' | T24 |\n<!-- INDEX END -->',1)
t=t.rstrip('\n')+'\n\n'+e
J.write_text(t); print('ok')

