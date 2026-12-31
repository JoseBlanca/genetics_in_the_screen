"""The other works with genetic therapy, for two coders each (approved by the curator, 2026-12-29). Launches nothing.
The group: works where a first reading found a treatment, a prevention, parts or a repair. Added: The Amazing Spider-Man, which the last rule
touches, and 8 films or episodes drawn from the works where it found only other health acts, to see what it missed.
Films and episodes come first, then series. Writes runs/explore/genetic_therapy/main_works.csv, kept away from the coders.
Run: uv run runs/therapy/build_main.py"""
import csv, json, random, re, shutil
from pathlib import Path
HERE = Path(__file__).resolve().parent; ROOT = HERE.parents[1]; RUN = HERE/"main"; MAX_KB, MAX_WORKS, SEED = 550, 6, 20261230
def rows(p):
    with (ROOT/p).open(encoding="utf-8") as h: return list(csv.DictReader(h))
works = {r["imdb_id"]: r for r in rows("results/why_they_fear_us/v1/inputs/codings/works.csv")}; labels = {}
for r in rows("runs/explore/cross_field/therapy_labels.csv"): labels.setdefault(r["imdb_id"], set()).add(r["label"])
pilot = {r["imdb_id"] for r in rows("runs/explore/genetic_therapy/pilot_works.csv")}; GUIDED = "tt1263287"
group = {i for i, k in labels.items() if k & set("TPSU")} - {GUIDED}; assert len(group) == 125
why = {i: "group" for i in sorted(group - pilot)}; assert len(why) == 114
why["tt0948470"] = "again: an antidote does not balance the story's own therapy"
rng = random.Random(SEED); rest = sorted(i for i in labels if i not in group | pilot and works[i]["type"] != "series"); print(len(rest), "films and episodes with only other health acts")
why |= {i: "drawn to see what the first reading missed" for i in rng.sample(rest, 8)}
def packet(i, out):
    out.mkdir(parents=True); enr = ROOT/f"works/dossiers/{i}.enrichment.md"
    shutil.copy(ROOT/f"works/dossiers/{i}.md", out/"summary.md"); shutil.copy(enr, out/"enrichment.md"); shutil.copy(ROOT/f"works/codings/{i}/facts.json", out/"facts.json")
    for e in sorted(set(re.findall(r"tt\d{7,8}", enr.read_text(encoding="utf-8")))):
        if (p := ROOT/f"works/dossiers/episodes/{e}.md").exists(): (out/"episodes").mkdir(exist_ok=True); shutil.copy(p, out/"episodes"/p.name)
    return sum(f.stat().st_size for f in out.rglob("*") if f.is_file())/1000
RUN.mkdir(); (RUN/"rendered/therapy").mkdir(parents=True); size = {i: packet(i, RUN/"packets"/i) for i in why}; named = {}
for series in (False, True):
    ids = sorted(i for i in why if (works[i]["type"] == "series") == series); rng.shuffle(ids); batches = []
    for i in ids:
        for b in batches:
            if len(b) < MAX_WORKS and sum(size[x] for x in b)+size[i] <= MAX_KB: b.append(i); break
        else: batches.append([i])
    for b in batches: named[f"m{len(named)+1:02d}"] = b
assert sorted(x for b in named.values() for x in b) == sorted(why)
(RUN/"batches.json").write_text(json.dumps(named, indent=1)+"\n", encoding="utf-8")
(RUN/"launch.md").write_text("| Agent | Model | Finished | State | Tokens |\n|---|---|---|---|---|\n", encoding="utf-8")
template = (HERE/"prompt.md").read_text(encoding="utf-8").replace("runs/therapy/pilot", "runs/therapy/main")
for b, w in named.items():
    for c, order in (("c1", w), ("c2", w[::-1])):
        agent = f"therapy-{b}-{c}"; (RUN/"coders"/agent/"scratch").mkdir(parents=True)
        text = "".join(f"- {i} {works[i]['title']} ({works[i]['year']}): `runs/therapy/main/packets/{i}/`\n" for i in order)
        (RUN/"coders"/agent/"works.md").write_text(text, encoding="utf-8"); (RUN/"rendered/therapy"/f"{agent}.md").write_text(template.replace("{AGENT}", agent).replace("{WORKS}", text), encoding="utf-8")
with (ROOT/"runs/explore/genetic_therapy/main_works.csv").open("w", encoding="utf-8", newline="") as h:
    w = csv.writer(h, lineterminator="\n"); w.writerow(("imdb_id","title","year","type","why","kB","first_reading")); w.writerows((i, works[i]["title"], works[i]["year"], works[i]["type"], why[i], round(size[i]), "|".join(sorted(labels[i]))) for i in why)
print(len(why), "works,", len(named), "batches,", round(sum(size.values())), "kB, about", round(sum(size.values())*.00113, 1), "M tokens"); print({b: (len(w), round(sum(size[i] for i in w))) for b, w in named.items()})
