p='/workspace/axiom-zero/journal.md'; J=open(p).read()
bad='\\n\\n**Note (2026-12-05 (Sat)'
i=J.rfind(bad); assert i>0
tail=J[i:].replace('\\n','\n'); J=J[:i]+tail; open(p,'w').write(J); print(repr(J[-120:]))