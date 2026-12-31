"""Pilot selection of protocol section 8. Reads only catalogue.csv; writes selection.csv and selection_sensitivity.csv."""
import csv
from pathlib import Path
OUT=Path(__file__).resolve().parents[1]
FIELDS=["food_and_farming","industry_and_fermentation","treatment","testing_and_screening","identity_and_kinship","surveillance_and_conservation"]
DIRECT=("selection","reading","engineering"); NOW=2026
def key(r,order="gmy"):
    k={"g":r["evidence_grade"],"m":r["mechanism"] not in DIRECT,"y":int(r["year_substantial"])}
    return tuple(k[c] for c in order)+(r["app_id"],)
def tier(r,lag):
    y=r["year_substantial"]
    if r["e2_tier"]=="uncertain" or r["evidence_grade"]=="C" or not y.isdigit(): return "borderline"
    base=r["eligible_from_first_use"] if lag==0 else None
    if lag==0: ok=(base.isdigit() and int(base)<=NOW) or int(y)<=NOW
    else: ok=int(y)+lag<=NOW
    return r["e2_tier"] if ok else "borderline"
def select(rows,lag=10,order="gmy"):
    wide=[r for r in rows if tier(r,lag)=="widespread"]
    rank={f:sorted((r for r in wide if r["field"]==f),key=lambda r:key(r,order)) for f in FIELDS}
    pilot={f:v[0] for f,v in rank.items() if v}
    for m in DIRECT:
        if m not in {r["mechanism"] for r in pilot.values()}:
            c=sorted((r for r in wide if r["mechanism"]==m),key=lambda r:key(r,order))
            if c: pilot[c[0]["field"]]=c[0]
    P=[pilot[f] for f in FIELDS if f in pilot]; pid={r["app_id"] for r in P}
    res=[r for _,_,r in sorted(((i,key(r,order),r) for v in rank.values() for i,r in enumerate(v) if r["app_id"] not in pid),key=lambda t:t[:2])]
    res+=sorted((r for r in rows if tier(r,lag)=="narrower"),key=lambda r:key(r,order))
    return P,res
def main():
    rows=list(csv.DictReader(open(OUT/"catalogue.csv",encoding="utf-8")))
    for r in rows:
        t=tier(r,10); assert (r["outcome"]=="borderline")==(t=="borderline") and (t=="borderline" or r["outcome"]=="primary_"+t),r["app_id"]
    P,R=select(rows)
    with open(OUT/"selection.csv","w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n"); w.writerow("role,rank,app_id,name,field,mechanism,evidence_grade,year_substantial,outcome".split(","))
        for role,L in(("pilot",P),("reserve",R)):
            for i,r in enumerate(L,1): w.writerow([role,i]+[r[c] for c in "app_id,name,field,mechanism,evidence_grade,year_substantial,outcome".split(",")])
    V=[("base (10-year lag)",dict()),("5-year lag",dict(lag=5)),("20-year lag",dict(lag=20)),("0 years from first use",dict(lag=0)),("year before grade",dict(order="myg")),("grade ignored, year first of all",dict(order="ymg"))]
    with open(OUT/"selection_sensitivity.csv","w",encoding="utf-8",newline="") as f:
        w=csv.writer(f,lineterminator="\n"); w.writerow(["variant"]+FIELDS)
        for n,k in V:
            d={r["field"]:r["app_id"]+" "+r["name"] for r in select(rows,**k)[0]}; w.writerow([n]+[d.get(x,"none") for x in FIELDS])
if __name__=="__main__": main()
