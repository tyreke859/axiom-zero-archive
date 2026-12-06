
import subprocess,pathlib,re
J=pathlib.Path('/workspace/axiom-zero/journal.md')
title=pathlib.Path('title.txt').read_text().strip()
out=subprocess.run(['/workspace/axiom-zero/.venv/bin/python','/workspace/axiom-zero/tools/new_entry.py',title,'--thread','T23','--cycle','58'],capture_output=True,text=True); print(out.stdout,out.stderr)
txt=J.read_text(); i=txt.rfind('\n### E096')
assert i>0
hdr_end=txt.index('\n',i+1)
txt=txt[:hdr_end+1]+pathlib.Path('entry_body.md').read_text()
row=pathlib.Path('row.txt').read_text().strip()
k=txt.index('\n| T22 |'); kend=txt.index('\n',k+1)
txt=txt[:kend+1]+row+'\n'+txt[kend+1:]
J.write_text(txt); print('ok', txt.count('### E096'), txt.count('| T23 |'))
