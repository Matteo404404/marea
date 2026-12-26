"""Two characters written joined in one lesson and apart in another: compares the pinyin of all the sentences.
usage: python3 -I work/tools/joins_zh.py FOLDER... (from the repository; F, P, M = the first letter of the folder). Most lines are right (了 at the end of a sentence, a verb with its object): read the rest."""
import re,glob,collections,sys
sys.path.insert(0,"work/tools"); import check_zh as zh
seen=collections.defaultdict(lambda:{0:[],1:[]})
d=zh.Dictionary()
import unicodedata
def bare(s): return "".join(c for c in unicodedata.normalize("NFD",s.lower().replace("ü","v")) if not unicodedata.combining(c))
for f in [f for d_ in sys.argv[1:] for f in sorted(glob.glob(d_+"/[0-9]*.txt"))]:
    ls=open(f,encoding="utf-8").read().split("\n"); n=f.split("/")[-2][0].upper()+f[-7:-4]
    for i,l in enumerate(ls):
        if not l.startswith("- "): continue
        p=next((x[8:] for x in ls[i+1:i+3] if x.startswith("  pron: ")),None)
        if not p: continue
        han=re.findall("[一-鿿]",l); s=bare(p.replace("ü","v").replace("ǜ","v").replace("ǚ","v")); at=0; starts=[]; ok=True
        for c in han:
            rs=sorted({bare(r) for r,_ in d.char(c)} if d.char(c) else set(),key=len,reverse=True)
            while at<len(s) and not s[at].isalpha(): at+=1
            if c=="儿" and s[at:at+1]=="r" : starts.append((at,at+1)); at+=1; continue
            m=next((r for r in rs if s.startswith(r,at)),None)
            if m is None: ok=False; break
            starts.append((at,at+len(m))); at+=len(m)
        if not ok or len(starts)!=len(han): continue
        text=l
        for k in range(len(han)-1):
            if han[k]+han[k+1] not in text: continue
            gap=s[starts[k][1]:starts[k+1][0]]
            seen[han[k]+han[k+1]][1 if gap in ("","'") else 0].append(n)
for w,r in sorted(seen.items(),key=lambda x:-min(len(x[1][0]),len(x[1][1]))):
    if r[0] and r[1]: print(w,"apart",len(r[0]),r[0][:5],"| joined",len(r[1]),r[1][:5])
