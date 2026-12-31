"""Write examples.csv and changes.csv from the examples of clarification 02, with checks. Run: python3 work/build.py"""
import csv, re
from collections import Counter
from pathlib import Path

H = Path(__file__).resolve().parents[1]
old = list(csv.DictReader(open(H.parent / "clarification_02/examples.csv", encoding="utf-8")))
Y, N, U, X, G, B, A, O, R = "yes", "no", "unclear", "not_determinable", "genetic_term", "breeding_term", "abbreviation_only", "none", "related_only"
V = ("mechanism_recognised", "genetic_terminology", "terms_quoted", "genetics_attribution")
M = "mechanism_recognised"
C = {
    "EG-INDU-01b": ({M: N}, "The genome is named; nothing says what inherited trait of the yeast matters"),
    "EG-INDU-01c": ({M: N, "comment": "'Strain' names a kept lineage; the work does not say why it is kept. People drinking lager show the product only"}, "The reason for keeping the strain is not given"),
    "EG-TEST-01b": ({M: N, "comment": "'Genetic disease' is a label for the illness. Mechanism is yes only if the work conveys that the defect is in the genes or was passed on"}, "A label alone does not communicate the mechanism"),
    "EG-SURV-01c": ({M: N}, "The germ is classified; nothing says how, or that common descent is what counts"),
    "EG-FOOD-01b": ({M: N}, "The cross is named; nothing says that traits are passed on"),
    "EG-TREA-05n1": ({M: N}, "The procedure is seen and never explained"),
    "EG-FOOD-01n2": ({M: N, "terms_quoted": "genes"}, "Her subject is named, not how the seed depends on it. 'Studies the genes' describes research and is not a title"),
    "EG-SURV-01n2": ({M: N}, "The germ is classified; nothing is explained"),
    "EG-TREA-01n1": ({"terms_quoted": "genetic"}, "'Genetic research' names an activity; it is not a professional or institutional title"),
    "EG-FOOD-06n1": ({"terms_quoted": "breeder [title]; bred"}, "'Breeder' is a professional title: tagged, still a breeding term"),
    "EG-FOOD-06n2": ({"terms_quoted": "geneticist [title]; breeder [title]"}, "'Breeder' is a professional title: tagged, still a breeding term"),
}
NEW = [  # app, application, case, example, mechanism, terminology, terms, attribution, attribution_tag, comment
    ("EG-TREA-02", "Recombinant insulin", "microbial_manufacture", "'Insulin is made by bacteria'", N, O, O, O, O, "The production process is identified; its genetic basis is not communicated"),
    ("EG-TREA-02", "Recombinant insulin", "genuinely_ambiguous", "'They changed the bacteria, and now the bacteria make insulin'", U, O, O, O, O, "The change may be to what the bacteria inherit or to how they are grown"),
    ("EG-TREA-03", "Stem-cell donor matching", "partial_source", "Only a synopsis is available, and it says: a registry finds her a matched donor", X, X, O, X, O, "The source cannot show what the work itself says"),
    ("EG-SURV-02", "Sequencing of poliovirus isolates", "added_term", "'The RNA places this virus with the ones across the border'", N, G, "RNA", O, O, "RNA in a biological context. Naming it does not explain the comparison"),
    ("EG-FOOD-07", "Genetically engineered crops", "added_term", "A sack reads 'CRISPR soybean'", N, G, "CRISPR", O, O, "A term with no explanation"),
    ("EG-TEST-01", "Newborn blood screening", "added_term", "'It is a Mendelian disorder,' says the doctor who reports the heel-prick test", N, G, "Mendelian", R, O, "Mendelian in the sense of inheritance"),
    ("EG-TEST-01", "Newborn blood screening", "added_term", "'Nurse Mendel will do the heel-prick test'", N, O, O, R, O, "A surname that does not refer to inheritance is no term"),
    ("EG-FOOD-07", "Genetically engineered crops", "added_term", "A label reads 'bioengineered soybeans'", N, O, "bioengineered [bioengineered]", O, O, "Not enough alone; counted as genetic only in the sensitivity analysis"),
    ("EG-IDEN-01", "Police DNA database", "dna_title", "'The DNA laboratory says the samples match'", N, G, "DNA [title]", R, "DNA laboratory [dna_title]", "The only genetic word is in the name of the laboratory"),
    ("EG-IDEN-01", "Police DNA database", "dna_title", "'Our DNA expert found his DNA on the knife'", N, G, "DNA [title]; DNA", R, "DNA expert [dna_title]", "The second DNA is not part of a title, so the term stays without titles"),
]
g = r"gene(s|tic|tics|tically|ticist)?|DNA|m?RNA|CRISPR|Mendel(ian)?|genome|mutation|inherited|recombinant"
b = r"breeder|bred|cross(ed)?|lines|hybrid|strain"
ab = r"PKU|HLA|HER2|BRCA"


def value(terms, drop_titles=False, count_bio=False):
    """Terminology value that follows from the quoted words."""
    kinds = set()
    for x in [] if terms == O else terms.split("; "):
        w, tag = x.split(" [")[0], x[x.index("[") + 1 : -1] if "[" in x else ""
        k = G if re.fullmatch(g, w, re.I) else B if re.fullmatch(b, w, re.I) else A if re.fullmatch(ab, w) else O
        if tag == "classification" or (drop_titles and tag == "title" and k == G):
            continue
        kinds.add(G if tag == "bioengineered" and count_bio else k)
    return next((k for k in (G, B, A) if k in kinds), O)


def main():
    rows, chg, n = [], [], Counter(r["app_id"] for r in old if re.search(r"n\d$", r["example_id"]))
    for r in old:
        upd, why = C.get(r["example_id"], ({}, ""))
        e = {k: r[k] for k in ("example_id", "app_id", "application", "case", "invented_example", *V)} | {"attribution_tag": O, "comment": r["comment"]} | upd
        diff = [k for k in V if e[k] != r[k]]
        for k in diff:
            chg.append(dict(example_id=r["example_id"], invented_example=r["invented_example"], field=k, clarification_02=r[k], supplement=e[k], change="tag only" if k == "terms_quoted" else "coding", reason=why))
        e["status"] = "coding_changed" if set(diff) - {"terms_quoted"} else "tag_changed" if diff else "unchanged"
        rows.append(e)
    for a, name, case, text, m, t, q, at, tag, com in NEW:
        n[a] += 1
        rows.append(dict(zip(("example_id", "app_id", "application", "case", "invented_example", *V, "attribution_tag", "comment", "status"), (f"{a}n{n[a]}", a, name, case, text, m, t, q, at, tag, com, "new"))))
    assert len({r["example_id"] for r in rows}) == len(rows)
    for r in rows:
        nd = r["genetic_terminology"] == X
        q = r["terms_quoted"]
        for x in [] if q == O else q.split("; "):
            assert re.search(rf"\b{re.escape(x.split(' [')[0])}\b", r["invented_example"], re.I), (r["example_id"], x)
        assert nd or value(q) == r["genetic_terminology"], r
        status = r.pop("status")
        r["terminology_without_titles"] = X if nd else value(q, drop_titles=True)
        r["terminology_with_bioengineered"] = X if nd else value(q, count_bio=True)
        r["attribution_with_dna_titles"] = Y if "[dna_title]" in r["attribution_tag"] else r["genetics_attribution"]
        r["status"] = status
        assert all(str(v).strip() for v in r.values()), r
    for name, d in (("examples.csv", rows), ("changes.csv", chg)):
        with open(H / name, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, list(d[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(d)
        print(name, len(d))
    print(Counter(r["status"] for r in rows), [r["example_id"] for r in rows if r[M] == U])
    for r in rows:
        if r["terminology_without_titles"] != r["genetic_terminology"]:
            print(r["example_id"], r["genetic_terminology"], "->", r["terminology_without_titles"])


main()
