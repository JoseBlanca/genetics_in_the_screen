"""Build the tables of addendum 01 from data_add.py and the frozen files, which are only read. Run: uv run python build_add.py"""
import csv,hashlib,re
from pathlib import Path
import data_add as d
ADD=Path(__file__).resolve().parents[1]; FRO=ADD.parent; NOW=2026; LAGS=(0,5,10,20)
def rd(n): return list(csv.DictReader(open(FRO/n,encoding="utf-8")))
def wr(n,rows):
    for r in rows:
        for k,v in r.items():
            if str(v).strip()=="": raise ValueError(f"{n} empty {k} {r}")
    with open(ADD/n,"w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator="\n"); w.writeheader(); w.writerows(rows)
    print(n,len(rows))
def main():
    for l in (FRO/"CHECKSUMS.txt").read_text().splitlines()[1:]:
        h,n=l.split("  "); assert hashlib.sha256((FRO/n).read_bytes()).hexdigest()==h,n
    cat={r["app_id"]:r for r in rd("catalogue.csv")}; hand={r["app_id"]:r for r in rd("handoff.csv")}
    assert set(d.L)==set(cat)|{"EG-ADD-01"}
    A={s[0] for s in d.S}; allsrc=open(FRO/"work/data_sources.py").read()
    def chk(x):
        for s in x.split(","):
            assert (s in A) or (s.startswith("F:") and f'"{s[2:]}"' in allsrc),s
    for r in d.R: chk(r[-1])
    for r in d.P: chk(r[-1])
    for r in d.B: chk(r[-1])
    used={s for t in (d.R,d.P,d.B) for r in t for s in r[-1].split(",")}; assert A<=used,A-used
    wr("adoption_periods.csv",[dict(zip("app_id,period,start,end,what_is_shown,share,evidence_grade,caveat,sources".split(","),r)) for r in d.P])
    wr("benchmarks.csv",[dict(zip("candidate,app_id,verdict,evidence_of_adoption,absolute_reach,date,boundary,reason,sources".split(","),r)) for r in d.B])
    wr("reach.csv",[dict(app_id=r[0],name=cat[r[0]]["name"] if r[0] in cat else "HLA matching of donated kidneys",frozen_outcome=cat[r[0]]["outcome"] if r[0] in cat else "not_applicable",penetration=r[1],share_of=r[2],absolute_reach=r[3],unit=r[4],number=r[5],count_type=r[6],year=r[7],how=r[8],sources=r[9]) for r in d.R])
    wr("sources_addendum.csv",[dict(zip("source_id,citation,year,url,access,locator,claim".split(","),r),date_opened="2026-12-31") for r in d.S])
    names=("product_or_service","activity","biological_process","genetic_contribution","explicit_recognition","not_recognition")
    wr("layers.csv",[dict(app_id=k,name=cat[k]["name"] if k in cat else "HLA matching of donated kidneys",**dict(zip(names,v))) for k,v in sorted(d.L.items())])
    role={"EG-TREA-02":"added_benchmark","EG-TREA-03":"added_benchmark","EG-ADD-01":"added_benchmark","EG-TEST-08":"added_benchmark","EG-TREA-05":"added_benchmark"}
    out=[]
    def row(i,basis,year,first,spec,note):
        c=cat.get(i); L=dict(zip(names,d.L[i])); y=int(year)
        r=dict(app_id=i,frozen_role=hand[i]["role"] if i in hand else "none",addendum_role=role.get(i,hand[i]["role"] if i in hand else "none"),name=c["name"] if c else "HLA matching of donated kidneys",date_basis=basis,specification=spec,first_routine_use=first,year_substantial=year)
        for g in LAGS: r[f"eligible_from_lag{g}"]=y+g
        for g in LAGS: r[f"eligible_by_2026_lag{g}"]="yes" if y+g<=NOW else "no"
        r["eligible_from_first_use"]=first; r.update(L); r["note"]=note; out.append(r)
    notes={"EG-FOOD-06":"Compulsory October 2004 to June 2007 (all flocks from September 2005), voluntary from 1998 and again after 2007. The 80 % share belongs to the compulsory period only. See adoption_periods.csv",
      "EG-FOOD-01":"Agricultural benchmark, reported beside the pilot",
      "EG-TREA-02":"Count two things apart: insulin shown, and insulin recognised as engineered",
      "EG-TREA-03":"Code apart: HLA named, blood group named, match of unspecified kind","EG-TREA-05":"Code apart from inherited risk (EG-TEST-08)","EG-TEST-08":"Narrower tier by the frozen threshold; added for its absolute reach"}
    for i in hand:
        c=cat[i]; lager=i=="EG-INDU-01"
        row(i,"frozen",c["year_substantial"],c["first_routine_use"] if i!="EG-FOOD-06" else "1998","primary" if hand[i]["role"]=="pilot" else "as_frozen",notes.get(i,"Frozen date, unchanged. A second row gives the addendum date" if lager else "none"))
        if lager: row(i,"addendum","1900","1883","date_sensitivity","Lager is shown to be widespread in the US by 1900; the use of selected strains in most of it is inferred. Report beside the frozen date")
    row("EG-ADD-01","addendum","1999","1967","additional","New unit, absent from the frozen catalogue. Code apart: HLA named, blood group named, match of unspecified kind")
    order={"pilot":0,"benchmark":1,"added_benchmark":2,"reserve":3}; out.sort(key=lambda r:order[r["addendum_role"]])
    wr("handoff_addendum.csv",out)
    for g in LAGS: print("lag",g,"not eligible by 2026:",[r["app_id"]+("*" if r["date_basis"]=="addendum" else "") for r in out if r[f"eligible_by_2026_lag{g}"]=="no"])
    P=[r for r in d.R if r[4]=="people" and isinstance(r[5],int)]
    for r in sorted(P,key=lambda r:-r[5]): print(f"{r[5]:>9} {r[6]:<9} {cat[r[0]]['outcome'] if r[0] in cat else 'new':<20} {r[0]} {r[1][:30]}")
main()
