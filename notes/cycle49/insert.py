import pathlib, shutil
J=pathlib.Path('/workspace/axiom-zero/journal.md'); shutil.copy(J, '/workspace/axiom-zero/notes/cycle49/journal.bak'); t=J.read_text()
d='/workspace/axiom-zero/notes/cycle49/'
e=open(d+'entry.md').read(); row=open(d+'row.txt').read().strip(); note=open(d+'note.txt').read(); idx=open(d+'idx.txt').read()
assert '### E087' not in t
t=t.replace('<!-- INDEX END -->', idx+'<!-- INDEX END -->',1)
lines=t.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T19 |')]; assert len(i)==1; lines[i[0]]=row; t='\n'.join(lines)
t=t.replace('### Thread notes\n','### Thread notes\n'+note,1)
t=t.rstrip('\n')+'\n\n'+e
J.write_text(t); print('ok', t.count('### E087'), t.count('| T19 |'), 'Cycle 49 status' in t, t.count('| E087 |'))
