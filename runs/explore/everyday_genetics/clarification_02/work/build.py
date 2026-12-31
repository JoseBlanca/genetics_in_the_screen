"""Write examples.csv and changes.csv from the frozen examples of clarification 01, with checks. Run: python3 work/build.py"""
import csv,re
from pathlib import Path
H=Path(__file__).resolve().parents[1]
old=list(csv.DictReader(open(H.parent/"clarification_01/examples.csv",encoding="utf-8")))
T={"mechanism_conveyed":"a","term_or_credit":"b","borderline":"c"}
V=("mechanism_recognised","genetic_terminology","genetics_attribution")
# id: changed fields and reason
C={
"EG-INDU-01a":({"genetic_terminology":"none"},"No listed word appears. Requested by the curator"),
"EG-FOOD-06a":({"genetic_terminology":"none"},"'Breeder' is the description of the example, not a word of the work"),
"EG-IDEN-01a":({"genetic_terminology":"none"},"'Comes from the parents' is a paraphrase; no listed word appears"),
"EG-SURV-01c":({"genetic_terminology":"none","terms_quoted":"strain [classification]"},"'Strain' names a kind of bacterium, not breeding or selection"),
"EG-TEST-01a":({"genetics_attribution":"none"},"Nobody is credited with the test in the example"),
"EG-FOOD-01b":({"mechanism_recognised":"unclear","invented_example":"'I bred this cross,' says a woman known from an earlier scene as a geneticist"},"A cross with no hint that traits are passed on is unclear. The text now shows which words belong to the work"),
"EG-INDU-01b":({"invented_example":"'We sequenced the genome of your yeast, and it is ours,' says the laboratory"},"The text now shows which words belong to the work"),
}
Q={"EG-FOOD-06b":"gene","EG-INDU-01b":"genome","EG-INDU-01c":"strain","EG-TREA-01a":"gene","EG-TREA-01b":"recombinant","EG-TEST-01b":"genetic","EG-TEST-01c":"PKU","EG-IDEN-01b":"DNA","EG-SURV-01b":"genetic",
"EG-FOOD-01a":"crossed; lines","EG-FOOD-01b":"bred; cross","EG-FOOD-01c":"Hybrid","EG-TREA-02a":"gene","EG-TREA-02b":"genetically","EG-TREA-03b":"HLA","EG-ADD-01a":"inherited","EG-ADD-01b":"HLA","EG-TREA-05a":"gene","EG-TREA-05b":"genetic","EG-TREA-05c":"HER2","EG-TEST-08a":"mutation","EG-TEST-08b":"genetic","EG-TEST-08c":"BRCA"}
Y,N,U,G,B,A,O,R="yes","no","unclear","genetic_term","breeding_term","abbreviation_only","none","related_only"
NEW=[
("EG-FOOD-01","divergence","'Save seed from these and the crop comes up uneven: the young do not all take after the parents'",Y,O,O,O,"A clear mechanism with no term and no credit"),
("EG-SURV-01","divergence","A doctor on television: 'The germ changes a little each time it is copied, so patients with the same changes caught it in one place'",Y,O,O,R,"Mechanism in everyday words"),
("EG-TREA-02","divergence","An insulin box reads 'genetically engineered'",N,G,"genetically",O,"A term with no explanation"),
("EG-IDEN-01","divergence","Someone known from an earlier scene as a geneticist says: 'The two samples match'",N,O,O,Y,"The title was given elsewhere, so it supports attribution only"),
("EG-TREA-01","divergence","'The institute's genetic research gave us this vaccine'",N,G,"genetic [title]",Y,"Genetic research is credited with no individual geneticist"),
("EG-FOOD-06","attribution","The ram's owner, called only 'the breeder', says: 'This one is bred for resistance'",Y,B,"breeder; bred",R,"'Bred for resistance' conveys choice for a trait that is passed on"),
("EG-FOOD-06","attribution","'Our breeder is a geneticist, and she picked these rams'",N,G,"geneticist [title]; breeder",Y,"Explicitly identified as a geneticist"),
("EG-IDEN-01","attribution","'The police laboratory confirmed the DNA'",N,G,"DNA",R,"Identified only as a police laboratory"),
("EG-IDEN-01","attribution","A report is headed 'Forensic Genetics Laboratory'",N,G,"genetics [title]",Y,"Explicitly identified as genetics"),
("EG-TEST-08","attribution","'The doctor sent me for a BRCA test'",N,A,"BRCA",R,"Identified only as a doctor"),
("EG-TEST-08","attribution","'I am a clinical geneticist; let us talk about your BRCA result'",N,G,"geneticist [title]; BRCA",Y,"A physician identified as a clinical geneticist"),
("EG-TREA-05","attribution","A technician is seen reading a sequence from the tumour, and nobody says what the work is",U,O,O,R,"Genetic work with no explicit link to genetics"),
("EG-FOOD-01","attribution","'She studies the genes of maize, and this seed is hers'",U,G,"genes [title]",Y,"Described as doing genetic research, without the title of geneticist"),
("EG-SURV-01","term_sense","'It is a new lineage of the bacterium'",U,O,"lineage [classification]",O,"Classification of a microbe"),
("EG-INDU-01","term_sense","'We keep this strain for the flavour it gives, batch after batch'",Y,B,"strain",O,"A strain kept by choice for a lasting trait"),
("EG-FOOD-01","term_sense","'This hybrid grows wild along the river'",N,O,"hybrid [classification]",O,"Not made by people. The farmed application is absent unless other scenes show it"),
]
def main():
    rows=[];chg=[];n={}
    for r in old:
        i=r["app_id"]+T[r["case"]]; e=dict(example_id=i,**{k:r[k] for k in("app_id","application","case","invented_example","mechanism_recognised","genetic_terminology")},terms_quoted=Q.get(i,"none"),genetics_attribution=r["genetics_attribution"],comment=r["comment"])
        upd,why=C.get(i,({}, "")); e.update(upd)
        kinds=[k for k in V if e[k]!=r[k]]
        for k in V+("invented_example",):
            if e[k]!=r[k]: chg.append(dict(example_id=i,invented_example=r["invented_example"],field=k,clarification_01=r[k],clarification_02=e[k],change="coding" if k in V else "wording only",reason=why))
        e["status"]="coding_changed" if kinds else "wording_changed" if upd else "unchanged"; rows.append(e)
    names={r["app_id"]:r["application"] for r in old}
    for a,c,t,m,g,q,at,com in NEW:
        n[a]=n.get(a,0)+1; rows.append(dict(example_id=f"{a}n{n[a]}",app_id=a,application=names[a],case=c,invented_example=t,mechanism_recognised=m,genetic_terminology=g,terms_quoted=q,genetics_attribution=at,comment=com,status="new"))
    g=r"^(gene(s|tic|tics|tically|ticist)?|DNA|genome|mutation|inherited|recombinant)$"; b=r"^(breeder|bred|cross(ed)?|lines|hybrid|strain)$"; ab=r"^(PKU|HLA|HER2|BRCA)$"
    for r in rows:
        ws=[] if r["terms_quoted"]=="none" else r["terms_quoted"].split("; "); w=[x.split(" [")[0] for x in ws if "[classification]" not in x]
        for x in ws: assert re.search(rf"\b{re.escape(x.split(' [')[0])}\b",r["invented_example"],re.I),(r["example_id"],x)
        want="genetic_term" if any(re.match(g,x,re.I) for x in w) else "breeding_term" if any(re.match(b,x,re.I) for x in w) else "abbreviation_only" if any(re.match(ab,x) for x in w) else "none"
        assert want==r["genetic_terminology"],(r["example_id"],want,r["genetic_terminology"])
        hits=[x for x in re.findall(r"[A-Za-z0-9]+",r["invented_example"]) if any(re.match(p,x,re.I) for p in(g,b,ab))]
        miss=[x for x in hits if x.lower() not in r["terms_quoted"].lower()]
        if miss: print("listed word not quoted, check:",r["example_id"],miss,r["invented_example"])
    for name,d in(("examples.csv",rows),("changes.csv",chg)):
        for r in d: assert all(str(v).strip() for v in r.values()),r
        with open(H/name,"w",encoding="utf-8",newline="") as f:
            w=csv.DictWriter(f,list(d[0]),lineterminator="\n"); w.writeheader(); w.writerows(d)
        print(name,len(d))
    from collections import Counter; print(Counter(r["status"] for r in rows))
main()
