
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text(); d=pathlib.Path('/workspace/axiom-zero/notes/cycle76')
assert '### E114' not in t
idx='| E114 | 2026-12-04 | '+(d/'title.txt').read_text()+' | T30 |\n'
t=t.replace('<!-- INDEX END -->',idx+'<!-- INDEX END -->',1)
row=(d/'row.txt').read_text()
lines=t.split('\n'); i=next(k for k,l in enumerate(lines) if l.startswith('| T29 |'))
lines.insert(i+1,row); t='\n'.join(lines)
t=t.replace('### Thread notes\n','### Thread notes\n'+(d/'note.txt').read_text()+'\n',1)
t=t.rstrip('\n')+'\n'+(d/'entry.md').read_text()
J.write_text(t); print('ok', t.count('### E114'))
