# scan lessons: note quotes vs frase N, suspicious words. usage: scan.py FILES
import sys,re
EN=r"\b(feedback|timing|hedging|understatement|punchline|self-service|Foundation|Perfectionnement|okay|ok|cool|team|meeting|weekend|happy|link)\b"
for p in sys.argv[1:]:
    s=open(p).read()
    lines=s.split("\n")
    items=[];
    sec=None
    for l in lines:
        if re.match(r"^[a-z0-9.]+:",l) and not l.startswith("  "): sec=l.split(":")[0]
        if sec=="dialogue" and l.startswith("- "): items.append(l[2:])
    pt="\n".join(l for l in lines if l.startswith("- "))
    it="\n".join(l for l in lines if l.strip().startswith(("it:","task.it:","rubric.it:")) or re.match(r"^\d+\. ",l))
    for m in re.finditer(EN,pt): print(p,"EN in PT:",m.group(0))
    for m in re.finditer(EN,it): print(p,"EN in IT:",m.group(0))
    for m in re.finditer(r"\best(?:ou|ás|á|amos|ão|ava|avas|ávamos|avam|eve|ive)\s+\w+ndo\b",pt): print(p,"GERUND:",m.group(0))
    for m in re.finditer(r"\bvocê\b",pt,re.I): print(p,"você in PT line")
    for m in re.finditer(r"\b(non|della|delle|degli|sono|che|il|gli|perché|questo|questa|quella|preferisce|posizione|essere|anche|molto|niente|nessuno)\b",pt): print(p,"ITALIAN? in PT:",m.group(0))
    # notes
    if "notes.it:" in s:
        notes=s[s.index("notes.it:"):].split("\n\n")[0]
        for l in notes.split("\n"):
            m=re.match(r"^(\d+)\. (.*?) \(frase (\d+)\)",l)
            if m:
                q,k=m.group(2),int(m.group(3))
                if k>len(items): print(p,"note",m.group(1),"frase out of range",k); continue
                q2=q.strip("«»\"")
                if q2.lower() not in items[k-1].lower(): print(p,"note",m.group(1),"quote not in frase",k,":",q2[:60])
            elif re.match(r"^\d+\. ",l) and "(frase" not in l and "(frasi" not in l: print(p,"note",l[:3],"no frase ref")
