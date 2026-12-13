import re
J='/workspace/axiom-zero/journal.md'; K='/workspace/axiom-zero/notes/knowledge-index.md'
j=open(J).read(); k=open(K).read()
open('/workspace/axiom-zero/notes/cycle104/kindex.bak','w').write(k)
n=-1
cur=''
kl=k.split('\n'); m=0
for i,l in enumerate(kl):
    if l.startswith('### E'):
        cur=l.split(' |')[0][4:]
    if l.startswith('- **Related:**') and cur in ('E141','E140','E135','E136','E137','E138','E139','E134'):
        kl[i]=l+', E142 (added E142)'; m+=1
k='\n'.join(kl)+open('/workspace/axiom-zero/notes/cycle104/kindex.md').read()
open(K,'w').write(k); print('threads',n,'related updated',m)
