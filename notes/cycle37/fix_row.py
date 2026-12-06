
p='/workspace/axiom-zero/journal.md'; L=open(p).read().split('\n')
i=[k for k,l in enumerate(L) if l.startswith('| T15 |')]; assert len(i)==1; row=L.pop(i[0])
j=[k for k,l in enumerate(L) if l.startswith('| T14 | The hot hand')][0]
L.insert(j+1,row); open(p,'w').write('\n'.join(L)); print('moved')

