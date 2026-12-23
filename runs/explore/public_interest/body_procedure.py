"""Test of an idea (2026-12-23): fiction gets ahead of the debate when a fear has a body, and lags or ignores it
when it is about a procedure. Groups and words were fixed before the results were seen; "new" topics did not
suggest the idea. Yearly Ngram, five-year running median, 1945-2022. Two timings: the first year at half of
the peak, and the year by which a quarter of all the use has happened. lead = US books' year minus fiction's
(positive: fiction first). ratio = use per word in fiction / in US books, same words. Films: the works in
scope with the tag. Writes body_procedure.csv."""
import json, sys
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[3]
sys.path[:0] = [str(ROOT / "code"), str(ROOT / "code/analysis")]
import themes_over_time as T
from webget import get
from terms import NGRAM
# group, new?, words in US books, fiction's own words, words used in both for the same-words test, film tag
TOPICS = {
    "Cloning people": ("body", "", NGRAM["Cloning people"], ["cloning"], NGRAM["Cloning people"], "cloning"),
    "Mutants": ("body", "", NGRAM["Radiation and heredity"], ["mutant", "mutants"], ["mutants"], "mutants"),
    "Human-animal hybrids": ("body", "new", *[["human-animal hybrid", "human-animal hybrids", "animal-human hybrid", "animal-human hybrids", "human-animal chimeras"]] * 3, "hybrids_chimeras"),
    "Enhanced people": ("body", "new", ["genetic enhancement", "genetically enhanced"], ["genetically enhanced", "super soldier", "super soldiers"], ["genetically enhanced", "genetic enhancement"], "human_enhancement"),
    "Revived extinct animals": ("body", "new", *[["de-extinction", "cloned dinosaurs", "dinosaur DNA", "cloned mammoth"]] * 3, "de_extinction"),
    "Recombinant DNA": ("procedure", "", NGRAM["Recombinant DNA debate"], ["recombinant DNA", "gene splicing"], ["recombinant DNA", "gene splicing"], ""),
    "GM food": ("procedure", "", NGRAM["GM food and crops"], ["genetically modified food", "GMO", "GMOs", "GM food", "GM crops"], NGRAM["GM food and crops"], "gmo"),
    "Test-tube babies": ("procedure", "", *[NGRAM["Test-tube babies"]] * 3, "donor_conception"),
    "Genetic testing": ("procedure", "", NGRAM["Genetic testing"], ["genetic testing", "genetic test", "genetic screening"], ["genetic testing", "genetic screening"], "genetic_testing"),
    "Gene therapy": ("procedure", "new", *[["gene therapy", "gene therapies"]] * 3, "gene_therapy"),
    "Stem cells": ("procedure", "new", *[["stem cell research", "embryonic stem cells", "embryonic stem cell"]] * 3, ""),
    "DNA fingerprinting": ("procedure", "new", *[["DNA fingerprinting", "DNA evidence", "DNA database", "DNA databases"]] * 3, ""),
    "Genome and patents": ("procedure", "new", *[["Human Genome Project", "gene patents", "gene patenting"]] * 3, ""),
}
def read_words(terms, corpus):
    got = json.loads(get("https://books.google.com/ngrams/json", {"content": ",".join(terms), "year_start": 1900,
        "year_end": 2022, "corpus": corpus, "smoothing": 0, "case_insensitive": "true"}))
    use = [s["timeseries"] for s in got if s["type"] in ("CASE_INSENSITIVE", "NGRAM")]
    if not use:
        return pd.Series(0.0, index=range(1945, 2023)), 0
    v = pd.Series([sum(x) * 1e6 for x in zip(*use)], index=range(1900, 2023)).rolling(5, center=True, min_periods=3).median()
    return v.loc[1945:], len(use)
def half(v): return int(v[v >= v.max() / 2].index[0]) if v.max() else 0
def quarter(v): return int((v.cumsum() >= v.sum() / 4).idxmax()) if v.max() else 0
entries, _ = T.select_in_scope(T.read_population(ROOT / "results/why_they_fear_us/v1/inputs/population.csv"))
works = T.make_works(entries)
late = works[works.year >= 1970]
rows = []
for topic, (group, new, books, fiction, same, tag) in TOPICS.items():
    (b, _), (f, nf), (sb, _), (sf, ns) = (read_words(w, c) for w, c in ((books, "en-US"), (fiction, "en-fiction"), (same, "en-US"), (same, "en-fiction")))
    tagged = works[works.themes.map(lambda t: tag in t)].year.sort_values().tolist() if tag else []
    n_late = sum(y >= 1970 for y in tagged)
    rows.append((group, topic, new, half(b), half(f), half(b) - half(f), quarter(b) - quarter(f),
        half(sb) - half(sf), quarter(sb) - quarter(sf), round(sf.sum() / sb.sum(), 2), round(sf.max() * 1000, 1),
        tagged[2] if len(tagged) > 2 else "", (half(b) - tagged[2]) if len(tagged) > 2 else "", f"{n_late}/{len(late)}" if tag else "", f"{n_late / len(late):.1%}" if tag else ""))
t = pd.DataFrame(rows, columns=["group", "topic", "new", "books_half", "fiction_half", "lead_half", "lead_quarter",
    "same_lead_half", "same_lead_quarter", "ratio", "fiction_peak_per_billion", "film_3rd_work", "film_lead", "films", "film_share"])
t.to_csv("body_procedure.csv", index=False, lineterminator="\n")
pd.set_option("display.width", 250); print(t.to_string(index=False))
