"""Plot summaries of the titles read in the test half, to look for uses seen and not said.

    uv run --locked python runs/explore/invisible_genetics_search/plots.py

Finds each title's English Wikipedia article by its IMDb ID in Wikidata, and searches its text with the application
queries. Downloads go through code/webget.py, with the cache in scratch/http: the shared cache is not touched.
Writes plots_test.csv (no text) and scratch/plots.json.
"""

import csv
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[2] / "code")]

import retrieval as r
import webget

IDS_PER_CALL = 100


def find_articles(ids: list[str]) -> dict[str, str]:
    found: dict[str, str] = {}
    for i in range(0, len(ids), IDS_PER_CALL):
        values = " ".join(f'"{x}"' for x in ids[i : i + IDS_PER_CALL])
        query = (
            f"SELECT ?imdb ?name WHERE {{ VALUES ?imdb {{ {values} }} ?work wdt:P345 ?imdb . "
            "?article schema:about ?work ; schema:isPartOf <https://en.wikipedia.org/> ; schema:name ?name }"
        )
        raw = webget.get("https://query.wikidata.org/sparql", {"query": query, "format": "json"})
        found |= {b["imdb"]["value"]: b["name"]["value"] for b in json.loads(raw)["results"]["bindings"]}
    return found


def read_article(name: str) -> str:
    fields = {
        "action": "query",
        "prop": "extracts",
        "explaintext": "1",
        "redirects": "1",
        "format": "json",
        "titles": name,
    }
    pages = json.loads(webget.get("https://en.wikipedia.org/w/api.php", fields))["query"]["pages"]
    texts: list[str] = [str(page.get("extract", "")) for page in pages.values()]
    return "\n".join(texts)


def main() -> None:
    webget.CACHE_DIR = HERE / "scratch" / "http"
    queries = r.parse_queries((HERE / "queries.toml").read_text(encoding="utf-8"))
    with (HERE / "readings_test.csv").open(encoding="utf-8", newline="") as f:
        readings = [
            x
            for x in csv.DictReader(f)
            if x["stratum"] in ("application", "opportunity_only") and x["domain"] != "forensic"
        ]
    articles = find_articles(sorted({x["imdb"] for x in readings}))
    texts = {imdb: read_article(name) for imdb, name in sorted(articles.items())}
    (HERE / "scratch" / "plots.json").write_text(
        json.dumps(texts, ensure_ascii=False, indent=1), encoding="utf-8"
    )
    rows = []
    for x in readings:
        lines = [
            s
            for p in texts.get(x["imdb"], "").splitlines()
            for s in p.replace(". ", ".\n").splitlines()
            if s.strip()
        ]
        hits = r.search_title(queries, lines)[x["domain"]] if lines else {}
        terms = r.get_lines_of_role(hits, "application")
        rows.append({"domain": x["domain"], "stratum": x["stratum"], "imdb": x["imdb"], "article": "yes" if lines else "no",
                     "application_in_article": ("yes" if terms else "no") if lines else "not_applicable",
                     "genetic_word_in_article": ("yes" if r.find_attribution(queries, lines) else "no") if lines else "not_applicable"})  # fmt: skip
        if terms:
            print(x["domain"], x["stratum"], x["imdb"], " / ".join(lines[i][:260] for i in terms[:3]))
    with (HERE / "plots_test.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


if __name__ == "__main__":
    main()
