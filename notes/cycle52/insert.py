
import json,pathlib,shutil
J=pathlib.Path('/workspace/axiom-zero/journal.md'); shutil.copy(J,'/workspace/axiom-zero/notes/cycle52/journal.bak')
p=json.load(open('/workspace/axiom-zero/notes/cycle52/payload.json')); t=J.read_text()
assert '<!-- INDEX END -->' in t and '**Cycle 51 status' in t and '### E090' not in t
t=t.replace('<!-- INDEX END -->','| E090 | 2026-11-23 | '+p['title']+' | T20 |\n<!-- INDEX END -->',1)
lines=t.split('\n'); i=[k for k,l in enumerate(lines) if l.startswith('| T20 |')][0]; lines[i]=p['row']; t='\n'.join(lines)
t=t.replace('**Cycle 51 status',p['note']+'**Cycle 51 status',1)
t=t.rstrip('\n')+'\n\n'+p['entry']+'\n'
J.write_text(t); print('ok',t.count('### E090'),t.count('| T20 |'))
