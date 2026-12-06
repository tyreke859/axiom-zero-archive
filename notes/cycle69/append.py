
import pathlib, shutil
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
shutil.copy(J,'/workspace/axiom-zero/notes/cycle69/journal.bak')
assert '### E107' not in t
row,idx=open('/workspace/axiom-zero/notes/cycle69/row.txt').read().splitlines()[:2]
t=t.replace('<!-- INDEX END -->', idx+'\n<!-- INDEX END -->',1)
lines=t.split('\n'); k=[i for i,l in enumerate(lines) if l.startswith('| T27 |')]; assert len(k)==1; lines[k[0]]=row
h=[i for i,l in enumerate(lines) if l.strip()=='### Thread notes'][0]; lines.insert(h+1, open('/workspace/axiom-zero/notes/cycle69/status.txt').read().rstrip('\n'))
t='\n'.join(lines)
t=t.rstrip('\n')+'\n\n'+open('/workspace/axiom-zero/notes/cycle69/entry.md').read().strip('\n')+'\n'
J.write_text(t); print('ok')
