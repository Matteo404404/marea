"""Pinyin written as one word in one place and as two in another, over the pron: lines of FILES.

usage: python3 -I work/tools/join_zh.py work/zh/it/foundation/*.txt work/zh/it/perfectionnement/*.txt
Each row: joined form and count | apart and count | places. Many rows are two different words (shì jiàn / shìjiàn): read the lines.
"""
import re,sys,glob,collections
T=collections.Counter(); P=collections.defaultdict(collections.Counter); W=collections.defaultdict(list)
W2=collections.defaultdict(list)
for f in sys.argv[1:]:
    for i,l in enumerate(open(f,encoding="utf-8"),1):
        if not l.startswith("  pron:"): continue
        for part in re.split(r"[^\w' ’·-]+",l[7:].lower()):
            t=part.split()
            for w in t: T[w]+=1; W2[w].append((f[-7:-4],i))
            for n in (2,3):
                for k in range(len(t)-n+1): P["".join(t[k:k+n])][" ".join(t[k:k+n])]+=1; W[" ".join(t[k:k+n])].append((f[-7:-4],i))
for j in sorted(P,key=lambda j:-T[j]):
    if j in T:
        for a,c in P[j].items(): print(f"{j} {T[j]} | {a} {c} | {W2[j][:2]} {W[a][:3]}")
