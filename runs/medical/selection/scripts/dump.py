"""Print the model's answers of the pilot, one compact paragraph per title, for the second reader."""
import csv
import json
import sys

from frame import OUT

task = sys.argv[1]
rows = {r["imdb"]: r for r in csv.DictReader(open(OUT / "pilot" / f"sample_{task}.tsv", encoding="utf-8"), delimiter="\t")}
for line in open(OUT / "pilot" / f"qwen_{task}.jsonl", encoding="utf-8"):
    a = json.loads(line)
    r = rows.get(a["imdb"])
    if r is None:
        continue
    head = f"{a['imdb']} [{r['net'][:3]}{r['group']}] {r['series_title']} {r['season']}x{r['episode']} {r['title']} ({r['year']})"
    flags = "" if a["is_fiction"] else " NOTFICTION"
    flags += "" if a["readable"] == "yes" else " UNREADABLE"
    flags += "" if a["file_matches_title"] == "yes" else f" file:{a['file_matches_title']}"
    if task == "acts":
        print(f"{head}{flags}\n  {a['main_story_in_one_line'][:230]} || {a['turning_act'][:260]}\n  => {'+'.join(a['driving_kinds']) or '-'} "
              f"bg:{'+'.join(a['background_kinds']) or '-'} ?:{'+'.join(a['borderline_kinds']) or '-'} T:{a['therapist_said_to_be']} «{a['therapist_words'][:70]}»")
    else:
        print(f"{head}{flags}\n  {a['identification_use'][:300]} || {a['without_it'][:160]}\n  => {a['identification']} / {a['other_genetics']}"
              f" {'+'.join(a['identification_kind'])} {'BORDER' if a['borderline'] else ''}")
