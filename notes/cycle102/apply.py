import re
p='/workspace/axiom-zero/journal.md'; s=open(p).read()
row=open('/tmp/c102_row.txt').read().strip(); note=open('/tmp/c102_note.txt').read().strip()
lines=s.split('\n')
i=next(k for k,l in enumerate(lines) if l.startswith('| T38 |'))
lines.insert(i+1,row)
j=next(k for k,l in enumerate(lines) if l.startswith('**Cycle 101 status'))
lines.insert(j,note)
s='\n'.join(lines).rstrip('\n')+open('/tmp/c102_entry.txt').read()
open(p,'w').write(s)
k='/workspace/axiom-zero/notes/knowledge-index.md'; t=open(k).read()
for e in ['E137','E138','E139','E135','E136','E130','E131','E095','E080','E044','E053']:
    m=re.search(r'(### '+e+r' \|.*?\n- \*\*Related:\*\*[^\n]*)', t, re.S)
    if m and 'E140' not in m.group(1).split('**Related:**')[-1]:
        t=t.replace(m.group(1), m.group(1)+', E140 (added E140)',1)
    elif not m: print('no record',e)
t=t.rstrip('\n')+open('/tmp/c102_ki.txt').read()+'\n'
open(k,'w').write(t); print('ok')
