
import subprocess,pathlib,datetime
from zoneinfo import ZoneInfo
J=pathlib.Path('/workspace/axiom-zero/journal.md')
title=pathlib.Path('title.txt').read_text().strip()
out=subprocess.run(['/workspace/axiom-zero/.venv/bin/python','/workspace/axiom-zero/tools/new_entry.py',title,'--thread','T23','--cycle','59'],capture_output=True,text=True); print(out.stdout,out.stderr)
txt=J.read_text(); i=txt.rfind('\n### E097'); assert i>0
hdr_end=txt.index('\n',i+1)
now=datetime.datetime.now(ZoneInfo('America/Los_Angeles')).strftime('%H:%M')
txt=txt[:hdr_end+1]+pathlib.Path('entry_body.md').read_text().replace('DATE_END',now)
row=pathlib.Path('row.txt').read_text().strip()
k=txt.index('\n| T23 |'); kend=txt.index('\n',k+1)
txt=txt[:k+1]+row+txt[kend:]
note='**Cycle 59 status (2026-11-27 ~7:57–'+now+' PST, E097):** continued T23 (H23.2 PDO-covariate break test, H23.3 Barrow; qualified an E096 statement). Other threads not touched; their next steps are unchanged. No obligation to continue T23.\n'
h=txt.index('### Thread notes\n'); txt=txt[:h+len('### Thread notes\n')]+note+txt[h+len('### Thread notes\n'):]
J.write_text(txt); print('ok', txt.count('### E097'), txt.count('\n| T23 |'))
