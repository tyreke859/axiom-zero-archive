
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
e=open('entry.md').read(); row=open('row.txt').read().strip(); note=open('note.txt').read().strip(); title=open('title.txt').read().strip()
assert '### E116' not in t
lines=t.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T30 |')]; assert len(i)==1; lines[i[0]]=row
t='\n'.join(lines)
anchor='**Cycle 77 status'; assert anchor in t; t=t.replace(anchor, note+'\n'+anchor,1)
assert '<!-- INDEX END -->' in t
t=t.replace('<!-- INDEX END -->', f'| E116 | 2026-12-04 | {title} | T30 |\n<!-- INDEX END -->',1)
t=t.rstrip('\n')+'\n\n'+e
J.write_text(t); print('ok')
