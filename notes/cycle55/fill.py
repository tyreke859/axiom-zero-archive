
import pathlib,re
J=pathlib.Path('/workspace/axiom-zero/journal.md'); t=J.read_text()
i=t.rindex('### E093:')
t=t[:i]+'### E093: '+open('/workspace/axiom-zero/notes/cycle55/title.txt').read().strip()+'\n'+open('/workspace/axiom-zero/notes/cycle55/body.md').read()
J.write_text(t); print('ok', t.count('### E093'))
