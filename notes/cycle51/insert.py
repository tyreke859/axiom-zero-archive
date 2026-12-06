
import json,pathlib,shutil
J=pathlib.Path('/workspace/axiom-zero/journal.md'); shutil.copy(J,'/workspace/axiom-zero/notes/cycle51/journal.bak')
p=json.load(open('/workspace/axiom-zero/notes/cycle51/payload.json')); t=J.read_text()
assert '<!-- INDEX END -->' in t and '**Cycle 50 status' in t
t=t.replace('<!-- INDEX END -->','| E089 | 2026-11-23 | '+p['title']+' | T20 |\n<!-- INDEX END -->',1)
lines=t.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T20 |')][0]; lines[i]=p['row']; t='\n'.join(lines)
t=t.replace('**Cycle 50 status',p['note']+'**Cycle 50 status',1)
t=t.rstrip('\n')+'\n\n'+p['entry']+'\n'
J.write_text(t); print('ok',t.count('### E089'),t.count('| T20 |'))
