"""Print passages of a page or PDF (through webget) that match a regex.
usage: uv run --with pypdf grab.py URL REGEX [context chars] [max matches]"""
import re,sys
from pathlib import Path
R=Path(__file__).resolve().parents[5]; sys.path.insert(0,str(R/"code"))
from webget import get,get_text
u,rx=sys.argv[1:3]; c=int(sys.argv[3]) if len(sys.argv)>3 else 250; m=int(sys.argv[4]) if len(sys.argv)>4 else 8
try:
    b=get(u)
except Exception as e:
    print("FAILED",u,repr(e)[:200]); sys.exit(0)
if b[:4]==b"%PDF":
    import io,pypdf
    pages=[x.extract_text() or "" for x in pypdf.PdfReader(io.BytesIO(b)).pages]
elif b"<article" in b[:3000] and "fullTextXML" in u:
    pages=[re.sub(r"<[^>]+>"," ",b.decode("utf-8","replace"))]
else: pages=[get_text(u)]
print("=====",u,"chars",sum(map(len,pages)))
k=0; last=-10**9
for i,p in enumerate(pages,1):
    p=re.sub(r"\s+"," ",p); last=-10**9
    for x in re.finditer(rx,p,re.I):
        if x.start()<last+c: continue
        last=x.start(); k+=1
        print(f"[p{i}] ...{p[max(0,x.start()-c):x.end()+c]}...")
        if k>=m: sys.exit(0)
