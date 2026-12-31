"""Query Europe PMC through webget and print titles and matching sentences.
usage: uv run runs/explore/everyday_genetics/addendum_01/work/epmc.py [-n N] [-a] QUERY..."""
import csv,json,sys,datetime,re
from pathlib import Path
R=Path(__file__).resolve().parents[5]; sys.path.insert(0,str(R/"code"))
from webget import get
a=sys.argv[1:]; n=6; full=False
while a and a[0].startswith("-"):
    if a[0]=="-n": n=int(a[1]); a=a[2:]
    elif a[0]=="-a": full=True; a=a[1:]
log=Path(__file__).with_name("search_log.csv"); new=not log.exists()
for q in a:
    d=json.loads(get("https://www.ebi.ac.uk/europepmc/webservices/rest/search",{"query":q,"format":"json","resultType":"core","pageSize":n}))
    with log.open("a",newline="",encoding="utf-8") as f:
        w=csv.writer(f)
        if new: w.writerow(["date","tool","query","hits"]); new=False
        w.writerow([datetime.date.today(),"europepmc",q,d["hitCount"]])
    print(f"\n##### {q}  [{d['hitCount']}]")
    for r in d["resultList"]["result"]:
        ab=re.sub("<[^>]+>","",r.get("abstractText","-"))
        if not full:
            s=[x for x in re.split(r"(?<=[.;]) ",ab) if re.search(r"\d",x)]
            ab=" ".join(s)[:700]
        print(f"* {r.get('pubYear')} {r['title']} | {r.get('journalInfo',{}).get('journal',{}).get('title')} | doi:{r.get('doi')} pmid:{r.get('pmid')} {r.get('pmcid','')} OA:{r.get('isOpenAccess')}\n   {ab}")
