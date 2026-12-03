# check revision table cells against cited lessons' dialogue lines; usage: revtab.py DIR NNN
import sys,re
d,n=sys.argv[1],int(sys.argv[2])
def dia(k):
    t=open(f"{d}/{k:03d}.txt").read()
    return "\n".join(l[2:] for l in t.split("\n") if l.startswith("- "))
s=open(f"{d}/{n:03d}.txt").read()
notes=s[s.index("notes.it:"):]
allw="\n".join(dia(k) for k in range(n-6,n))
for line in notes.split("\n"):
    if not line.startswith("|") or "---" in line: continue
    cells=[c.strip() for c in line.strip("|").split("|")]
    for c in cells:
        c2=c.strip("«»")
        if not c2 or re.fullmatch(r"[\d ,–-]+",c2): continue
        if c2 in allw: continue
        print("NOT FOUND:",c)
