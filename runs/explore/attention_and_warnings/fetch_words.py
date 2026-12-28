"""Alternative vocabularies for the four priority topics: yearly shares in Google Books (US English, English
fiction), as code/collect_ngram.py does (any capitals, no smoothing, per million words). -> words_alternative.csv.
The sets were written before any comparison with the screen."""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "code"))
from collect_ngram import URL, make_params, make_rows
from webget import get
SETS = {
    ("Eugenics", "core words"): ["eugenics", "eugenic"],
    ("Eugenics", "sterilisation and fitness"): ["compulsory sterilization", "forced sterilization", "involuntary sterilization",
        "sterilization laws", "race betterment", "racial hygiene", "hereditary defectives", "the unfit"],
    ("Eugenics", "about its history"): ["eugenics movement", "history of eugenics", "eugenicist", "eugenicists"],
    ("Eugenics", "successor terms"): ["designer baby", "designer babies", "new eugenics", "genetic enhancement", "embryo selection",
        "human enhancement"],
    ("Genetic engineering", "engineered and edited"): ["genetic engineering", "genetic manipulation", "genetically engineered",
        "genetically modified", "gene splicing", "gene editing", "genome editing"],
    ("Genetic engineering", "gene editing only"): ["gene editing", "genome editing", "CRISPR"],
    ("Genetic testing", "tests, wider"): ["genetic testing", "genetic test", "genetic tests", "genetic screening", "DNA test",
        "DNA tests", "DNA testing"],
    ("Genetic testing", "discrimination and privacy"): ["genetic discrimination", "genetic privacy"],
    ("Human cloning", "people, wider"): ["human cloning", "human clone", "human clones", "cloned humans", "cloned human beings",
        "cloning humans", "cloning of humans", "cloning of human beings", "cloning people", "clonal man", "cloning of man",
        "reproductive cloning"],
    ("Human cloning", "any cloning"): ["cloning", "clone", "clones", "cloned"],
}
rows = []
for (topic, name), words in SETS.items():
    for corpus in ("en-US", "en-fiction"):
        got = make_rows(topic, corpus, words, json.loads(get(URL, make_params(corpus, words))))
        absent = sorted({r[2] for r in got if r[3] == "no"})
        print(topic, name, corpus, "not found:", absent)
        rows += [(r[0], name, *r[1:]) for r in got]
with open(Path(__file__).parent / "words_alternative.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["topic", "vocabulary", "corpus", "word", "found", "year", "per_million_words"]); w.writerows(rows)
