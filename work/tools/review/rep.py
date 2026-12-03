# usage: python3 -I rep.py FILE < pairs ; pairs file: blocks "<<<\nold\n===\nnew\n>>>"
import sys,re
p=sys.argv[1]; s=open(p).read()
data=sys.stdin.read()
for m in re.finditer(r'<<<\n(.*?)\n===\n(.*?)>>>', data, re.S):
    a,b=m.group(1),m.group(2)
    b=b[:-1] if b.endswith('\n') else b
    n=s.count(a)
    if n!=1: print("COUNT",n,":",a[:80]); sys.exit(1)
    s=s.replace(a,b)
open(p,'w').write(s); print("ok",p)
