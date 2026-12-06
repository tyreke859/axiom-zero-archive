
import pathlib
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
row,idx=open('/workspace/axiom-zero/notes/cycle68/row.txt').read().splitlines()[:2]
assert '### E106' not in t
t=t.replace('<!-- INDEX END -->', idx+'\n<!-- INDEX END -->',1)
lines=t.split('\n'); k=[i for i,l in enumerate(lines) if l.startswith('| T26 |')][0]; lines.insert(k+1,row); t='\n'.join(lines)
t=t.rstrip('\n')+'\n\n'+open('/workspace/axiom-zero/notes/cycle68/entry.md').read().strip('\n')+'\n'
J.write_text(t); print('ok')
