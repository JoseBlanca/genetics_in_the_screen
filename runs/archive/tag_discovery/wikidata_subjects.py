"""Wikidata 'main subject' (P921) of every published title, and how often each subject occurs.

Usage (from the project root): uv run agents/tag_discovery/wikidata_subjects.py
Episodes use their own item when Wikidata has one. Writes agents/tag_discovery/wikidata_subjects.json:
{"per_title": {imdb_id: [labels]}, "counts": [[label, n], ...]}.
"""
import json
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from fetch_posters import api, claim_values  # noqa: E402
from open_code import published  # noqa: E402

ids = [i for i, _ in published()]
qid_subjects, per_title = {}, {}
for k in range(0, len(ids), 40):
    chunk = ids[k:k + 40]
    s = api("wikidata", {"action": "query", "list": "search", "srlimit": "max", "srprop": "", "srnamespace": "0",
                         "srsearch": "haswbstatement:" + "|".join(f"P345={x}" for x in chunk)})
    qids = [h["title"] for h in s.get("query", {}).get("search", [])]
    for j in range(0, len(qids), 50):
        data = api("wikidata", {"action": "wbgetentities", "props": "claims", "ids": "|".join(qids[j:j + 50])})
        for ent in data.get("entities", {}).values():
            subj = [v["id"] for v in claim_values(ent, "P921") if isinstance(v, dict) and "id" in v]
            for imdb in claim_values(ent, "P345"):
                if imdb in chunk:
                    per_title[imdb] = subj
all_q = sorted({q for v in per_title.values() for q in v})
labels = {}
for j in range(0, len(all_q), 50):
    data = api("wikidata", {"action": "wbgetentities", "props": "labels", "languages": "en", "ids": "|".join(all_q[j:j + 50])})
    for q, ent in data.get("entities", {}).items():
        labels[q] = ent.get("labels", {}).get("en", {}).get("value", q)
per_title = {i: [labels.get(q, q) for q in v] for i, v in per_title.items()}
counts = Counter(l for v in per_title.values() for l in v)
json.dump({"per_title": per_title, "counts": counts.most_common()}, open(Path(__file__).parent / "wikidata_subjects.json", "w"),
          ensure_ascii=False, indent=1)
print(len(per_title), "titles on Wikidata;", sum(1 for v in per_title.values() if v), "with a main subject;", len(counts), "subjects")
print(counts.most_common(80))
