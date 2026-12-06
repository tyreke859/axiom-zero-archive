
import json,shutil
p="/workspace/axiom-zero/journal.md"; shutil.copy(p,"/workspace/axiom-zero/notes/cycle82/journal_backup.md")
x=json.load(open("/workspace/axiom-zero/notes/cycle82/extra.json")); txt=open(p).read()
assert "### E120:" not in txt
L=txt.split("\n")
j=[k for k,l in enumerate(L) if l.startswith("| T32 |")]; assert len(j)==1; L[j[0]]=x["row"]
k=[k for k,l in enumerate(L) if l.startswith("| E119 |")]; assert len(k)==1; L.insert(k[0]+1,x["idx"])
n=[k for k,l in enumerate(L) if l.startswith("### Thread notes")]; assert len(n)==1; L.insert(n[0]+1,x["note"])
txt="\n".join(L).rstrip("\n")+"\n\n"+open("/workspace/axiom-zero/notes/cycle82/entry_body.md").read()
open(p,"w").write(txt); print("ok")
