"""Write examples.csv (invented examples). Run from clarification_01: python3 work/build_examples.py"""
import csv
Y,N,U="yes","no","unclear"; G,B,A,O="genetic_term","breeding_term","abbreviation_only","none"; R="related_only"
X=[
("EG-FOOD-06","Sheep bred for scrapie resistance",
 ("A breeder keeps only rams whose lambs resist the disease",Y,B,R),("A vet says the ram's gene test shows it will pass on resistance",Y,G,R),
 ("A certificate is needed before a ram may be used, with no reason given",N,O,O),"A flock is culled for scrapie: the application is absent, so not_applicable"),
("EG-INDU-01","Lager brewing with maintained strains",
 ("A brewer guards a yeast because each batch grown from it keeps the same character",Y,B,R),("A laboratory sequences the genome of the house yeast to prove it was stolen",U,G,R),
 ("'We have used the same strain since my grandfather'",U,B,O),"'Strain' names a kept lineage, but not that its traits are passed on. People drinking lager show the product only"),
("EG-TREA-01","Recombinant hepatitis B vaccine",
 ("A nurse explains that yeast was given a gene of the virus to make the vaccine",Y,G,R),("The leaflet says 'recombinant vaccine'",N,G,O),
 ("A baby gets the hepatitis B vaccine",N,O,O),"'Recombinant' is a genetic term, but it explains nothing to a general audience"),
("EG-TEST-01","Newborn blood screening",
 ("Parents learn that both passed the condition to the child",Y,O,R),("'The heel-prick test found a genetic disease'",U,G,O),
 ("'The PKU test came back positive'",N,A,O),"'Genetic disease' names the kind of illness. Mechanism is yes only if the work conveys that the defect is in the genes or was passed on"),
("EG-IDEN-01","Police DNA database",
 ("An officer explains that nobody but an identical twin shares the profile because it comes from the parents",Y,G,R),("'His DNA is in the database'",N,G,O),
 ("'Forensics got a hit'",N,O,R),"If no DNA is mentioned or shown, first check that the application is present. A search for relatives of a suspect who share DNA is mechanism yes"),
("EG-SURV-01","Molecular typing of food-borne bacteria",
 ("'These bacteria are almost identical, so they descend from one source'",Y,O,O),("'The genetic fingerprint matches the salad'",N,G,O),
 ("'It is the same strain in all the patients'",U,B,O),"'Same strain' may rest on culture alone. It shows the application only if DNA typing is shown or stated"),
("EG-FOOD-01","Hybrid maize",
 ("A salesman says the seed comes from two crossed lines and will not come true if replanted",Y,B,R),("A geneticist shows farmers the cross that she bred",Y,B,Y),
 ("A sign reads 'Hybrid seed sold here'",N,B,O),"'Hybrid' alone is a trade label. Buying new seed each year conveys the mechanism only if the reason is given"),
("EG-TREA-02","Recombinant insulin",
 ("'Bacteria carrying the human gene make it now'",Y,G,O),("'This is the new genetically engineered insulin'",N,G,O),
 ("'I switched from pork insulin to human insulin'",N,O,O),"'Human insulin' does not tell the audience that a gene was moved. An injection alone shows the product only"),
("EG-TREA-03","Stem-cell donor matching",
 ("'A brother has one chance in four of the same tissue type, because you get it from your parents'",Y,O,O),("'The registry has a donor with the same HLA'",N,A,R),
 ("'We are testing the whole family for a match'",U,O,O),"Testing relatives hints at inheritance but does not state it"),
("EG-ADD-01","Kidney matching",
 ("'Your sister is the likeliest match, you share the same inherited markers'",Y,G,O),("'Six out of six on the HLA'",N,A,O),
 ("'He is compatible'",N,O,O),"If only the blood group is named, this application is absent: code not_applicable"),
("EG-TREA-05","Tumour profiling (HER2)",
 ("'Your tumour has too many copies of one gene, and this drug targets it'",Y,G,O),("'We sent the tumour for genetic testing'",N,G,O),
 ("'It is HER2-positive, so we can use the new drug'",N,A,O),"If a character takes the tumour result to mean that her daughters are at risk, note the confusion with inherited risk"),
("EG-TEST-08","Inherited cancer susceptibility (BRCA)",
 ("'You have your mother's mutation, and your daughter may have it'",Y,G,O),("'I took the genetic test and I am having surgery'",N,G,O),
 ("'I'm BRCA-positive'",N,A,O),"Several relatives with cancer and no test: application absent. 'BRCA gene' is a genetic term, unlike 'BRCA' alone"),
]
rows=[]
for app,name,a,b,c,note in X:
    for kind,e in(("mechanism_conveyed" if a[1]==Y else "x",a),("term_or_credit",b),("borderline",c)):
        rows.append(dict(app_id=app,application=name,case=kind,invented_example=e[0],mechanism_recognised=e[1],genetic_terminology=e[2],genetics_attribution=e[3],comment=note if kind=="borderline" else "none"))
with open("examples.csv","w",encoding="utf-8",newline="") as f:
    w=csv.DictWriter(f,list(rows[0]),lineterminator="\n"); w.writeheader(); w.writerows(rows)
print(len(rows)); assert all(v for r in rows for v in r.values())
