"""Bibliographic data of the cited papers from Europe PMC, through webget. Writes meta.json."""
import json,sys,urllib.parse
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
H=Path(__file__).resolve().parent; sys.path.insert(0,str(H.parents[3]/"code"))
from webget import get
IDS="""10.3168/jds.2013-7525 10.1186/1746-6148-6-24 10.1093/femsyr/foz063 PMC8310685 PMC8949083 PMC8954384 PMC8484045 PMC6927691
PMC4133975 10.17925/EE.2016.12.01.12 10.2337/diacare.16.3.90 10.1111/dom.12260 10.1002/14651858.cd003816.pub2 PMC2805457
10.1200/jco.2011.34.7146 10.1038/leu.2016.246 10.1016/s2352-3026(15)00028-9 10.1038/bmt.2008.102 10.1016/j.ypmed.2020.106399 PMC3185603 PMC7462367
10.1136/bmj.282.6277.1680 10.1136/bmj.303.6798.333 10.1136/bmj.329.7475.1134 10.1038/srep26371 10.1007/PL00014401 10.1136/bmj.a2547 10.1111/aogs.13273
10.1371/journal.pone.0298643 10.1016/j.gimo.2024.101887 10.1146/annurev-genom-090314-024930 10.1111/j.1537-2995.2006.00806.x
10.1371/journal.pgen.1008929 PMC6653803 10.1089/fpd.2021.0110 PMC5853949 PMC5898223 10.1038/s41588-022-01033-y PMC7380042 10.1038/s41598-024-67033-6
10.1002/bies.201400160 10.1007/s00122-007-0607-0 10.3382/ps.2014-04291 10.1016/j.prevetmed.2014.07.015 PMC8994894 PMC10133815 10.3389/fgene.2022.994466 10.1128/aem.01561-19""".split()
def one(i):
    q=f"PMCID:{i}" if i.startswith("PMC") else f'DOI:"{i}"'
    u="https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&pageSize=1&query="+urllib.parse.quote(q)
    try: r=json.loads(get(u))["resultList"]["result"]
    except Exception as e: return i,{"error":repr(e)[:120]}
    return i,({k:r[0].get(k,"") for k in("title","authorString","journalTitle","pubYear","doi","pmcid")} if r else {"error":"no record"})
with ThreadPoolExecutor(4) as x: d=dict(x.map(one,IDS))
(H/"meta.json").write_text(json.dumps(d,indent=1,ensure_ascii=False,sort_keys=True)+"\n",encoding="utf-8")
for k,v in d.items(): print(k,"|",v.get("error") or f"{v['authorString'][:40]} | {v['title'][:95]} | {v['journalTitle'][:30]} | {v['pubYear']} | {v['doi']}")
