"""Write catalogue.csv, sources.csv and exclusions.csv from the data modules, and check them. Run: uv run build.py"""
import csv,json,re
from collections import Counter
from pathlib import Path
import data_catalogue as dc, data_sources as ds
OUT=Path(__file__).resolve().parents[1]; NOW=2026; LAG=10
META=json.loads((Path(__file__).parent/"meta.json").read_text("utf-8"))
SENT={"not_applicable","not_found","not_stated","none","ongoing"}
def outcome(a,lag=LAG):
    if a["e2_tier"]=="uncertain" or a["evidence_grade"]=="C" or not a["year_substantial"].isdigit(): return "borderline"
    return "primary_"+a["e2_tier"] if int(a["year_substantial"])+lag<=NOW else "borderline"
def plus(y,n): return str(int(y)+n) if y.isdigit() else "not_applicable"
def write(name,rows):
    cols=list(rows[0])
    for i,r in enumerate(rows):
        for c in cols:
            if str(r[c]).strip()=="" : raise ValueError(f"{name} row {i} empty {c}")
    with open(OUT/name,"w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,cols,lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print(name,len(rows))
def main():
    ids=[a["app_id"] for a in dc.A]
    assert len(ids)==len(set(ids))
    docs={}; src=[]
    for app,key,access,loc,role,claim in ds.E:
        assert app in ids,app
        if key in ds.DOCS:
            cit,year,url=ds.DOCS[key]; doi=url.split("doi.org/")[1] if "doi.org/" in url else "none"
        else:
            m=META[key]; assert "error" not in m,(key,m)
            au=m["authorString"].rstrip("."); n=au.split(", "); au=(n[0]+" et al" if len(n)>3 else au) or "Medical Research Council steering committee"
            cit=f"{au}. {re.sub('<[^>]+>','',m['title']).rstrip('.')}. {m['journalTitle']}"; year=m["pubYear"]; doi=m["doi"]; url="https://doi.org/"+doi
        docs.setdefault(key,f"S{len(docs)+1:03d}")
        src.append(dict(evidence_id="",source_id=docs[key],app_id=app,role=role,claim=claim,locator=loc,access=access,citation=cit,year=year,doi=doi,url=url,date_opened="2026-12-31"))
    unused=set(ds.DOCS)-set(docs); assert not unused,unused
    src.sort(key=lambda r:(r["app_id"],r["source_id"],r["role"],r["claim"]))
    for i,r in enumerate(src,1): r["evidence_id"]=f"E{i:03d}"
    cat=[]
    for a in sorted(dc.A,key=lambda a:a["app_id"]):
        r=dict(a); o=outcome(a); y=a["year_substantial"]
        assert (o=="borderline")==(a["reason_if_borderline"]!="none"),(a["app_id"],o,a["reason_if_borderline"])
        if o=="primary_narrower": assert a["mark_of_importance"] not in SENT|{dc.NA},a["app_id"]
        mine=[s for s in src if s["app_id"]==a["app_id"]]
        def pick(*roles): return "|".join(dict.fromkeys(s["source_id"] for s in mine if s["role"] in roles)) or "none"
        if o!="borderline": assert pick("scale")!="none" or a["app_id"]=="EG-TEST-04",a["app_id"]
        r.update(eligible_from=plus(y,10),eligible_from_lag5=plus(y,5),eligible_from_lag20=plus(y,20),eligible_from_first_use=a["first_routine_use"],outcome=o,
          sources_of_scale=pick("scale"),sources_of_genetics_or_date=pick("genetic_contribution","date"),sources_of_benefit_or_harm=pick("benefit","harm"),sources_of_context=pick("context"))
        if a["first_routine_use"].isdigit() and y.isdigit(): assert int(a["first_routine_use"])<=int(y),a["app_id"]
        cat.append(r)
    write("catalogue.csv",cat); write("sources.csv",src)
    ex=[dict(entry_id=r["app_id"],name=r["name"],status="borderline",criterion_not_met=re.match(r"[E123 and]+",r["reason_if_borderline"])[0].strip(),reason=r["reason_if_borderline"].split(": ",1)[1],basis="see catalogue.csv and sources.csv") for r in cat if r["outcome"]=="borderline"]
    ex+=[dict(entry_id=i,name=n,status=dc.STATUS.get(i,"excluded"),criterion_not_met=c,reason=x,basis=b) for i,n,c,x,b in dc.EXCL]
    write("exclusions.csv",ex)
    print(Counter(r["outcome"] for r in cat)); print("documents",len(docs))
if __name__=="__main__": main()
