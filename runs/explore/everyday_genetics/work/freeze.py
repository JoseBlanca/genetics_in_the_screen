"""Write handoff.csv from catalogue.csv and selection.csv, then the dated checksums. Refuses to overwrite a freeze."""
import csv,datetime,hashlib,sys
from pathlib import Path
OUT=Path(__file__).resolve().parents[1]; BENCH="EG-FOOD-01"
WHY="Benchmark, not a pilot application: the widespread use with the longest time since adoption (threshold met in 1943), so lack of time cannot explain a low yield. It also adds conventional crop breeding, which the food pilot does not cover. The reason rests only on the catalogue"
def rd(n): return list(csv.DictReader(open(OUT/n,encoding="utf-8")))
def main():
    if (OUT/"CHECKSUMS.txt").exists(): sys.exit("already frozen")
    cat={r["app_id"]:r for r in rd("catalogue.csv")}; rows=[]
    for s in rd("selection.csv"):
        c=cat[s["app_id"]]; b=s["app_id"]==BENCH
        rows.append(dict(app_id=c["app_id"],role="benchmark" if b else s["role"],rank_in_pilot=s["rank"] if s["role"]=="pilot" else "not_applicable",rank_in_reserve=s["rank"] if s["role"]=="reserve" else "not_applicable",
          name=c["name"],field=c["field"],mechanism=c["mechanism"],description=f"{c['product_or_service']}. {c['genetic_step']}",asserted_heredity=c["asserted_heredity"],
          setting=c["setting"],population=c["population"],place_of_evidence=c["place_of_evidence"],first_routine_use=c["first_routine_use"],end_of_use=c["end_of_use"],year_substantial=c["year_substantial"],
          eligible_from=c["eligible_from"],eligible_from_lag5=c["eligible_from_lag5"],eligible_from_lag20=c["eligible_from_lag20"],eligible_from_first_use=c["eligible_from_first_use"],
          counts_if=c["counts_if"],does_not_count=c["does_not_count"],tier=c["outcome"],evidence_grade=c["evidence_grade"],note=WHY if b else "none"))
    order={"pilot":0,"benchmark":1,"reserve":2}
    rows.sort(key=lambda r:(order[r["role"]],int(r["rank_in_pilot"] if r["role"]=="pilot" else r["rank_in_reserve"])))
    assert all(v for r in rows for v in r.values())
    with open(OUT/"handoff.csv","w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,list(rows[0]),lineterminator="\n"); w.writeheader(); w.writerows(rows)
    t=datetime.datetime.now(datetime.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")
    L=[f"# frozen {t} (UTC). Check with: shasum -a 256 -c CHECKSUMS.txt"]
    for n in ["handoff.csv","catalogue.csv","sources.csv","exclusions.csv","selection.csv","selection_sensitivity.csv","protocol.md"]:
        L.append(hashlib.sha256((OUT/n).read_bytes()).hexdigest()+"  "+n)
    (OUT/"CHECKSUMS.txt").write_text("\n".join(L)+"\n",encoding="utf-8"); print("\n".join(L))
if __name__=="__main__": main()
