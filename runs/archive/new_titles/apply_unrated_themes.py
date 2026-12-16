"""Write themes for new titles that are not rated (mentions, nature vs nurture, forensics): one rater, process 'single'."""
import glob, json, sys
sys.path.insert(0, "scripts")
from update_entry import update_entry

schema = json.load(open("data/schema/title.schema.json"))
vocab = set(schema["properties"]["themes"]["oneOf"][1]["properties"]["values"]["items"]["enum"])
ev = {}
for f in glob.glob("agents/new_titles/t*/evaluation.json"):
    ev.update(json.load(open(f)))
n = 0
for i, v in ev.items():
    if "practitioners" in v:
        continue
    vals = [t for t in v.get("themes", []) if t in vocab]
    dropped = [t for t in v.get("themes", []) if t not in vocab]
    if dropped:
        print(i, "dropped", dropped)
    update_entry(i, {"themes": {"values": vals, "origin": "ai", "reviewed": "no", "process": "single"}})
    n += 1
print("themes written for", n)
