# Create entry skeleton with tools/new_entry.py, then replace ONLY the newly appended skeleton body
# with the drafted body. Verifies that every byte of the pre-existing journal (except the Index table insertion) is unchanged.
import subprocess, sys, pathlib
title, thread, cycle, body = sys.argv[1:5]
J = pathlib.Path('journal.md'); before = J.read_text()
subprocess.run(['.venv/bin/python','tools/new_entry.py',title,'--thread',thread,'--cycle',cycle],check=True)
after = J.read_text()
start = after.rindex('\n### E'); head = after[:start]; entry = after[start:]
lines = entry.split('\n')
# keep heading + date line (lines[1], lines[2]); replace rest with drafted body
new_entry = '\n'.join(lines[:3]) + '\n' + pathlib.Path(body).read_text().rstrip('\n') + '\n'
J.write_text(head + new_entry)
# integrity: old content must be a prefix of new content once the single new index row is removed
final = J.read_text(); fl = final.split('\n'); bl = before.split('\n')
added = [l for l in fl if l not in bl]
idx_rows = [l for l in added if l.startswith('| E')]
assert len(idx_rows)==1, idx_rows
stripped = '\n'.join(l for l in fl if l != idx_rows[0])
assert stripped.startswith(before.rstrip('\n')), 'pre-existing content changed!'
print('ok', idx_rows[0][:90])
