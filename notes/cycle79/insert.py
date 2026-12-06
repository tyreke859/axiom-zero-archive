import json
p='/workspace/axiom-zero/journal.md'; J=open(p).read(); d=json.load(open('/workspace/axiom-zero/notes/cycle79/ins.json'))
assert '### E117' not in J
J=J.replace('\n<!-- INDEX END -->', '\n'+d['idxrow']+'\n<!-- INDEX END -->',1)
lines=J.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T30 |')][0]; lines.insert(i+1,d['t31row'])
j=[k for k,l in enumerate(lines) if l.strip()=='### Thread notes'][0]; lines.insert(j+1,d['status'])
J='\n'.join(lines)+open('/workspace/axiom-zero/notes/cycle79/entry.md').read()
open(p,'w').write(J); print('ok', J.count('E117'))
