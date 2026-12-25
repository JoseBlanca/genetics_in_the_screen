"""Merge the three searches for assisted reproduction works into runs/medical/reproduction/merged.json.

Reads candidates.json (first search), ../early_search/found.json (independent search, before 1990) and
../reproduction_reading/read.json (subtitle titles read one by one). One record per IMDb id; the first
search's record is kept and the others are added beside it. Run: uv run runs/medical/reproduction/scripts/merge.py
"""
import collections
import csv
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
MED = HERE.parent
STORY = ("drives the story", "secondary strand")


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


def main():
    first = {r["imdb_id"]: r for r in load(HERE / "candidates.json")["candidates"]}
    early = {r["imdb_id"]: r for r in load(MED / "early_search/found.json")}
    read = {r["imdb_id"]: r for r in load(MED / "reproduction_reading/read.json")}
    with (MED / "reproduction_reading/titles.tsv").open(encoding="utf-8", newline="") as h:
        asked = [r["imdb"] for r in csv.DictReader(h, delimiter="\t")]
    assert len(asked) == len(set(asked)), "duplicate ids in titles.tsv"
    print("titles to read", len(asked), "read", len(read), "missing", len(set(asked) - set(read)), "extra", len(set(read) - set(asked)))
    out, dropped = [], collections.Counter()
    for i in sorted(set(first) | set(early) | set(read)):
        roles = {}
        if i in first:
            roles["first search"] = first[i]["role"]
        if i in early:
            roles["independent early search"] = early[i]["role_in_story"].replace("a secondary", "secondary")
        if i in read:
            roles["subtitles read"] = read[i]["role"]
        if set(roles.values()) == {"false hit"}:
            dropped["false hit"] += 1
            continue
        if i in first and first[i]["found_by"] == ["our entries"] and len(roles) == 1:
            dropped["only in our own database"] += 1
            continue
        src = first.get(i) or early.get(i) or read[i]
        out.append({"imdb_id": i, "title": src["title"], "year": str(src["year"]), "type": src["type"], "roles": roles,
                    "role": next(iter(roles.values())), "searches_disagree": "yes" if len(set(roles.values())) > 1 else "no",
                    "what_happens": src["what_happens"], "borderline_kind": first[i]["borderline_kind"] if i in first else "not_checked"})
    (HERE / "merged.json").write_text(json.dumps(out, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(len(out), "titles; left out", dict(dropped))
    print("role", collections.Counter(r["role"] for r in out), "disagree", sum(r["searches_disagree"] == "yes" for r in out))
    per = collections.Counter()
    for r in out:
        if r["role"] in STORY:
            y = int(r["year"]) if r["year"].isdigit() else 0
            per[("no year" if not y else "before 1978" if y < 1978 else "1978-89" if y < 1990 else "1990 on", r["role"])] += 1
    print(sorted(per.items()))
    print("read:", collections.Counter(r["role"] for r in read.values()), collections.Counter(r["read"] for r in read.values()))


if __name__ == "__main__":
    main()
