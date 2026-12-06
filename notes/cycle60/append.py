
import pathlib,json
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
e=pathlib.Path('/workspace/axiom-zero/notes/cycle60/entry.md').read_text()
row=json.load(open('/workspace/axiom-zero/notes/cycle60/row.json'))
lines=t.split('\n')
i=[k for k,l in enumerate(lines) if l.startswith('| T23 |')][0]
lines.insert(i+1,row['row'])
j=[k for k,l in enumerate(lines) if l.startswith('**Cycle 59 status')][0]
lines.insert(j,row['status'])
t='\n'.join(lines)
t=t.replace('<!-- INDEX END -->','| E098 | 2026-11-27 | '+row['title']+' | T24 |\n<!-- INDEX END -->',1)
t=t.rstrip('\n')+'\n\n'+e
J.write_text(t); print('ok')
