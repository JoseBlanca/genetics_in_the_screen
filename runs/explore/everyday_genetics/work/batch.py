"""Run a job file (url<TAB>regex<TAB>context<TAB>max) through webget, one process per host.
Hosts run in parallel; requests to one host stay sequential and spaced by webget.
usage: uv run --with pypdf batch.py JOBFILE OUTFILE"""
import collections,io,re,subprocess,sys,urllib.parse
from pathlib import Path
R=Path(__file__).resolve().parents[4]; sys.path.insert(0,str(R/"code"))
def text_pages(u):
    from webget import get,get_text
    import webget; webget.MAX_RETRIES=2
    b=get(u,retries=2)
    if b[:4]==b"%PDF":
        import pypdf
        return [x.extract_text() or "" for x in pypdf.PdfReader(io.BytesIO(b)).pages]
    if "fullTextXML" in u: return [re.sub(r"<[^>]+>"," ",b.decode("utf-8","replace"))]
    return [get_text(u)]
def run(jobs):
    for u,rx,c,m in jobs:
        try: pages=text_pages(u)
        except Exception as e: print("FAILED",u,repr(e)[:160]); continue
        print("=====",u,"chars",sum(map(len,pages))); k=0
        for i,p in enumerate(pages,1):
            p=re.sub(r"\s+"," ",p); last=-10**9
            for x in re.finditer(rx,p,re.I):
                if k>=int(m): break
                if x.start()<last+int(c): continue
                last=x.start(); k+=1; print(f"[p{i}] ...{p[max(0,x.start()-int(c)):x.end()+int(c)]}...")
if sys.argv[1]=="--host":
    J=[l.rstrip("\n").split("\t") for l in open(sys.argv[2]) if l.strip()]
    run([j for j in J if urllib.parse.urlparse(j[0]).hostname==sys.argv[3]])
else:
    J=[l.split("\t")[0] for l in open(sys.argv[1]) if l.strip()]
    hosts=list(dict.fromkeys(urllib.parse.urlparse(u).hostname for u in J))
    P=[subprocess.Popen([sys.executable,__file__,"--host",sys.argv[1],h],stdout=subprocess.PIPE,text=True) for h in hosts]
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(len(P)) as ex: outs=list(ex.map(lambda p:p.communicate()[0],P))
    open(sys.argv[2],"w").write("\n".join(outs))
