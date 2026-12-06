
import json, pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
m=json.load(open('/workspace/axiom-zero/notes/cycle74/meta.json')); e=open('/workspace/axiom-zero/notes/cycle74/entry.md').read()
assert '<!-- INDEX END -->' in t and '### Thread notes\n' in t
t=t.replace('<!-- INDEX END -->', m['idx']+'\n<!-- INDEX END -->',1)
lines=t.split('\n'); k=[i for i,l in enumerate(lines) if l.startswith('| T28 |')][0]; lines.insert(k+1,m['row']); t='\n'.join(lines)
t=t.replace('### Thread notes\n','### Thread notes\n'+m['note']+'\n',1)
t=t.rstrip('\n')+'\n\n'+e
J.write_text(t); print('ok', t.count('### E112'))
