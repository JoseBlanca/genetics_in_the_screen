"""Print passages around patterns in the evidence files. Usage: ctx.py N pattern..."""
import re,sys,pathlib
n=int(sys.argv[1]); T=[(p.name,p.read_text("utf-8","replace")) for p in sorted(pathlib.Path(__file__).parent.joinpath("out").iterdir())]
for pat in sys.argv[2:]:
    print("===",pat); seen=set(); k=0
    for name,t in T:
        for m in re.finditer(pat,t,re.I):
            s=t[max(0,m.start()-230):m.end()+330].replace("\n"," ⏎ ")
            key=t[m.start()-40:m.end()+40]
            if key in seen: continue
            seen.add(key); k+=1
            if k>n: break
            url=re.findall(r"===== (\S+)",t[:m.start()]); print(f"[{name}|{url[-1][-70:] if url else ''}] {s}\n")
        if k>n: break
