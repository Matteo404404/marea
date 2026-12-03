# renumber notes.it lines "N. " sequentially; optional --drop N (original numbers) to delete notes
import sys,re
p=sys.argv[1]; drop=[int(x) for x in sys.argv[sys.argv.index("--drop")+1].split(",")] if "--drop" in sys.argv else []
s=open(p).read(); i=s.index("notes.it:\n"); j=s.find("\n\n",i); j=len(s) if j<0 else j
head,notes,tail=s[:i],s[i:j],s[j:]
out=[];k=0
for l in notes.split("\n"):
    m=re.match(r"^(\d+)\. ",l)
    if m:
        if int(m.group(1)) in drop: continue
        k+=1; l=f"{k}. "+l[m.end():]
    out.append(l)
open(p,"w").write(head+"\n".join(out)+tail); print(p,k,"notes")
